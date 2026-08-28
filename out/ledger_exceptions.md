# Ledger exceptions

As of 2026-08-26. Places the accounting export disagrees with the payment record.

The agent derives every invoice's state from `payments.csv` and treats the `status` column in `invoices.csv` as a claim rather than a fact. These are the disagreements. None have been corrected — correcting the books is not the agent's job. Not chasing money that has already arrived is.

## INV-2231 · C-06

- **Type:** `paid_but_marked_open`
- **Detail:** settled in full on 2026-08-11 ($34,354.30) but exported as 'open'
- **Amount:** $34,354.30

This one was also reported by the customer. Reply `02_reply.txt` on 2026-08-19 states the invoice was paid on 11 August by ACH. The payment record agrees with them. An agent trusting the `status` column would have argued with a customer who was right.

