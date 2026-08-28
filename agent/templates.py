"""Message bodies.

Every message the agent produces is written in full and logged in full. There
are no placeholders: if a reviewer cannot read the exact words that would have
reached a customer, the dry-run log is not worth anything.

Tone escalates across the ladder, but never becomes rude. The people receiving
these are colleagues at a company we want to keep selling to, and the last
message before legal action should still read as though a professional wrote it.
"""
from __future__ import annotations

from datetime import date

from .model import InvoiceState

SIGNOFF_NAME = "Ana Belova"
SIGNOFF_TITLE = "Accounts Receivable"
SIGNOFF_EMAIL = "ana.belova@provider.example"


def money(v: float) -> str:
    return f"${v:,.2f}"


def _first_name(full: str) -> str:
    return full.split()[0] if full else "there"


def _table(states: list[InvoiceState], as_of: date) -> str:
    """Plain-text invoice table. Renders in every mail client, unlike HTML."""
    rows = []
    for s in sorted(states, key=lambda x: x.invoice.due_on):
        late = (as_of - s.invoice.due_on).days
        age = (f"{late} days overdue" if late > 0
               else "due today" if late == 0 else f"due in {-late} days")
        amount = money(s.outstanding)
        if s.is_part_paid:
            amount += f" (of {money(s.invoice.amount)}; {money(s.paid)} received)"
        rows.append(
            f"  {s.invoice_id}   issued {s.invoice.issued_on}   "
            f"due {s.invoice.due_on}   {amount}   [{age}]"
        )
    return "\n".join(rows)


def _total(states: list[InvoiceState]) -> float:
    return sum(s.outstanding for s in states)


def _plural(states: list[InvoiceState]) -> tuple[str, str, str]:
    n = len(states)
    return ("invoice" if n == 1 else f"{n} invoices",
            "it" if n == 1 else "them",
            "is" if n == 1 else "are")


def subject_for(tone: str, states: list[InvoiceState], customer_name: str) -> str:
    ids = ", ".join(s.invoice_id for s in sorted(states, key=lambda x: x.invoice.due_on))
    if len(states) > 3:
        ids = f"{len(states)} invoices"
    return {
        "courtesy": f"Upcoming: {ids}",
        "neutral":  f"Reminder: {ids}",
        "firm":     f"Overdue: {ids} — {money(_total(states))} outstanding",
        "internal": f"[AR] {customer_name} — {money(_total(states))} overdue, please assist",
        "serious":  f"Overdue account: {customer_name} — {money(_total(states))}",
        "final":    f"Final notice before account suspension — {customer_name}",
    }.get(tone, f"Invoice {ids}")


def body_for(
    tone: str,
    states: list[InvoiceState],
    as_of: date,
    recipient_name: str,
    recipient_title: str,
    customer_name: str,
    terms: str,
    sales_owner_name: str | None = None,
    prior_contacts: int = 0,
) -> str:
    noun, pron, verb = _plural(states)
    table = _table(states, as_of)
    total = money(_total(states))
    hi = _first_name(recipient_name)
    oldest = min((as_of - s.invoice.due_on).days for s in states)
    worst = max((as_of - s.invoice.due_on).days for s in states)

    if tone == "courtesy":
        return f"""Hi {hi},

A note that the following {noun} {verb} due shortly. No action is needed if
payment is already scheduled.

{table}

Total: {total}

If anything on {pron} needs a PO reference, a copy of the invoice, or a
correction before {pron} can be processed, tell me now and I will sort it out
well ahead of the due date.

Best regards,
{SIGNOFF_NAME}
{SIGNOFF_TITLE}
{SIGNOFF_EMAIL}"""

    if tone == "neutral":
        return f"""Hi {hi},

The following {noun} {verb} now past due on {terms} terms:

{table}

Total outstanding: {total}

If payment is already in a run, just reply with the date and I will close this
off. If something is blocking it — a missing PO, a query on the amount, an
invoice you never received — let me know and I will get it resolved rather than
chase you again.

Best regards,
{SIGNOFF_NAME}
{SIGNOFF_TITLE}
{SIGNOFF_EMAIL}"""

    if tone == "firm":
        return f"""Hi {hi},

I have not been able to close off the following, now {worst} days past due:

{table}

Total outstanding: {total}

Could you confirm a payment date this week? If there is a problem with any of
these I would rather hear about it than keep sending reminders — a query I know
about is something I can fix, and one I do not is something that ends up in
front of your controller.

Best regards,
{SIGNOFF_NAME}
{SIGNOFF_TITLE}
{SIGNOFF_EMAIL}"""

    if tone == "internal":
        owner = _first_name(sales_owner_name or "")
        return f"""{owner},

Flagging an AR problem on your account before it escalates further.

Customer: {customer_name} ({terms})
Outstanding: {total}
Oldest item: {worst} days past due
Reminders sent so far: {prior_contacts}

{table}

AP and the financial controller have both been contacted and the balance has
not moved. The next step in policy is the customer's CEO, which I would rather
not take without you having a conversation first.

Can you make contact this week and let me know what you find? If there is a
commercial reason this is being held, I need to know so I can stop chasing it.

Thanks,
{SIGNOFF_NAME}
{SIGNOFF_TITLE}
{SIGNOFF_EMAIL}"""

    if tone == "serious":
        return f"""Dear {recipient_name},

I am writing to you directly because the balance below has not been resolved
through our normal contacts in your accounts payable and finance teams.

{table}

Total outstanding: {total}
Oldest item: {worst} days past due on {terms} terms.

We have sent {prior_contacts} reminders on this balance and have not had a
payment date. I am not aware of any dispute or query that would explain the
delay; if one exists, I would be grateful if you could point me to it.

Could you or a member of your team confirm when payment will be made? I would
much prefer to resolve this between us than to take it any further.

Yours sincerely,
{SIGNOFF_NAME}
{SIGNOFF_TITLE}
{SIGNOFF_EMAIL}"""

    if tone == "final":
        return f"""Dear {recipient_name},

Final notice.

{table}

Total outstanding: {total}
Oldest item: {worst} days past due on {terms} terms.
Reminders sent: {prior_contacts}, across accounts payable, your financial
controller and your office, without a payment date being provided.

Unless we receive payment or an agreed written payment plan within 7 days of
this notice, we will suspend further work on your account and pass this balance
for formal recovery. Neither of those is an outcome we want after the working
relationship we have had.

If there is a dispute or a hardship we have not been told about, this is the
point at which to tell us. A phone call today is enough to stop this.

Yours sincerely,
{SIGNOFF_NAME}
{SIGNOFF_TITLE}
{SIGNOFF_EMAIL}"""

    return f"Hi {hi},\n\n{table}\n\nTotal: {total}\n\n{SIGNOFF_NAME}"


# ----------------------------------------------------------- reply-driven mail

def reply_ack_body(kind: str, recipient_name: str, detail: str) -> tuple[str, str]:
    """The two replies the agent is allowed to send unattended.

    Both are pure acknowledgements. Neither concedes anything, promises
    anything, or releases a document.
    """
    hi = _first_name(recipient_name)
    if kind == "payment_verified":
        return (
            "Thank you — closed off",
            f"""Hi {hi},

Thank you, and apologies for the chase. I have located the payment and the
invoice is closed at our end; {detail}

The reminder was sent because our accounting export had this still showing as
open. That is our error, not yours, and I have raised it internally so it does
not happen again.

Nothing further is needed from you.

Best regards,
{SIGNOFF_NAME}
{SIGNOFF_TITLE}
{SIGNOFF_EMAIL}""")

    if kind == "promise_recorded":
        return (
            "Thank you — noted",
            f"""Hi {hi},

Thank you for confirming. {detail}

I have noted that against the account and you will not hear from me about it
before then.

Best regards,
{SIGNOFF_NAME}
{SIGNOFF_TITLE}
{SIGNOFF_EMAIL}""")

    return ("Acknowledged", f"Hi {hi},\n\n{detail}\n\n{SIGNOFF_NAME}")
