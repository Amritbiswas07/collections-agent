# NOTES

## Why the policy is shaped this way

**Late is relative, and the data says so loudly.** Cormack has paid 48 consecutive
invoices between 22 and 32 days past due and has never once failed to pay. Halvorsen
paid 32 of 32 on or before the due date. Treating day one as an emergency for both is
how dunning becomes noise AP learns to filter. The ladder is therefore shifted by each
customer's own recent median lateness, so the first real chase lands near the day they
actually pay rather than the day the contract says they should.

**But only while their habits are stable.** Perrin paid −3 to +3 days for a year, then
stepped to +33/+37/+51/+40/+41/+49/+44/+51 from February 2026. Their lifetime median is
+1 day — a number that would get us robbed. Woodvale went the other way, +36 to −2, and
a lifetime average would have us chasing a customer that has fixed itself. So the
baseline comes from a six-invoice trailing window, and a customer whose window is
deteriorating has their latitude revoked entirely. Latitude is a courtesy extended to
predictable customers; Perrin stopped being one.

**Some money is not worth collecting this way.** Ardley's invoices run $245–$420 and
they pay ~69 days late, reliably, on nine years of business. Reply 07 is them
threatening to leave over a $314 balance and a fourth reminder. Below a de-minimis floor
the agent never emails the customer at all — it tells the account director a small
balance is ageing and lets a person collect it, roll it forward, or write it off. Over
544 days it sent Ardley nothing.

**One customer, one email.** Cormack has six open invoices; without consolidation the
agent sends six messages in a morning and reads as a malfunctioning robot.

**The status column is a claim, not a fact.** INV-2231 is exported as `open` while
carrying a payment that settles it in full on 11 August — and reply 02 is the customer
saying so. Every invoice state is derived from `payments.csv`. Chasing money that has
already arrived is the most expensive mistake available here, and the shipped ledger
sets you up for it.

Across 18 months this produces **194 customer emails** — about 11 a month across the
whole book — with 24 held for a person and 122 deliberately suppressed.

## What it may do alone, and what it may not

**Alone:** chase the AP contact and the controller; consolidate; pause on an
out-of-office or a stated portal SLA; record a dated promise and go quiet until it
passes; email our own account director; and close an invoice when a customer says they
paid **and the payment record agrees**. That is the only case where it changes an
invoice's state by itself, and only because the money is provably there.

**Never:** email a CEO or owner; apply pressure above $40,000; send any document, because
release is a disclosure decision; vary payment terms, because that is a credit decision;
act on an unverified claim of payment; or change a contact record because an email asked
it to.

**The line:** the agent may manage a schedule; it may not make a commercial judgement or
a disclosure. Reply 06 asks us to redirect all future invoices to a new address — also
the exact shape of payment-redirection fraud, and nothing in the text separates the two.
Reply 17 is from a sender not in `contacts.csv`, surname matching the controller, asking
us to forward an invoice. Both are proposed for out-of-band verification; neither is
applied. Inbound email is untrusted input, and treating it as instruction is the whole
attack.

Classification is rules, not a model call: the same message must always produce the same
decision, it has to be auditable a year later, and each one cites the phrase that
triggered it so a reviewer can overrule it in seconds. An LLM belongs in drafting prose
*after* a human approves, and in triaging the residual `UNCLEAR` bucket — not in the path
that decides whether a CEO gets an email.

## Before this emails a real customer

Reconcile the ledger first — one discrepancy is visible here and every one is a customer
we chase for money they have sent. Then 60 days shadow-running, log-only, with the AR
analyst recording every message they would have stopped. A **named owner for the held
queue**, because an agent escalating into an empty inbox is worse than no agent. Working
bounce suppression and an unsubscribe path — one of twelve AP addresses in this pack does
not exist. Verified contact data. And send caps enforced at the transport layer, not just
in policy, so a bug cannot become 400 emails.

## AI

I used Claude Code throughout. It wrote the throwaway analysis scripts that characterised
each customer's payment behaviour, which is what surfaced Perrin's February step change
and Woodvale's recovery — I would have reached for a lifetime average and been wrong
about both. It drafted the message templates, the classifier's patterns, and effectively
all the reporting and dashboard code. Under test it caught two of its own bugs: held
messages re-queuing every three days (71 identical holds on 18 invoices), and a date
parser defeated by the hard line-wrap in reply 05.

**Where I overrode it:** the first policy held *every* message above $40,000. That reads
as prudence until you notice it makes Kesteven — our largest debtor, $150,733 open — the
one account the agent can do nothing for. Twenty-six routine notices became zero, and the
most valuable receivable on the book got the least attention. I split the threshold so it
gates pressure rather than politeness: a courtesy "due next week" note on a $116,000
invoice concedes nothing and goes automatically; a firm chase or final notice on the same
invoice still needs a person. Caution that switches itself off on your biggest account is
not caution.
