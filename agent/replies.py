"""Inbound reply handling.

The agent receives an email and has to answer three questions:
  1. What does this mean for the invoice?
  2. What happens to the dunning clock?
  3. May I act on it myself, or must a person?

Deliberately rule-based rather than a model call. Three reasons:
  - A collections agent that emails real customers off a non-deterministic
    classification is not something I would put my name on. The same message
    must always produce the same decision, and that decision must be auditable
    a year later when someone asks why the CEO got an email.
  - Every classification cites the literal phrase that triggered it, so a human
    reviewing the queue can overrule it in seconds.
  - It runs offline on the reviewer's machine with no key and no network.

Where an LLM genuinely belongs is drafting the human-facing prose *after* a
person has approved the action, and in triaging the residual UNCLEAR bucket.
That boundary is argued in NOTES.md.

Inbound email is untrusted input. Nothing in a reply may change the contact
record, release a document, or clear a hold on its own say-so.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from datetime import date, timedelta

from .model import Reply

# --------------------------------------------------------------------- intents

LEGAL_REFERRAL = "LEGAL_REFERRAL"
RELATIONSHIP_THREAT = "RELATIONSHIP_THREAT"
HARD_BOUNCE = "HARD_BOUNCE"
OUT_OF_OFFICE = "OUT_OF_OFFICE"
PORTAL_ACK = "PORTAL_ACK"
CONTACT_CHANGE = "CONTACT_CHANGE"
DISPUTE_BILLING = "DISPUTE_BILLING"
DISPUTE_PO = "DISPUTE_PO"
INVOICE_NOT_RECEIVED = "INVOICE_NOT_RECEIVED"
INVOICE_NOT_RECOGNISED = "INVOICE_NOT_RECOGNISED"
DOCUMENT_REQUEST = "DOCUMENT_REQUEST"
REMITTANCE_ADVICE = "REMITTANCE_ADVICE"
PAYMENT_CLAIMED = "PAYMENT_CLAIMED"
PAYMENT_PLAN_REQUEST = "PAYMENT_PLAN_REQUEST"
PARTIAL_PAYMENT_PROPOSAL = "PARTIAL_PAYMENT_PROPOSAL"
PROMISE_TO_PAY = "PROMISE_TO_PAY"
ACKNOWLEDGEMENT = "ACKNOWLEDGEMENT"
UNCLEAR = "UNCLEAR"

# Human-readable one-liners used in the log and the dashboard.
INTENT_LABEL = {
    LEGAL_REFERRAL: "Referred to legal counsel",
    RELATIONSHIP_THREAT: "Relationship at risk / threat to leave",
    HARD_BOUNCE: "Address does not exist (hard bounce)",
    OUT_OF_OFFICE: "Out-of-office auto-reply",
    PORTAL_ACK: "AP portal auto-acknowledgement",
    CONTACT_CHANGE: "Asks us to redirect correspondence",
    DISPUTE_BILLING: "Disputes the amount billed",
    DISPUTE_PO: "PO reference wrong; will auto-reject",
    INVOICE_NOT_RECEIVED: "Says the invoice never arrived",
    INVOICE_NOT_RECOGNISED: "Does not recognise the invoice reference",
    DOCUMENT_REQUEST: "Wants a document from us before paying",
    REMITTANCE_ADVICE: "Remittance advice",
    PAYMENT_CLAIMED: "Claims already paid",
    PAYMENT_PLAN_REQUEST: "Requests a payment plan",
    PARTIAL_PAYMENT_PROPOSAL: "Proposes paying in instalments",
    PROMISE_TO_PAY: "Commits to a payment date",
    ACKNOWLEDGEMENT: "Acknowledges, commits to nothing",
    UNCLEAR: "Cannot be classified confidently",
}

INVOICE_RE = re.compile(r"\bINV-\d{3,}\b", re.IGNORECASE)


def flatten(text: str) -> str:
    """Collapse hard wrapping so patterns are not defeated by a line break.

    Mail clients wrap at ~78 characters, which lands newlines in the middle of
    the exact phrases we match on -- reply 05 wraps as "the balance on the\n30th".
    Matching happens on the flattened text; the original is kept for display.
    """
    return re.sub(r"\s+", " ", text).strip()

MONTHS = {m: i for i, m in enumerate(
    ["january", "february", "march", "april", "may", "june", "july",
     "august", "september", "october", "november", "december"], start=1)}

# Ordered. First match wins, so hard stops sit above everything.
# (intent, compiled pattern, description of what the pattern is looking for)
RULES: list[tuple[str, re.Pattern[str], str]] = [
    (HARD_BOUNCE, re.compile(
        r"mailer-daemon|delivery to the following recipient failed|"
        r"\b5\.[01]\.[0-9]\b|undeliverable|does not exist", re.I),
     "bounce headers / SMTP permanent-failure code"),
    (LEGAL_REFERRAL, re.compile(
        r"legal counsel|our (?:solicitors|attorneys|lawyers)|"
        r"refer(?:red|ring)? (?:this )?to (?:our )?legal", re.I),
     "referral to legal representation"),
    (RELATIONSHIP_THREAT, re.compile(
        r"take (?:the |our )?(?:whole )?(?:account|business) elsewhere|"
        r"cancel (?:our|the) (?:account|contract)|take our business|"
        r"stop (?:doing business|working) with", re.I),
     "explicit threat to end the relationship"),
    (OUT_OF_OFFICE, re.compile(
        r"out of the office|automatic reply|auto(?:mated|matic) response|"
        r"on annual leave|on holiday until", re.I),
     "out-of-office autoresponder"),
    (PORTAL_ACK, re.compile(
        r"ticket (?:#|number|has been created)|do not reply to this address|"
        r"your message has been received", re.I),
     "no-reply portal acknowledgement"),
    (CONTACT_CHANGE, re.compile(
        r"has left the (?:business|company)|no longer (?:with|works)|"
        r"send all future (?:invoices|correspondence)|"
        r"(?:use|update).{0,30}going forward", re.I),
     "instruction to redirect correspondence"),
    (DISPUTE_PO, re.compile(
        r"po number.{0,40}(?:is )?wrong|wrong po|po mismatch|"
        r"auto-?rejects?|incorrect po", re.I),
     "purchase-order mismatch"),
    (DISPUTE_BILLING, re.compile(
        r"do not accept|don'?t match|does not match|cannot approve|can'?t approve|"
        r"holding payment|dispute|overcharg|incorrect(?: rate| amount)|"
        r"old rate|hours billed", re.I),
     "explicit disagreement with the amount"),
    (INVOICE_NOT_RECEIVED, re.compile(
        r"never received (?:this|the) invoice|did not receive|"
        r"(?:re-?send|resend) it with", re.I),
     "invoice never arrived"),
    (INVOICE_NOT_RECOGNISED, re.compile(
        r"which invoice is this|doesn'?t match anything|"
        r"does not match anything|no record of (?:this|that) invoice", re.I),
     "reference not recognised by the customer"),
    (REMITTANCE_ADVICE, re.compile(
        r"remittance advice|remittance attached|total transmitted|"
        r"remittance for payment run", re.I),
     "remittance advice"),
    (DOCUMENT_REQUEST, re.compile(
        r"statement of account|full statement|can you forward|"
        r"forward (?:it|the invoice)|send (?:me )?a copy|"
        r"don'?t have visibility", re.I),
     "request for a document from us"),
    (PAYMENT_CLAIMED, re.compile(
        r"(?:was|been) paid on|already (?:settled|paid)|"
        r"nothing outstanding|we have paid|payment was (?:sent|made)", re.I),
     "assertion that payment has already been made"),
    (PAYMENT_PLAN_REQUEST, re.compile(
        r"payment plan|instal?ments? plan|spread .{0,20}(?:over|across)|"
        r"agree a plan", re.I),
     "request for a formal payment plan"),
    (PARTIAL_PAYMENT_PROPOSAL, re.compile(
        r"\b\d{1,3}\s?%.{0,40}(?:and|then).{0,40}balance|"
        r"half now|part payment|pay .{0,20}now and .{0,20}(?:rest|balance)|"
        r"balance on the", re.I),
     "offer to split the payment"),
    (PROMISE_TO_PAY, re.compile(
        r"scheduled (?:in|for)|will be paid on|payment run on|"
        r"you'?ll have it|expect payment on|paying (?:it )?on", re.I),
     "commitment to a specific payment date"),
    (ACKNOWLEDGEMENT, re.compile(
        r"look into it|come back to you|will check|chasing internally|"
        r"thanks for the reminder|noted", re.I),
     "acknowledgement without commitment"),
]


@dataclass
class Classification:
    """The agent's reading of one inbound email."""
    reply: Reply
    intent: str
    matched_on: str                      # literal text that fired the rule
    rule_description: str
    customer_id: str | None
    attribution: str                     # how we decided which account
    invoice_ids: list[str]               # referenced AND present in the ledger
    unknown_invoice_ids: list[str]       # referenced but NOT in the ledger
    sender_known: bool
    effects: list[str] = field(default_factory=list)
    pause_until: date | None = None
    promise_date: date | None = None
    freeze_account: bool = False
    stop_invoice_dunning: bool = False
    requires_human: bool = True
    human_task: str = ""
    agent_summary: str = ""
    confidence: str = "high"

    @property
    def label(self) -> str:
        return INTENT_LABEL.get(self.intent, self.intent)


# ------------------------------------------------------------------ date parsing

def _parse_forward_date(text: str, anchor: date) -> date | None:
    """Resolve a date expression to the next occurrence on/after `anchor`.

    Replies say "29 August" or "the 30th"; the year is never stated. Anchoring
    forward from the received date is the only safe reading -- a promise is
    always about the future.
    """
    t = flatten(text).lower()

    m = re.search(r"\b(\d{1,2})(?:st|nd|rd|th)?\s+"
                  r"(january|february|march|april|may|june|july|august|"
                  r"september|october|november|december)\b", t)
    if not m:
        m2 = re.search(r"\b(january|february|march|april|may|june|july|august|"
                       r"september|october|november|december)\s+"
                       r"(\d{1,2})(?:st|nd|rd|th)?\b", t)
        if m2:
            day, mon = int(m2.group(2)), MONTHS[m2.group(1)]
            return _forward(anchor, mon, day)
    else:
        day, mon = int(m.group(1)), MONTHS[m.group(2)]
        return _forward(anchor, mon, day)

    m3 = re.search(r"\bon the (\d{1,2})(?:st|nd|rd|th)\b", t)
    if m3:
        day = int(m3.group(1))
        for delta in range(0, 3):
            mon = anchor.month + delta
            year = anchor.year + (mon - 1) // 12
            mon = (mon - 1) % 12 + 1
            try:
                cand = date(year, mon, day)
            except ValueError:
                continue
            if cand >= anchor:
                return cand
    return None


def _forward(anchor: date, month: int, day: int) -> date | None:
    for year in (anchor.year, anchor.year + 1):
        try:
            cand = date(year, month, day)
        except ValueError:
            return None
        if cand >= anchor:
            return cand
    return None


def _business_days_after(start: date, n: int) -> date:
    d, left = start, n
    while left > 0:
        d += timedelta(days=1)
        if d.weekday() < 5:
            left -= 1
    return d


# ------------------------------------------------------------------- classifier

class ReplyClassifier:
    def __init__(self, ledger, policy):
        self.ledger = ledger
        self.policy = policy
        self._domains = {}
        for cid, roles in ledger.contacts.items():
            for c in roles.values():
                if c.side == "customer":
                    self._domains.setdefault(c.email.split("@")[-1], cid)

    # -- attribution ---------------------------------------------------------

    def _attribute(self, reply: Reply, invoice_ids: list[str]
                   ) -> tuple[str | None, str, bool]:
        """Which account is this about, and do we know the human who sent it?"""
        contact = self.ledger.contact_by_email(reply.sender)
        if contact:
            return contact.customer_id, f"known {contact.role} on {contact.customer_id}", True
        if invoice_ids:
            cid = self.ledger.invoices[invoice_ids[0]].customer_id
            return cid, f"unknown sender; matched via {invoice_ids[0]}", False
        dom = reply.sender.split("@")[-1]
        if dom in self._domains:
            return self._domains[dom], f"unknown sender; domain {dom} matches account", False
        return None, "unattributable", False

    # -- entry point ---------------------------------------------------------

    def classify(self, reply: Reply) -> Classification:
        haystack = flatten(f"{reply.subject}\n{reply.body}")
        intent, matched, desc = UNCLEAR, "", "no rule matched"
        for name, pattern, description in RULES:
            m = pattern.search(haystack)
            if m:
                intent, matched, desc = name, m.group(0).strip(), description
                break

        refs = sorted({r.upper() for r in INVOICE_RE.findall(haystack)})
        known = [r for r in refs if r in self.ledger.invoices]
        unknown = [r for r in refs if r not in self.ledger.invoices]
        cid, attribution, sender_known = self._attribute(reply, known)

        c = Classification(
            reply=reply, intent=intent, matched_on=matched, rule_description=desc,
            customer_id=cid, attribution=attribution,
            invoice_ids=known, unknown_invoice_ids=unknown,
            sender_known=sender_known,
        )
        if intent == UNCLEAR:
            c.confidence = "low"
        getattr(self, f"_on_{intent.lower()}", self._on_default)(c)

        # An unknown sender never gets an automatic answer, whatever the intent.
        if not sender_known and self.policy.guardrails.get("hold_on_unknown_sender", True):
            c.requires_human = True
            c.effects.append("SENDER_NOT_VERIFIED")
            dom = reply.sender.split("@")[-1]
            known_doms = {
                x.email.split("@")[-1]
                for x in self.ledger.contacts.get(cid or "", {}).values()
                if x.side == "customer"
            }
            if known_doms and dom not in known_doms:
                c.effects.append("SENDER_DOMAIN_MISMATCH")
                c.agent_summary += (
                    f" Note the sending domain ({dom}) is not one we hold for this "
                    f"account ({', '.join(sorted(known_doms))}), so the message is "
                    f"treated as unverified even though its content is routine.")
            if intent != HARD_BOUNCE:
                c.human_task = (
                    f"Confirm {reply.sender} is authorised on this account before "
                    f"acting on it. " + c.human_task
                ).strip()
        return c

    # -- per-intent handlers -------------------------------------------------
    # Each sets: what changes, how long the clock stops, and who must act.

    def _on_default(self, c: Classification) -> None:
        c.requires_human = True
        c.pause_until = c.reply.received_on + timedelta(
            days=int(self.policy.replies["acknowledgement_pause_days"]))
        c.human_task = "Read and decide; the agent could not classify this."
        c.agent_summary = ("No rule matched with confidence. Dunning paused "
                           "briefly and handed to a person rather than guessed at.")
        c.effects.append("PAUSE_PENDING_HUMAN")

    def _on_legal_referral(self, c: Classification) -> None:
        c.freeze_account = True
        c.stop_invoice_dunning = True
        c.requires_human = True
        c.effects += ["FREEZE_ACCOUNT_LEGAL", "STOP_ALL_AUTOMATED_CONTACT"]
        c.human_task = ("Hand the whole account to the controller. No further "
                        "automated contact of any kind, on any invoice, ever.")
        c.agent_summary = ("Account referred to legal counsel. Every automated "
                           "message on this account stops permanently -- once "
                           "counsel is involved, an unattended dunning email is "
                           "a liability, not a collection.")

    def _on_relationship_threat(self, c: Classification) -> None:
        c.freeze_account = True
        c.stop_invoice_dunning = True
        c.requires_human = True
        c.effects += ["FREEZE_ACCOUNT_RELATIONSHIP", "STOP_ALL_AUTOMATED_CONTACT"]
        c.human_task = ("Account director to call, not email. Apologise for the "
                        "over-chasing and review why this balance was pursued at all.")
        c.agent_summary = ("Customer is threatening to leave over the chasing "
                           "itself. Automation off. They explicitly asked not to "
                           "receive another automated message, and honouring that "
                           "matters more than the balance.")

    def _on_hard_bounce(self, c: Classification) -> None:
        bounced = None
        m = re.search(r"([\w.+-]+@[\w.-]+\.\w+)", c.reply.body)
        if m and "mailer-daemon" not in m.group(1).lower():
            bounced = m.group(1).lower()
        c.requires_human = True
        c.effects.append("SUPPRESS_ADDRESS")
        if bounced:
            c.effects.append(f"BOUNCED:{bounced}")
        c.human_task = (f"Obtain a working AP contact for {c.customer_id}; "
                        f"{bounced or 'the address'} is dead. Correct contacts.csv.")
        c.agent_summary = (
            f"Permanent delivery failure. {bounced or 'The address'} is suppressed "
            "and will not be written to again. Chasing continues at the next "
            "contact up the ladder -- the debt is real even though our contact "
            "record is not.")

    def _on_out_of_office(self, c: Classification) -> None:
        until = _parse_forward_date(c.reply.body, c.reply.received_on)
        if until is None:
            until = c.reply.received_on + timedelta(
                days=int(self.policy.replies["ooo_default_pause_days"]))
        c.pause_until = until
        c.requires_human = False
        c.effects.append("PAUSE_CONTACT_UNTIL_RETURN")
        c.human_task = ""
        c.agent_summary = (
            f"Autoresponder, not a person. Contact paused until {until}. This is "
            "explicitly not treated as engagement: the ladder position does not "
            "move and the invoice is no less overdue for it.")

    def _on_portal_ack(self, c: Classification) -> None:
        sla = int(self.policy.replies["portal_sla_business_days"])
        grace = int(self.policy.replies["portal_sla_grace_days"])
        m = re.search(r"(\d+)\s+business days", c.reply.body, re.I)
        if m:
            sla = int(m.group(1))
        until = _business_days_after(c.reply.received_on, sla) + timedelta(days=grace)
        c.pause_until = until
        c.requires_human = False
        c.effects.append("PAUSE_FOR_STATED_SLA")
        c.agent_summary = (
            f"AP portal acknowledgement carrying a {sla}-business-day review SLA. "
            f"Paused to {until}. Chasing inside a window they have told us about "
            "wastes the email and costs credibility for the one that follows.")

    def _on_contact_change(self, c: Classification) -> None:
        m = re.search(r"([\w.+-]+@[\w.-]+\.\w+)", c.reply.body)
        proposed = m.group(1).lower() if m else None
        c.requires_human = True
        c.pause_until = c.reply.received_on + timedelta(days=5)
        c.effects.append("CONTACT_CHANGE_PROPOSED")
        if proposed:
            c.effects.append(f"PROPOSED:{proposed}")
        c.human_task = (
            f"Verify by phone against a number we already hold -- not one in this "
            f"email -- that {proposed or 'the new address'} is genuine, then update "
            f"contacts.csv by hand.")
        c.agent_summary = (
            "Asks us to redirect all future invoices and correspondence to a new "
            f"address ({proposed or 'unspecified'}). Not applied. An emailed "
            "instruction to redirect billing is the exact shape of a payment-"
            "redirection fraud, and the agent cannot tell the difference from the "
            "text alone. Proposed for out-of-band verification instead.")

    def _on_dispute_po(self, c: Classification) -> None:
        m = re.search(r"\bPO-?\s?\d+\b", c.reply.body, re.I)
        c.stop_invoice_dunning = True
        c.requires_human = True
        c.effects += ["DISPUTE_OPEN", "INFO_OWED_BY_US"]
        c.human_task = (f"Billing to reissue with "
                        f"{m.group(0) if m else 'the correct PO'} and confirm receipt.")
        c.agent_summary = (
            "Wrong PO reference; their system rejects on mismatch. Dunning stops. "
            "No reminder can fix this -- the invoice is uncollectable in its "
            "current form and only a reissue moves it.")

    def _on_dispute_billing(self, c: Classification) -> None:
        c.stop_invoice_dunning = True
        c.requires_human = True
        c.effects.append("DISPUTE_OPEN")
        c.human_task = ("Account director plus billing to produce the breakdown "
                        "the customer asked for; do not chase until it is sent.")
        c.agent_summary = (
            "Substantive dispute over what was billed. The clock stops entirely: "
            "while we owe them an answer they are not late, they are waiting. "
            "Chasing through a live dispute is how a billing error becomes a "
            "lost account.")

    def _on_invoice_not_received(self, c: Classification) -> None:
        c.stop_invoice_dunning = True
        c.requires_human = True
        c.effects += ["INFO_OWED_BY_US", "RESEND_REQUIRED"]
        c.human_task = "Reissue the invoice carrying the PO reference they require."
        c.agent_summary = (
            "Says the invoice never arrived and cannot be processed without a PO. "
            "Reminders are pointless until it is reissued, so the clock stops and "
            "the work lands on us.")

    def _on_invoice_not_recognised(self, c: Classification) -> None:
        c.stop_invoice_dunning = True
        c.requires_human = True
        c.effects.append("RECONCILIATION_REQUIRED")
        extra = (f" They quote {', '.join(c.unknown_invoice_ids)}, which is not in "
                 f"our ledger at all.") if c.unknown_invoice_ids else ""
        c.human_task = ("Reconcile our reference against theirs before any further "
                        "contact." + extra)
        c.agent_summary = (
            "The customer cannot find the invoice we are chasing." + extra +
            " Either our reference is wrong or theirs is, and pressing harder on a "
            "reference they cannot match just makes us look careless.")

    def _on_document_request(self, c: Classification) -> None:
        c.stop_invoice_dunning = True
        c.requires_human = True
        c.effects += ["INFO_OWED_BY_US", "DOCUMENT_RELEASE_REQUESTED"]
        c.human_task = ("Prepare the document, confirm the requester is entitled "
                        "to it, and send it manually.")
        c.agent_summary = (
            "They want something from us before they will pay. The agent will "
            "assemble it but will not release it: sending a statement or an "
            "invoice copy is a disclosure decision, and disclosure is a human's "
            "call, particularly when the requester is not a contact we hold.")

    def _on_remittance_advice(self, c: Classification) -> None:
        lines = re.findall(r"(INV-\d+)\s+([\d,]+\.\d{2})", c.reply.body)
        matched, mismatched, unknown = [], [], []
        for iid, raw in lines:
            amt = float(raw.replace(",", ""))
            inv = self.ledger.invoices.get(iid)
            if inv is None:
                unknown.append((iid, amt))
            elif abs(inv.amount - amt) < 0.01:
                matched.append((iid, amt))
            else:
                mismatched.append((iid, amt, inv.amount))
        c.requires_human = True
        c.effects.append("REMITTANCE_RECEIVED")
        bits = []
        if matched:
            bits.append(", ".join(f"{i} ${a:,.2f} matches" for i, a in matched))
        if mismatched:
            bits.append(", ".join(f"{i} advises ${a:,.2f} against ${b:,.2f} billed"
                                  for i, a, b in mismatched))
            c.effects.append("REMITTANCE_AMOUNT_MISMATCH")
        if unknown:
            bits.append(", ".join(f"{i} ${a:,.2f} is not in our ledger"
                                  for i, a in unknown))
            c.effects.append("UNAPPLIED_CASH_RISK")
        c.human_task = ("Cash application: post the advised lines and investigate "
                        "any line we cannot match before the funds land.")
        c.agent_summary = (
            "Remittance advice. " + ("; ".join(bits) if bits else "No parseable lines.") +
            (". A remittance line we cannot match means cash arriving with nowhere "
             "to post it, and an invoice that stays open while the customer "
             "believes it is closed." if unknown else "."))
        # The remittance is notice of an intended payment, not a receipt.
        c.stop_invoice_dunning = True

    def _on_payment_claimed(self, c: Classification) -> None:
        """The one place the agent is allowed to close something by itself --
        and only because the money is provably in the ledger."""
        asof = c.reply.received_on
        verified, unverified = [], []
        for iid in c.invoice_ids:
            st = self.ledger.state(iid, asof)
            (verified if st.is_settled else unverified).append((iid, st))

        if verified and not unverified:
            c.requires_human = False
            c.stop_invoice_dunning = True
            c.effects += ["PAYMENT_VERIFIED", "CLOSE_INVOICE", "LEDGER_EXCEPTION"]
            iid, st = verified[0]
            c.human_task = ""
            c.agent_summary = (
                f"Claim checked against the payment record and confirmed: {iid} "
                f"settled in full on {st.settled_on} (${st.paid:,.2f}). The "
                f"accounting export still shows it open, so the customer is right "
                f"and our books are wrong. Chasing stops immediately and the "
                f"discrepancy is raised as a ledger exception rather than argued.")
        else:
            c.requires_human = True
            c.stop_invoice_dunning = True
            c.pause_until = asof + timedelta(
                days=int(self.policy.replies["unverified_claim_pause_days"]))
            c.effects += ["PAYMENT_CLAIM_UNVERIFIED", "REMITTANCE_REQUESTED"]
            ids = ", ".join(i for i, _ in unverified) or "the invoice"
            c.human_task = (f"Ask for remittance detail on {ids} and check for "
                            f"unapplied cash before chasing again.")
            c.agent_summary = (
                f"Customer states {ids} is settled, but no matching receipt exists "
                f"in the payment record. The agent neither accepts nor rejects "
                f"this: it pauses, asks for the remittance, and puts it in front of "
                f"a person. Writing off on an unverified assertion and calling the "
                f"customer wrong are both bad outcomes.")

    def _on_payment_plan_request(self, c: Classification) -> None:
        c.requires_human = True
        c.stop_invoice_dunning = True
        c.effects += ["PAYMENT_PLAN_REQUESTED", "CREDIT_DECISION_REQUIRED"]
        c.human_task = ("Controller to approve or refuse terms and paper them. "
                        "The agent may not vary payment terms.")
        c.agent_summary = (
            "Asks to spread the balance over months and offers to sign for it. "
            "Varying agreed terms is a credit decision with a cost of capital and "
            "a bad-debt implication attached. That is a person's call, always.")

    def _on_partial_payment_proposal(self, c: Classification) -> None:
        promise = _parse_forward_date(c.reply.body, c.reply.received_on)
        c.promise_date = promise
        c.pause_until = promise
        c.requires_human = True
        c.stop_invoice_dunning = True
        c.effects += ["INSTALMENT_PROPOSED", "CREDIT_DECISION_REQUIRED"]
        c.human_task = ("Approve or counter the split; the agent will hold the "
                        "clock either way.")
        note = ""
        prof = self.ledger.profile(c.customer_id, c.reply.received_on, self.policy) \
            if c.customer_id else None
        if prof and prof.splits_payments:
            note = (" Worth noting this customer settles roughly half their "
                    "invoices in two instalments as a matter of habit, so this is "
                    "their normal behaviour rather than a distress signal.")
        c.agent_summary = (
            f"Offers to pay in two parts, completing "
            f"{promise.isoformat() if promise else 'on an unstated date'}." + note +
            " Accepting still changes agreed terms, so it goes to a human.")

    def _on_promise_to_pay(self, c: Classification) -> None:
        promise = _parse_forward_date(c.reply.body, c.reply.received_on)
        c.promise_date = promise
        c.requires_human = False
        if promise:
            c.pause_until = promise + timedelta(
                days=int(self.policy.replies["promise_grace_days"]))
            c.effects.append("PROMISE_RECORDED")
            c.agent_summary = (
                f"Firm commitment to pay on {promise}. Dunning is suppressed until "
                f"{c.pause_until} and the promise is tracked. If it breaks, the "
                f"ladder resumes one step harder than where it paused -- a missed "
                f"commitment is worse news than simple lateness.")
        else:
            c.requires_human = True
            c.pause_until = c.reply.received_on + timedelta(
                days=int(self.policy.replies["acknowledgement_pause_days"]))
            c.effects.append("PROMISE_WITHOUT_DATE")
            c.human_task = "Get a date in writing."
            c.agent_summary = ("Commits to paying but names no date. Treated as a "
                               "weak acknowledgement, not a promise.")

    def _on_acknowledgement(self, c: Classification) -> None:
        c.requires_human = False
        c.pause_until = c.reply.received_on + timedelta(
            days=int(self.policy.replies["acknowledgement_pause_days"]))
        c.effects.append("SOFT_PAUSE")
        c.agent_summary = (
            "Acknowledges the reminder and commits to nothing. Bought a short "
            "pause, nothing more: the ladder position does not reset, so the next "
            "message is the next step up rather than a repeat of the last one.")

    def _on_unclear(self, c: Classification) -> None:
        self._on_default(c)
        c.agent_summary = (
            "A reply with no parseable content. Something was read and someone "
            "responded, which is worth a short pause, but guessing at intent from "
            "a single character would be inventing information. A human reads it.")
        c.human_task = "Read the message and reply; likely just needs a phone call."
