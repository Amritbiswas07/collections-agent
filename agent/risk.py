"""Risk flagging for currently-open invoices.

Which of these will go late, and why.

The scoring is additive and explainable on purpose. Twelve customers and 432
invoices is not a dataset you can learn from -- a fitted model here would be
noise wearing a lab coat, and worse, a controller could not argue with it. Every
point of every score traces to a sentence a person can agree or disagree with,
and every weight lives in policy.toml.

The forecast itself is deliberately simple: a customer's own recent median
lateness applied to the invoice's due date. On this data that is a far better
predictor than anything clever, because lateness here is a property of the
customer's payment process, not of the invoice.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, timedelta

from . import replies as R

DISPUTE_INTENTS = {R.DISPUTE_BILLING, R.DISPUTE_PO}
INFO_OWED_INTENTS = {R.INVOICE_NOT_RECEIVED, R.DOCUMENT_REQUEST,
                     R.INVOICE_NOT_RECOGNISED}
FROZEN_INTENTS = {R.LEGAL_REFERRAL, R.RELATIONSHIP_THREAT}


@dataclass
class RiskItem:
    invoice_id: str
    customer_id: str
    customer_name: str
    amount: float
    outstanding: float
    due_on: date
    days_to_due: int              # negative once past due
    score: int
    band: str
    predicted_pay_on: date | None
    predicted_days_late: int
    reasons: list[str] = field(default_factory=list)
    mitigations: list[str] = field(default_factory=list)
    blocked_by: str = ""

    @property
    def at_risk(self) -> float:
        """Outstanding weighted by likelihood: expected dollars that go late.

        The score answers "will this be late". It does not answer "should you
        care", and on this ledger the two diverge sharply -- Ardley's invoices
        are the most certain to go late and among the least worth anyone's
        morning. Ranking on expected dollars keeps both facts visible without
        pretending a $314 balance is a priority.
        """
        return self.outstanding * (self.score / 100.0)

    @property
    def already_late(self) -> bool:
        return self.days_to_due < 0


def _band(score: int, policy) -> str:
    if score >= policy.risk["band_high"]:
        return "HIGH"
    if score >= policy.risk["band_medium"]:
        return "MEDIUM"
    return "LOW"


def assess(ledger, policy, agent) -> list[RiskItem]:
    as_of = policy.as_of
    w = policy.risk
    items: list[RiskItem] = []

    for st in ledger.open_states(as_of):
        inv = st.invoice
        cid = inv.customer_id
        cust = ledger.customers[cid]
        prof = ledger.profile(cid, as_of, policy)
        tr = agent.trackers.get(inv.invoice_id)
        acct = agent.accounts[cid]

        days_to_due = (inv.due_on - as_of).days
        days_late = -days_to_due
        norm = prof.raw_median_days

        score = 0.0
        reasons: list[str] = []
        mitigations: list[str] = []
        blocked_by = ""

        # -- the customer's own habit is the single strongest predictor ----
        if norm > 0:
            contribution = w["w_expected_lateness"] * min(norm / 30.0, 1.0)
            score += contribution
            reasons.append(
                f"Pays a median of {norm:+.0f} days against due date over their "
                f"last {prof.window_used} settled invoices, so this one is "
                f"expected to run late whatever we do."
            )
        elif prof.has_history:
            mitigations.append(
                f"Settles a median of {norm:+.0f} days against due date; this "
                f"customer's record is clean."
            )

        # -- where it actually stands right now ---------------------------
        if days_late > 0:
            score += w["w_already_overdue"] * min(days_late / 45.0, 1.0)
            reasons.append(f"Already {days_late} days past due.")
            if norm > 0 and days_late > norm + 5:
                score += w["w_beyond_own_norm"]
                reasons.append(
                    f"Past due by more than this customer's own habit "
                    f"({days_late}d against a normal {norm:+.0f}d) — they have "
                    f"broken their own pattern, which is the signal that matters."
                )
        elif days_to_due <= 14:
            reasons.append(f"Falls due in {days_to_due} days.")

        # -- direction of travel ------------------------------------------
        if prof.deteriorating:
            score += w["w_deteriorating_trend"]
            reasons.append(
                f"Payment behaviour is deteriorating: {prof.trend_days:+.0f} days "
                f"worse than the preceding window. Their history understates the "
                f"current risk."
            )
        elif prof.improving:
            mitigations.append(
                f"Payment behaviour is improving ({prof.trend_days:+.0f} days "
                f"against the preceding window)."
            )

        # -- live account conditions --------------------------------------
        if acct.frozen_reason:
            score += w["w_legal_or_frozen"]
            label = ("referred to legal counsel"
                     if acct.frozen_reason == R.LEGAL_REFERRAL
                     else "relationship at risk; chasing suspended")
            reasons.append(f"Account is frozen — {label} ({acct.frozen_on}).")
            blocked_by = acct.frozen_reason

        if tr and tr.stopped_reason in DISPUTE_INTENTS:
            score += w["w_active_dispute"]
            reasons.append(
                "Invoice is in active dispute. It will not be paid in its "
                "current form and no reminder changes that."
            )
            blocked_by = blocked_by or tr.stopped_reason

        if tr and tr.stopped_reason in INFO_OWED_INTENTS:
            score += w["w_info_owed_by_us"]
            reasons.append(
                "The customer is waiting on something from us before they can "
                "pay. The delay is ours, not theirs."
            )
            blocked_by = blocked_by or tr.stopped_reason

        if acct.suppressed_emails:
            reachable = any(
                (c := ledger.contact(cid, role)) and c.email not in acct.suppressed_emails
                for role in ("ap_contact", "controller", "ceo", "owner")
            )
            if not reachable:
                score += w["w_unreachable"]
                reasons.append("No working email address remains on this account.")
            else:
                score += w["w_unreachable"] * 0.5
                reasons.append(
                    "Primary AP address has hard-bounced; we are reaching this "
                    "account only via an escalation contact."
                )

        if tr and tr.awaiting_signoff:
            reasons.append(
                f"Chasing is paused waiting on human sign-off for the "
                f"'{tr.awaiting_signoff}' step."
            )

        # -- size relative to their normal --------------------------------
        if prof.median_amount and inv.amount > prof.median_amount * w["oversized_multiple"]:
            score += w["w_oversized_invoice"]
            reasons.append(
                f"At {inv.amount:,.0f} this is "
                f"{inv.amount / prof.median_amount:.1f}x their median invoice; "
                f"larger invoices attract more approval steps."
            )

        # -- commitments in hand ------------------------------------------
        promised = tr and tr.promise_date and not tr.promise_broken
        if promised and not acct.frozen_reason:
            score += w["w_promise_in_hand"]
            mitigations.append(
                f"Dated commitment to pay on {tr.promise_date} "
                f"(from {tr.promise_source})."
            )
        elif promised and acct.frozen_reason:
            reasons.append(
                f"A commitment for {tr.promise_date} exists but the account has "
                f"since been frozen; account state outranks an invoice-level "
                f"promise."
            )
        if tr and tr.promise_broken:
            reasons.append(
                f"Previously committed to {tr.promise_date} and did not pay. A "
                f"missed commitment is a worse signal than simple lateness."
            )

        if st.is_part_paid:
            mitigations.append(
                f"Part paid: ${st.paid:,.2f} of ${inv.amount:,.2f} received."
            )
            if prof.splits_payments:
                mitigations.append(
                    "This customer habitually settles in two instalments, so a "
                    "part payment here is routine rather than distress."
                )

        if st.outstanding < policy.economics["de_minimis_amount"]:
            mitigations.append(
                f"Below the ${policy.economics['de_minimis_amount']:,.0f} chase "
                f"threshold; not pursued by the agent under any circumstances."
            )

        score_i = max(0, min(100, int(round(score))))
        predicted = inv.due_on + timedelta(days=int(round(max(norm, 0))))
        if blocked_by in (R.DISPUTE_BILLING, R.DISPUTE_PO, R.LEGAL_REFERRAL,
                          R.RELATIONSHIP_THREAT):
            predicted_on = None
        else:
            predicted_on = max(predicted, as_of)

        items.append(RiskItem(
            invoice_id=inv.invoice_id, customer_id=cid, customer_name=cust.name,
            amount=inv.amount, outstanding=st.outstanding, due_on=inv.due_on,
            days_to_due=days_to_due, score=score_i, band=_band(score_i, policy),
            predicted_pay_on=predicted_on,
            predicted_days_late=((predicted_on - inv.due_on).days
                                 if predicted_on else 0),
            reasons=reasons or ["No adverse signal; expected to pay to terms."],
            mitigations=mitigations, blocked_by=blocked_by,
        ))

    items.sort(key=lambda i: (-i.at_risk, -i.score))
    return items
