"""The collections agent.

Walks the calendar one day at a time from `replay_start` to `as_of`. On each
day it sees only what had happened by that morning -- invoices issued, payments
received, replies delivered -- and decides what to do. Nothing is sent; every
decision is recorded, including the decisions not to act, which are usually the
ones worth reading.

Order of operations each day matters and is deliberate:
  1. Ingest replies. A customer who wrote to us this morning must not be
     chased this afternoon by a step that was queued yesterday.
  2. Age promises. A commitment that has passed its date becomes a broken
     promise before the ladder is consulted, so the ladder resumes harder.
  3. Decide, consolidate, then apply cadence caps.
"""
from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass, field
from datetime import date, timedelta

from . import replies as R
from . import templates as T
from .config import CUSTOMER_ROLES, Policy
from .ledger import Ledger
from .model import Action, InvoiceState


@dataclass
class InvoiceTracker:
    invoice_id: str
    step_index: int = -1          # highest ladder step already sent
    contacts_sent: int = 0
    paused_until: date | None = None
    stopped_reason: str | None = None   # dunning halted; set by a reply
    promise_date: date | None = None
    promise_source: str = ""
    promise_broken: bool = False
    escalation_bump: int = 0      # extra steps granted by a broken promise
    last_sent_on: date | None = None
    awaiting_signoff: str | None = None   # step name sitting in the queue
    history: list[tuple[date, str, str]] = field(default_factory=list)

    @property
    def active_hold(self) -> str | None:
        return self.stopped_reason


@dataclass
class AccountState:
    customer_id: str
    frozen_reason: str | None = None
    frozen_on: date | None = None
    frozen_ref: str = ""
    last_contact_on: date | None = None
    contact_dates: list[date] = field(default_factory=list)
    suppressed_emails: set[str] = field(default_factory=set)
    contact_paused: dict[str, date] = field(default_factory=dict)  # email -> until
    pending_contact_change: str | None = None
    deferred_since: date | None = None
    last_deminimis_review: date | None = None
    frozen_suppressions: int = 0
    open_tasks: int = 0


class CollectionsAgent:
    def __init__(self, ledger: Ledger, policy: Policy):
        self.ledger = ledger
        self.policy = policy
        self.classifier = R.ReplyClassifier(ledger, policy)
        self.trackers: dict[str, InvoiceTracker] = {}
        self.accounts: dict[str, AccountState] = {
            cid: AccountState(cid) for cid in ledger.customers
        }
        self.actions: list[Action] = []
        self.classifications: list[R.Classification] = []
        self.counters: dict[str, int] = defaultdict(int)

    # ------------------------------------------------------------------ utils

    def tracker(self, invoice_id: str) -> InvoiceTracker:
        return self.trackers.setdefault(invoice_id, InvoiceTracker(invoice_id))

    def _is_send_day(self, day: date) -> tuple[bool, str]:
        c = self.policy.cadence
        if not c.get("send_on_weekends", False) and day.weekday() >= 5:
            return False, "weekend"
        for start, end in c.get("blackout_ranges", []):
            sm, sd = (int(x) for x in start.split("-"))
            em, ed = (int(x) for x in end.split("-"))
            md = (day.month, day.day)
            if (sm, sd) <= (em, ed):
                if (sm, sd) <= md <= (em, ed):
                    return False, "blackout period"
            elif md >= (sm, sd) or md <= (em, ed):   # range wraps the year end
                return False, "blackout period"
        return True, ""

    def _resolve_recipient(self, customer_id: str, role: str
                           ) -> tuple[object | None, str]:
        """Resolve a ladder role to a live contact.

        If the natural contact's address has hard-bounced we do not simply give
        up -- we climb to the next customer-side role and say so in the log.
        The debt is still real; only our address book is broken.
        """
        acct = self.accounts[customer_id]
        contact = self.ledger.contact(customer_id, role)
        if contact and contact.email not in acct.suppressed_emails:
            return contact, ""
        if role not in CUSTOMER_ROLES:
            return contact, ""
        start = CUSTOMER_ROLES.index(role)
        for nxt in CUSTOMER_ROLES[start + 1:]:
            alt = self.ledger.contact(customer_id, nxt)
            if alt and alt.email not in acct.suppressed_emails:
                return alt, (f"{role} address has hard-bounced; escalated to "
                             f"{nxt} instead")
        return None, f"no reachable contact for {customer_id}"

    def _record(self, a: Action) -> None:
        self.actions.append(a)
        self.counters[a.disposition] += 1

    # -------------------------------------------------------------- reply pass

    def _ingest_replies(self, day: date) -> None:
        for reply in self.ledger.replies_on(day):
            c = self.classifier.classify(reply)
            self.classifications.append(c)
            cid = c.customer_id
            acct = self.accounts.get(cid) if cid else None

            # --- effects on account state -------------------------------
            if acct:
                if c.freeze_account and not acct.frozen_reason:
                    acct.frozen_reason = c.intent
                    acct.frozen_on = day
                    acct.frozen_ref = reply.ref
                for eff in c.effects:
                    if eff.startswith("BOUNCED:"):
                        acct.suppressed_emails.add(eff.split(":", 1)[1])
                    if eff.startswith("PROPOSED:"):
                        acct.pending_contact_change = eff.split(":", 1)[1]
                if c.intent == R.HARD_BOUNCE and not any(
                        e.startswith("BOUNCED:") for e in c.effects):
                    known = self.ledger.contact(cid, "ap_contact")
                    if known:
                        acct.suppressed_emails.add(known.email)
                if c.intent == R.OUT_OF_OFFICE and c.pause_until:
                    acct.contact_paused[reply.sender] = c.pause_until

            # --- effects on the invoices named -------------------------
            targets = c.invoice_ids
            if not targets and cid:
                # An account-level event (a freeze) with no invoice reference
                # still has to reach every open invoice on the account.
                targets = [s.invoice_id for s in self.ledger.open_states(day, cid)]
            for iid in targets:
                tr = self.tracker(iid)
                if c.stop_invoice_dunning:
                    tr.stopped_reason = c.intent
                if c.pause_until and (tr.paused_until is None
                                      or c.pause_until > tr.paused_until):
                    tr.paused_until = c.pause_until
                if c.promise_date:
                    tr.promise_date = c.promise_date
                    tr.promise_source = reply.ref
                    tr.promise_broken = False
                tr.history.append((day, f"reply:{reply.ref}", c.intent))

            if c.freeze_account and cid:
                for s in self.ledger.open_states(day, cid):
                    self.tracker(s.invoice_id).stopped_reason = c.intent

            self._emit_reply_actions(day, c)

    def _emit_reply_actions(self, day: date, c: R.Classification) -> None:
        cid = c.customer_id or "?"
        cust = self.ledger.customers.get(cid)
        states = [self.ledger.state(i, day) for i in c.invoice_ids
                  if i in self.ledger.invoices]
        amount = sum(s.outstanding for s in states)
        ids = c.invoice_ids or ["(account level)"]

        # The two cases the agent may answer without a person. Both are pure
        # acknowledgements: neither concedes anything, promises anything, nor
        # releases a document.
        auto_ack = None
        if c.intent == R.PAYMENT_CLAIMED and "PAYMENT_VERIFIED" in c.effects:
            st = states[0] if states else None
            auto_ack = ("payment_verified",
                        f"{st.invoice_id} was settled in full on {st.settled_on}."
                        if st else "the payment has been located.")
        elif c.intent == R.PROMISE_TO_PAY and "PROMISE_RECORDED" in c.effects:
            auto_ack = ("promise_recorded",
                        f"I have the payment noted for {c.promise_date}.")

        if auto_ack and not c.requires_human:
            contact = self.ledger.contact_by_email(c.reply.sender)
            subj, body = T.reply_ack_body(auto_ack[0], contact.name if contact else "",
                                          auto_ack[1])
            self._record(Action(
                on=day, kind="email", customer_id=cid, invoice_ids=c.invoice_ids,
                step=f"reply_ack:{auto_ack[0]}", tier="ap_contact",
                recipient_name=contact.name if contact else c.reply.sender,
                recipient_email=c.reply.sender,
                subject=subj, body=body, disposition="AUTO_SEND",
                reason=c.agent_summary, amount=amount,
                triggered_by=f"reply:{c.reply.ref}",
                tags=["reply-handling", c.intent],
            ))
            self.accounts[cid].last_contact_on = day
            self.accounts[cid].contact_dates.append(day)

        if c.requires_human:
            self.accounts.get(cid, AccountState(cid)).open_tasks += 1
            self._record(Action(
                on=day, kind="task", customer_id=cid, invoice_ids=c.invoice_ids,
                step=f"reply_review:{c.intent}", tier="collections",
                recipient_name="Ana Belova", recipient_email=T.SIGNOFF_EMAIL,
                subject=f"[REVIEW] {c.label} — {cust.name if cust else cid} "
                        f"({', '.join(ids)})",
                body=(f"Inbound reply {c.reply.ref} from {c.reply.sender}\n"
                      f"Classified: {c.label} [{c.intent}]\n"
                      f"Matched on: \"{c.matched_on}\" ({c.rule_description})\n"
                      f"Attribution: {c.attribution}\n"
                      f"Outstanding referenced: {T.money(amount)}\n\n"
                      f"AGENT READING\n{c.agent_summary}\n\n"
                      f"ACTION REQUIRED\n{c.human_task}\n\n"
                      f"--- original message ---\n{c.reply.raw}"),
                disposition="HELD_FOR_SIGNOFF", reason=c.human_task, amount=amount,
                triggered_by=f"reply:{c.reply.ref}",
                tags=["reply-handling", c.intent],
            ))
        elif not auto_ack:
            self._record(Action(
                on=day, kind="suppression", customer_id=cid,
                invoice_ids=c.invoice_ids, step=f"reply_noted:{c.intent}",
                tier="-", recipient_name="-", recipient_email="-",
                subject=f"No response sent — {c.label}", body="",
                disposition="NO_SEND", reason=c.agent_summary, amount=amount,
                triggered_by=f"reply:{c.reply.ref}",
                tags=["reply-handling", c.intent],
            ))

    # ------------------------------------------------------------ promise pass

    def _age_promises(self, day: date) -> None:
        grace = int(self.policy.replies["promise_grace_days"])
        bump = int(self.policy.replies["broken_promise_escalation_steps"])
        for iid, tr in self.trackers.items():
            if not tr.promise_date or tr.promise_broken:
                continue
            if day <= tr.promise_date + timedelta(days=grace):
                continue
            st = self.ledger.state(iid, day)
            if st.is_settled:
                tr.promise_date = None
                continue
            tr.promise_broken = True
            tr.escalation_bump += bump
            tr.paused_until = None
            # A promise is only broken once the account is otherwise clear; a
            # dispute or freeze raised afterwards outranks it.
            if tr.stopped_reason in (None, R.PROMISE_TO_PAY,
                                     R.PARTIAL_PAYMENT_PROPOSAL):
                tr.stopped_reason = None
            inv = self.ledger.invoices[iid]
            self._record(Action(
                on=day, kind="task", customer_id=inv.customer_id,
                invoice_ids=[iid], step="promise_broken", tier="collections",
                recipient_name="Ana Belova", recipient_email=T.SIGNOFF_EMAIL,
                subject=f"[BROKEN PROMISE] {iid} — {T.money(st.outstanding)}",
                body=(f"{iid} was committed for {tr.promise_date} "
                      f"(source: {tr.promise_source}) and is still open "
                      f"{(day - tr.promise_date).days} days later.\n\n"
                      f"Escalation resumes {bump} step(s) harder than where it "
                      f"paused. A missed commitment is a worse signal than "
                      f"simple lateness: they engaged, gave a date, and did not "
                      f"keep it."),
                disposition="HELD_FOR_SIGNOFF",
                reason="dated commitment passed without payment",
                amount=st.outstanding, triggered_by="promise-tracking",
                tags=["broken-promise"],
            ))

    # --------------------------------------------------------------- ladder

    def _trigger_date(self, step, inv, baseline: int) -> date:
        offset = step.offset_days
        if step.behavioural:
            offset += baseline
        if inv.amount >= float(self.policy.economics["high_value_amount"]):
            offset -= int(self.policy.economics["high_value_acceleration_days"])
        return inv.due_on + timedelta(days=offset)

    def _due_step(self, st: InvoiceState, day: date, prof
                  ) -> tuple[int, object] | None:
        """Highest ladder step whose trigger date has passed and which has not
        already been sent. Taking the highest (not the next) matters: after a
        long dispute pause the invoice should resume at the step its age
        deserves, not replay a friendly reminder it has outgrown."""
        tr = self.tracker(st.invoice_id)
        inv = st.invoice
        baseline = prof.baseline_days
        floor = tr.step_index + tr.escalation_bump
        best = None
        for i, step in enumerate(self.policy.ladder):
            if i <= floor:
                continue
            if st.outstanding < step.min_amount:
                continue
            # Gate on how late they ACTUALLY run, not on how much slack we
            # chose to extend -- a deteriorating customer has latitude of 0
            # but is the one who most needs the early nudge.
            if prof.raw_median_days < step.requires_baseline_over:
                continue
            if self._trigger_date(step, inv, baseline) <= day:
                best = (i, step)
        return best

    # ------------------------------------------------------------- daily pass

    def _chase(self, day: date) -> None:
        can_send, why_not = self._is_send_day(day)
        cad = self.policy.cadence
        econ = self.policy.economics
        de_minimis = float(econ["de_minimis_amount"])

        for cid, cust in sorted(self.ledger.customers.items()):
            acct = self.accounts[cid]
            open_states = self.ledger.open_states(day, cid)
            if not open_states:
                continue
            prof = self.ledger.profile(cid, day, self.policy)

            # --- account frozen by a reply: nothing leaves, ever ---------
            if acct.frozen_reason:
                triggered = [s for s in open_states
                             if self._due_step(s, day, prof)]
                if triggered:
                    acct.frozen_suppressions += 1
                    if acct.frozen_suppressions <= 3:
                        self._record(Action(
                            on=day, kind="suppression", customer_id=cid,
                            invoice_ids=[s.invoice_id for s in triggered],
                            step="frozen", tier="-", recipient_name="-",
                            recipient_email="-",
                            subject=f"Suppressed — account frozen ({acct.frozen_reason})",
                            body="", disposition="SUPPRESSED",
                            reason=(f"Account frozen on {acct.frozen_on} by "
                                    f"{acct.frozen_ref} ({acct.frozen_reason}). "
                                    f"{len(triggered)} invoice(s) would otherwise "
                                    f"have been chased today. Nothing automated "
                                    f"leaves this account until a person clears "
                                    f"the flag."),
                            amount=sum(s.outstanding for s in triggered),
                            triggered_by="guardrail", tags=["frozen"],
                        ))
                continue

            if not can_send:
                continue

            # --- gather invoices with a step due today ------------------
            candidates: list[tuple[int, object, InvoiceState]] = []
            held_reasons: list[str] = []
            for st in open_states:
                tr = self.tracker(st.invoice_id)
                if tr.stopped_reason:
                    continue
                if tr.awaiting_signoff:
                    continue
                if tr.paused_until and day <= tr.paused_until:
                    continue
                if tr.contacts_sent >= int(cad["max_contacts_per_invoice"]):
                    if self._due_step(st, day, prof.baseline_days):
                        held_reasons.append(
                            f"{st.invoice_id} has reached the ceiling of "
                            f"{cad['max_contacts_per_invoice']} reminders")
                    continue
                if st.outstanding < de_minimis:
                    continue          # never chased on its own; see below
                due = self._due_step(st, day, prof)
                if due:
                    candidates.append((due[0], due[1], st))

            if held_reasons and not candidates:
                self._record(Action(
                    on=day, kind="suppression", customer_id=cid,
                    invoice_ids=[], step="contact_ceiling", tier="-",
                    recipient_name="-", recipient_email="-",
                    subject="Suppressed — per-invoice reminder ceiling reached",
                    body="", disposition="SUPPRESSED",
                    reason="; ".join(held_reasons) + ". Further chasing must be "
                           "a human decision, not another automated email.",
                    amount=0.0, triggered_by="guardrail", tags=["ceiling"],
                ))

            if not candidates:
                self._maybe_deminimis_review(day, cid, open_states, de_minimis)
                continue

            # --- cadence caps ------------------------------------------
            gap = int(cad["min_days_between_contacts"])
            if acct.last_contact_on and (day - acct.last_contact_on).days < gap:
                if acct.deferred_since is None:
                    acct.deferred_since = day
                    self._record(Action(
                        on=day, kind="suppression", customer_id=cid,
                        invoice_ids=[s.invoice_id for _, _, s in candidates],
                        step="cadence_hold", tier="-", recipient_name="-",
                        recipient_email="-",
                        subject="Deferred — too soon after the last contact",
                        body="", disposition="SUPPRESSED",
                        reason=(f"Last contacted {acct.last_contact_on}; policy "
                                f"requires {gap} days between messages to one "
                                f"customer. Deferred, not cancelled."),
                        amount=sum(s.outstanding for _, _, s in candidates),
                        triggered_by="guardrail", tags=["cadence"],
                    ))
                continue

            window = [d for d in acct.contact_dates if (day - d).days < 30]
            acct.contact_dates = window
            cap30 = int(cad["max_contacts_per_customer_per_30d"])
            if len(window) >= cap30:
                if acct.deferred_since is not None:
                    continue
                acct.deferred_since = day
                self._record(Action(
                    on=day, kind="suppression", customer_id=cid,
                    invoice_ids=[s.invoice_id for _, _, s in candidates],
                    step="volume_cap", tier="-", recipient_name="-",
                    recipient_email="-",
                    subject="Suppressed — 30-day contact cap reached", body="",
                    disposition="SUPPRESSED",
                    reason=(f"{len(window)} messages already sent to this customer "
                            f"in the last 30 days (cap {cap30}). Sending more "
                            f"reduces the chance of any of them being read."),
                    amount=sum(s.outstanding for _, _, s in candidates),
                    triggered_by="guardrail", tags=["cadence"],
                ))
                continue

            acct.deferred_since = None
            self._send_consolidated(day, cid, candidates, prof, de_minimis)

    def _maybe_deminimis_review(self, day: date, cid: str,
                                open_states: list[InvoiceState],
                                de_minimis: float) -> None:
        """A customer whose whole balance is trivial is never emailed by the
        agent. Ardley (C-05) had four reminders sent manually on a $314 invoice
        and threatened to take nine years of business elsewhere. The balance is
        still owed, so a person is told; the customer is not."""
        acct = self.accounts[cid]
        if any(s.outstanding >= de_minimis for s in open_states):
            return
        overdue = [s for s in open_states if s.is_overdue]
        if not overdue:
            return
        every = int(self.policy.economics["de_minimis_internal_review_days"])
        if acct.last_deminimis_review and (day - acct.last_deminimis_review).days < every:
            return
        acct.last_deminimis_review = day
        total = sum(s.outstanding for s in overdue)
        sales, _ = self._resolve_recipient(cid, "sales_owner")
        cust = self.ledger.customers[cid]
        self._record(Action(
            on=day, kind="internal_email", customer_id=cid,
            invoice_ids=[s.invoice_id for s in overdue],
            step="de_minimis_review", tier="sales_owner",
            recipient_name=sales.name if sales else "-",
            recipient_email=sales.email if sales else "-",
            subject=f"[AR] {cust.name} — {T.money(total)} ageing, below chase threshold",
            body=(f"{cust.name} has {len(overdue)} overdue item(s) totalling "
                  f"{T.money(total)}, all individually below the "
                  f"{T.money(de_minimis)} threshold at which we chase.\n\n"
                  + T._table(overdue, day) +
                  f"\n\nNo reminder has been sent and none will be. Chasing "
                  f"amounts this size costs more in staff time and goodwill than "
                  f"the balance is worth, and this customer has told us so.\n\n"
                  f"Your call: collect it on your next call with them, roll it "
                  f"into the next invoice, or write it off."),
            disposition="AUTO_SEND",
            reason=("entire balance below the de-minimis threshold; routed to a "
                    "human instead of chased"),
            amount=total, triggered_by="ladder", tags=["de-minimis", "internal"],
        ))

    def _send_consolidated(self, day: date, cid: str, candidates, prof,
                           de_minimis: float) -> None:
        """One customer, one email, however many invoices are due."""
        acct = self.accounts[cid]
        cust = self.ledger.customers[cid]
        econ, guards = self.policy.economics, self.policy.guardrails

        top_i, top_step, _ = max(candidates, key=lambda t: t[0])
        states = [s for _, _, s in candidates]

        # Sweep in any small balances so they ride along rather than generating
        # their own email later.
        riders = [s for s in self.ledger.open_states(day, cid)
                  if s.outstanding < de_minimis
                  and not self.tracker(s.invoice_id).stopped_reason
                  and s.invoice_id not in {x.invoice_id for x in states}
                  and s.is_overdue]
        states.extend(riders)

        contact, substitution = self._resolve_recipient(cid, top_step.recipient)
        if contact is None:
            self._record(Action(
                on=day, kind="suppression", customer_id=cid,
                invoice_ids=[s.invoice_id for s in states], step=top_step.name,
                tier=top_step.recipient, recipient_name="-", recipient_email="-",
                subject="Suppressed — no reachable contact", body="",
                disposition="SUPPRESSED",
                reason=substitution or "every known address on this account is suppressed",
                amount=sum(s.outstanding for s in states),
                triggered_by="guardrail", tags=["unreachable"],
            ))
            return

        paused_until = acct.contact_paused.get(contact.email)
        if paused_until and day <= paused_until:
            self._record(Action(
                on=day, kind="suppression", customer_id=cid,
                invoice_ids=[s.invoice_id for s in states], step=top_step.name,
                tier=top_step.recipient, recipient_name=contact.name,
                recipient_email=contact.email,
                subject="Deferred — recipient is out of the office", body="",
                disposition="SUPPRESSED",
                reason=(f"{contact.name} is away until {paused_until}. An "
                        f"autoresponder is not engagement and mail sent into one "
                        f"is not read."),
                amount=sum(s.outstanding for s in states),
                triggered_by="guardrail", tags=["ooo"],
            ))
            return

        total = sum(s.outstanding for s in states)
        sales = self.ledger.contact(cid, "sales_owner")
        prior = max((self.tracker(s.invoice_id).contacts_sent for s in states),
                    default=0)

        subject = T.subject_for(top_step.tone, states, cust.name)
        body = T.body_for(
            top_step.tone, states, day, contact.name, contact.title, cust.name,
            cust.payment_terms, sales.name if sales else None, prior,
        )

        # --- disposition -------------------------------------------------
        holds: list[str] = []
        if not top_step.auto_send:
            holds.append(f"policy marks the {top_step.name} step as never unattended")
        if top_step.recipient in guards.get("hold_when_tier_is", []):
            holds.append(f"messages to a customer's {top_step.recipient} always "
                         f"carry a person's name, not a robot's")
        pressure_tones = guards.get("amount_hold_applies_from_tone",
                                    ["firm", "internal", "serious", "final"])
        if (total > float(guards.get("hold_when_amount_above", 1e18))
                and top_step.tone in pressure_tones):
            holds.append(f"{T.money(total)} exceeds the "
                         f"{T.money(float(guards['hold_when_amount_above']))} "
                         f"unattended limit")
        if (total > float(econ.get("signoff_required_above_amount", 1e18))
                and top_step.tone in pressure_tones and not holds):
            holds.append(f"{T.money(total)} is above the sign-off threshold")

        disposition = "HELD_FOR_SIGNOFF" if holds else "AUTO_SEND"

        reason_bits = [
            f"step {top_step.name} (offset {top_step.offset_days:+d}d"
            + (f", shifted {prof.baseline_days:+d}d for this customer's "
               f"established pattern" if top_step.behavioural else "")
            + ")",
        ]
        if len(states) > 1:
            reason_bits.append(f"{len(states)} invoices consolidated into one message")
        if riders:
            reason_bits.append(
                f"{len(riders)} sub-threshold item(s) carried along rather than "
                f"chased separately")
        if substitution:
            reason_bits.append(substitution)
        if prof.deteriorating:
            reason_bits.append("customer is deteriorating, so no behavioural "
                               "latitude was granted")
        if holds:
            reason_bits.append("held: " + "; ".join(holds))

        kind = "internal_email" if top_step.is_internal else "email"
        self._record(Action(
            on=day, kind=kind, customer_id=cid,
            invoice_ids=[s.invoice_id for s in states], step=top_step.name,
            tier=top_step.recipient, recipient_name=contact.name,
            recipient_email=contact.email, subject=subject, body=body,
            disposition=disposition, reason="; ".join(reason_bits), amount=total,
            triggered_by="ladder",
            tags=([top_step.tone] + (["consolidated"] if len(states) > 1 else [])
                  + (["held"] if holds else [])),
        ))

        # Only a message that actually goes out advances the ladder. A held
        # message stays pending until a person releases it.
        if disposition == "AUTO_SEND":
            acct.last_contact_on = day
            acct.contact_dates.append(day)
            for _, _, s in candidates:
                tr = self.tracker(s.invoice_id)
                tr.step_index = max(tr.step_index, top_i)
                tr.escalation_bump = 0
                tr.contacts_sent += 1
                tr.last_sent_on = day
                tr.history.append((day, top_step.name, disposition))
        else:
            # The ladder stops here for these invoices. It does not keep
            # escalating behind a message that was never actually sent.
            for _, _, s in candidates:
                tr = self.tracker(s.invoice_id)
                tr.awaiting_signoff = top_step.name
                tr.history.append((day, top_step.name, disposition))

    # ------------------------------------------------------------------- run

    def run(self) -> None:
        day = self.policy.replay_start
        while day <= self.policy.as_of:
            self._ingest_replies(day)
            self._age_promises(day)
            self._chase(day)
            day += timedelta(days=1)
