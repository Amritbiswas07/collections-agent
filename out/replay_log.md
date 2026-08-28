# Dry-run replay log

Simulated 2025-03-01 to 2026-08-26 (544 days), 432 invoices across 12 customers.

**Nothing in this file was sent.** Every entry is what the agent would have done, written to disk instead of to a mail server.

At each date the agent sees only what was known that morning: invoices issued by then, payments received by then, replies delivered by then. Payment behaviour profiles are recomputed daily from settled history only, so the agent's opinion of a customer in March 2025 is formed without any knowledge of what they did in 2026.

## What the agent did

| | Count |
|---|---:|
| Decisions recorded | 348 |
| Sent unattended — to customers | 194 |
| Sent unattended — internal | 6 |
| Held for human sign-off | 24 |
| Suppressed (deliberately not sent) | 122 |
| Inbound replies handled | 20 |

Across 544 days and 432 invoices the agent sent 194 emails to customers — roughly 10.7 a month across the whole book. The restraint is the point: the suppressed and held entries below are where the policy actually earns its keep.

### Ladder steps used

| Step | Times triggered |
|---|---:|
| `cadence_hold` | 119 |
| `pre_due_courtesy` | 107 |
| `due_reminder` | 55 |
| `first_chase` | 24 |
| `reply_review` | 16 |
| `second_chase` | 11 |
| `de_minimis_review` | 5 |
| `frozen` | 3 |
| `controller` | 2 |
| `reply_ack` | 2 |
| `reply_noted` | 2 |
| `internal_sales_alert` | 1 |
| `ceo` | 1 |

## Judgement calls

36 of the 348 decisions were driven by something other than the calendar — a reply handled, a commitment broken, a message held for a person, or a message deliberately not sent. (A further 119 were mechanical cadence and volume holds, which are arithmetic rather than judgement.) They are marked **[J]** in the log below. One of each kind:

- **2025-05-05** · `C-12` · second_chase — step second_chase (offset +18d, shifted +0d for this customer's established pattern); 4 invoices consolidated into one message; held: $49,032.66 exceeds the $40,000.00 unattended l….
- **2025-05-19** · `C-02` · second_chase — step second_chase (offset +18d, shifted +0d for this customer's established pattern); 4 invoices consolidated into one message; held: $41,817.77 exceeds the $40,000.00 unattended l….
- **2025-05-27** · `C-05` · de_minimis_review — entire balance below the de-minimis threshold; routed to a human instead of chased.
- **2025-06-19** · `C-10` · second_chase — step second_chase (offset +18d, shifted +0d for this customer's established pattern); 3 invoices consolidated into one message; held: $49,852.72 exceeds the $40,000.00 unattended l….
- **2025-07-07** · `C-08` · second_chase — step second_chase (offset +18d, shifted +0d for this customer's established pattern); held: $68,403.65 exceeds the $40,000.00 unattended limit.
- **2026-03-19** · `C-04` · ceo — step ceo (offset +55d, shifted +0d for this customer's established pattern); 3 invoices consolidated into one message; customer is deteriorating, so no behavioural latitude was gra….
- **2026-04-23** · `C-03` · second_chase — step second_chase (offset +18d, shifted +2d for this customer's established pattern); 2 invoices consolidated into one message; held: $52,637.01 exceeds the $40,000.00 unattended l….
- **2026-08-12** · `C-03` · reply_ack:promise_recorded — Firm commitment to pay on 2026-08-29.
- **2026-08-13** · `C-05` · reply_review:PAYMENT_PLAN_REQUEST — Controller to approve or refuse terms and paper them.
- **2026-08-14** · `C-04` · reply_review:CONTACT_CHANGE — Verify by phone against a number we already hold -- not one in this email -- that ap-team@vantage.com is genuine, then update contacts.csv by hand.
- **2026-08-15** · `C-11` · reply_review:HARD_BOUNCE — Obtain a working AP contact for C-11; sam.ito@ingleby.com is dead.
- **2026-08-16** · `C-08` · reply_review:PORTAL_ACK — Confirm no-reply@kesteven-ap.com is authorised on this account before acting on it.
- **2026-08-17** · `C-10` · reply_review:DISPUTE_BILLING — Account director plus billing to produce the breakdown the customer asked for; do not chase until it is sent.
- **2026-08-18** · `C-09` · reply_noted:OUT_OF_OFFICE — Autoresponder, not a person.
- **2026-08-18** · `C-02` · reply_review:INVOICE_NOT_RECEIVED — Reissue the invoice carrying the PO reference they require.
- **2026-08-19** · `C-06` · reply_ack:payment_verified — Claim checked against the payment record and confirmed: INV-2231 settled in full on 2026-08-11 ($34,354.30).
- **2026-08-19** · `C-12` · reply_noted:ACKNOWLEDGEMENT — Acknowledges the reminder and commits to nothing.
- **2026-08-19** · `C-06` · reply_review:DOCUMENT_REQUEST — Prepare the document, confirm the requester is entitled to it, and send it manually.
- **2026-08-20** · `C-01` · reply_review:INVOICE_NOT_RECOGNISED — Reconcile our reference against theirs before any further contact.
- **2026-08-21** · `C-07` · reply_review:PARTIAL_PAYMENT_PROPOSAL — Approve or counter the split; the agent will hold the clock either way.
- **2026-08-21** · `C-03` · reply_review:LEGAL_REFERRAL — Hand the whole account to the controller.
- **2026-08-21** · `C-03` · frozen — Account frozen on 2026-08-21 by 11_reply.txt (LEGAL_REFERRAL). 2 invoice(s) would otherwise have been chased today.
- **2026-08-24** · `C-12` · reply_review:REMITTANCE_ADVICE — Cash application: post the advised lines and investigate any line we cannot match before the funds land.

## Chronological log

Legend: **AUTO-SEND** the agent may send this unattended · **HELD FOR SIGN-OFF** queued for a person · **SUPPRESSED** deliberately not sent · **NO ACTION** noted, no reply warranted.


### April 2025

#### 2025-04-01 · C-07 Saltmarsh Media · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Peter Lindgren <peter.lindgren@saltmarsh.com> — tier `ap_contact`
- **Invoices:** INV-2236
- **Amount:** $6,290.89
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +0d for this customer's established pattern)
- **Subject:** Reminder: INV-2236

<details><summary>Message body</summary>

    Hi Peter,

    The following invoice is now past due on Net 30 terms:

      INV-2236   issued 2025-03-01   due 2025-03-31   $6,290.89   [1 days overdue]

    Total outstanding: $6,290.89

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-04-04 · C-12 Woodvale Systems · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Lucia Ferrari <lucia.ferrari@woodvale.com> — tier `ap_contact`
- **Invoices:** INV-2381
- **Amount:** $10,495.11
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +0d for this customer's established pattern)
- **Subject:** Reminder: INV-2381

<details><summary>Message body</summary>

    Hi Lucia,

    The following invoice is now past due on Net 30 terms:

      INV-2381   issued 2025-03-04   due 2025-04-03   $10,495.11   [1 days overdue]

    Total outstanding: $10,495.11

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-04-07 · C-02 Cormack Retail Group · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Marcus Whitfield <marcus.whitfield@cormack.com> — tier `ap_contact`
- **Invoices:** INV-2039
- **Amount:** $11,188.31
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +0d for this customer's established pattern)
- **Subject:** Reminder: INV-2039

<details><summary>Message body</summary>

    Hi Marcus,

    The following invoice is now past due on Net 30 terms:

      INV-2039   issued 2025-03-06   due 2025-04-05   $11,188.31   [2 days overdue]

    Total outstanding: $11,188.31

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-04-08 · C-07 Saltmarsh Media · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2236
- **Amount:** $3,145.44
- **Trigger:** guardrail
- **Why:** Last contacted 2025-04-01; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-04-11 · C-07 Saltmarsh Media · `first_chase`

- **Disposition:** AUTO-SEND
- **Recipient:** Peter Lindgren <peter.lindgren@saltmarsh.com> — tier `ap_contact`
- **Invoices:** INV-2236
- **Amount:** $3,145.44
- **Trigger:** ladder
- **Why:** step first_chase (offset +8d, shifted +0d for this customer's established pattern)
- **Subject:** Reminder: INV-2236

<details><summary>Message body</summary>

    Hi Peter,

    The following invoice is now past due on Net 30 terms:

      INV-2236   issued 2025-03-01   due 2025-03-31   $3,145.44 (of $6,290.89; $3,145.45 received)   [11 days overdue]

    Total outstanding: $3,145.44

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-04-11 · C-12 Woodvale Systems · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2381
- **Amount:** $10,495.11
- **Trigger:** guardrail
- **Why:** Last contacted 2025-04-04; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-04-14 · C-02 Cormack Retail Group · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2039
- **Amount:** $11,188.31
- **Trigger:** guardrail
- **Why:** Last contacted 2025-04-07; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-04-14 · C-07 Saltmarsh Media · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2235
- **Amount:** $4,732.47
- **Trigger:** guardrail
- **Why:** Last contacted 2025-04-11; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-04-14 · C-12 Woodvale Systems · `first_chase`

- **Disposition:** AUTO-SEND
- **Recipient:** Lucia Ferrari <lucia.ferrari@woodvale.com> — tier `ap_contact`
- **Invoices:** INV-2381, INV-2379, INV-2380
- **Amount:** $33,377.10
- **Trigger:** ladder
- **Why:** step first_chase (offset +8d, shifted +0d for this customer's established pattern); 3 invoices consolidated into one message
- **Subject:** Reminder: INV-2381, INV-2379, INV-2380

<details><summary>Message body</summary>

    Hi Lucia,

    The following 3 invoices are now past due on Net 30 terms:

      INV-2381   issued 2025-03-04   due 2025-04-03   $10,495.11   [11 days overdue]
      INV-2379   issued 2025-03-12   due 2025-04-11   $11,007.66   [3 days overdue]
      INV-2380   issued 2025-03-13   due 2025-04-12   $11,874.33   [2 days overdue]

    Total outstanding: $33,377.10

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-04-17 · C-02 Cormack Retail Group · `first_chase`

- **Disposition:** AUTO-SEND
- **Recipient:** Marcus Whitfield <marcus.whitfield@cormack.com> — tier `ap_contact`
- **Invoices:** INV-2039, INV-2037
- **Amount:** $22,823.39
- **Trigger:** ladder
- **Why:** step first_chase (offset +8d, shifted +0d for this customer's established pattern); 2 invoices consolidated into one message
- **Subject:** Reminder: INV-2039, INV-2037

<details><summary>Message body</summary>

    Hi Marcus,

    The following 2 invoices are now past due on Net 30 terms:

      INV-2039   issued 2025-03-06   due 2025-04-05   $11,188.31   [12 days overdue]
      INV-2037   issued 2025-03-17   due 2025-04-16   $11,635.08   [1 days overdue]

    Total outstanding: $22,823.39

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-04-18 · C-10 Thackeray Advisory · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Beth Calder <beth.calder@thackeray.com> — tier `ap_contact`
- **Invoices:** INV-2326
- **Amount:** $13,870.45
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +0d for this customer's established pattern)
- **Subject:** Reminder: INV-2326

<details><summary>Message body</summary>

    Hi Beth,

    The following invoice is now past due on Net 45 terms:

      INV-2326   issued 2025-03-03   due 2025-04-17   $13,870.45   [1 days overdue]

    Total outstanding: $13,870.45

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-04-21 · C-07 Saltmarsh Media · `second_chase`

- **Disposition:** AUTO-SEND
- **Recipient:** Peter Lindgren <peter.lindgren@saltmarsh.com> — tier `ap_contact`
- **Invoices:** INV-2236, INV-2235
- **Amount:** $7,877.91
- **Trigger:** ladder
- **Why:** step second_chase (offset +18d, shifted +0d for this customer's established pattern); 2 invoices consolidated into one message
- **Subject:** Overdue: INV-2236, INV-2235 — $7,877.91 outstanding

<details><summary>Message body</summary>

    Hi Peter,

    I have not been able to close off the following, now 21 days past due:

      INV-2236   issued 2025-03-01   due 2025-03-31   $3,145.44 (of $6,290.89; $3,145.45 received)   [21 days overdue]
      INV-2235   issued 2025-03-12   due 2025-04-11   $4,732.47   [10 days overdue]

    Total outstanding: $7,877.91

    Could you confirm a payment date this week? If there is a problem with any of
    these I would rather hear about it than keep sending reminders — a query I know
    about is something I can fix, and one I do not is something that ends up in
    front of your controller.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-04-21 · C-12 Woodvale Systems · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2381
- **Amount:** $10,495.11
- **Trigger:** guardrail
- **Why:** Last contacted 2025-04-14; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-04-23 · C-02 Cormack Retail Group · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2039
- **Amount:** $11,188.31
- **Trigger:** guardrail
- **Why:** Last contacted 2025-04-17; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-04-24 · C-10 Thackeray Advisory · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2325
- **Amount:** $18,601.48
- **Trigger:** guardrail
- **Why:** Last contacted 2025-04-18; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-04-24 · C-12 Woodvale Systems · `second_chase`

- **Disposition:** AUTO-SEND
- **Recipient:** Lucia Ferrari <lucia.ferrari@woodvale.com> — tier `ap_contact`
- **Invoices:** INV-2381
- **Amount:** $10,495.11
- **Trigger:** ladder
- **Why:** step second_chase (offset +18d, shifted +0d for this customer's established pattern)
- **Subject:** Overdue: INV-2381 — $10,495.11 outstanding

<details><summary>Message body</summary>

    Hi Lucia,

    I have not been able to close off the following, now 21 days past due:

      INV-2381   issued 2025-03-04   due 2025-04-03   $10,495.11   [21 days overdue]

    Total outstanding: $10,495.11

    Could you confirm a payment date this week? If there is a problem with any of
    these I would rather hear about it than keep sending reminders — a query I know
    about is something I can fix, and one I do not is something that ends up in
    front of your controller.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-04-28 · C-02 Cormack Retail Group · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Marcus Whitfield <marcus.whitfield@cormack.com> — tier `ap_contact`
- **Invoices:** INV-2038, INV-2040
- **Amount:** $23,523.84
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +0d for this customer's established pattern); 2 invoices consolidated into one message
- **Subject:** Reminder: INV-2038, INV-2040

<details><summary>Message body</summary>

    Hi Marcus,

    The following 2 invoices are now past due on Net 30 terms:

      INV-2038   issued 2025-03-26   due 2025-04-25   $9,752.28   [3 days overdue]
      INV-2040   issued 2025-04-01   due 2025-05-01   $13,771.56   [due in 3 days]

    Total outstanding: $23,523.84

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-04-28 · C-10 Thackeray Advisory · `first_chase`

- **Disposition:** AUTO-SEND
- **Recipient:** Beth Calder <beth.calder@thackeray.com> — tier `ap_contact`
- **Invoices:** INV-2326, INV-2325
- **Amount:** $32,471.93
- **Trigger:** ladder
- **Why:** step first_chase (offset +8d, shifted +0d for this customer's established pattern); 2 invoices consolidated into one message
- **Subject:** Reminder: INV-2326, INV-2325

<details><summary>Message body</summary>

    Hi Beth,

    The following 2 invoices are now past due on Net 45 terms:

      INV-2326   issued 2025-03-03   due 2025-04-17   $13,870.45   [11 days overdue]
      INV-2325   issued 2025-03-09   due 2025-04-23   $18,601.48   [5 days overdue]

    Total outstanding: $32,471.93

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-04-29 · C-12 Woodvale Systems · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2379
- **Amount:** $11,007.66
- **Trigger:** guardrail
- **Why:** Last contacted 2025-04-24; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact


### May 2025

#### 2025-05-05 · C-02 Cormack Retail Group · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2037, INV-2038
- **Amount:** $21,387.36
- **Trigger:** guardrail
- **Why:** Last contacted 2025-04-28; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-05-05 · C-07 Saltmarsh Media · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Peter Lindgren <peter.lindgren@saltmarsh.com> — tier `ap_contact`
- **Invoices:** INV-2237
- **Amount:** $5,221.51
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2237

<details><summary>Message body</summary>

    Hi Peter,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2237   issued 2025-04-12   due 2025-05-12   $5,221.51   [due in 7 days]

    Total: $5,221.51

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-05-05 · C-08 Kesteven Industrial · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Nadia Haddad <nadia.haddad@kesteven.com> — tier `ap_contact`
- **Invoices:** INV-2271
- **Amount:** $91,439.29
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +0d for this customer's established pattern)
- **Subject:** Reminder: INV-2271

<details><summary>Message body</summary>

    Hi Nadia,

    The following invoice is now past due on Net 45 terms:

      INV-2271   issued 2025-03-26   due 2025-05-10   $91,439.29   [due in 5 days]

    Total outstanding: $91,439.29

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-05-05 · C-10 Thackeray Advisory · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2326
- **Amount:** $13,870.45
- **Trigger:** guardrail
- **Why:** Last contacted 2025-04-28; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-05-05 · C-12 Woodvale Systems · `second_chase` **[J]**

- **Disposition:** HELD FOR SIGN-OFF
- **Recipient:** Lucia Ferrari <lucia.ferrari@woodvale.com> — tier `ap_contact`
- **Invoices:** INV-2379, INV-2380, INV-2382, INV-2384
- **Amount:** $49,032.66
- **Trigger:** ladder
- **Why:** step second_chase (offset +18d, shifted +0d for this customer's established pattern); 4 invoices consolidated into one message; held: $49,032.66 exceeds the $40,000.00 unattended limit
- **Subject:** Overdue: 4 invoices — $49,032.66 outstanding

<details><summary>Message body</summary>

    Hi Lucia,

    I have not been able to close off the following, now 24 days past due:

      INV-2379   issued 2025-03-12   due 2025-04-11   $11,007.66   [24 days overdue]
      INV-2380   issued 2025-03-13   due 2025-04-12   $11,874.33   [23 days overdue]
      INV-2382   issued 2025-04-09   due 2025-05-09   $14,008.64   [due in 4 days]
      INV-2384   issued 2025-04-10   due 2025-05-10   $12,142.03   [due in 5 days]

    Total outstanding: $49,032.66

    Could you confirm a payment date this week? If there is a problem with any of
    these I would rather hear about it than keep sending reminders — a query I know
    about is something I can fix, and one I do not is something that ends up in
    front of your controller.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-05-07 · C-07 Saltmarsh Media · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2238
- **Amount:** $7,055.87
- **Trigger:** guardrail
- **Why:** Last contacted 2025-05-05; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-05-08 · C-02 Cormack Retail Group · `first_chase`

- **Disposition:** AUTO-SEND
- **Recipient:** Marcus Whitfield <marcus.whitfield@cormack.com> — tier `ap_contact`
- **Invoices:** INV-2038
- **Amount:** $9,752.28
- **Trigger:** ladder
- **Why:** step first_chase (offset +8d, shifted +0d for this customer's established pattern)
- **Subject:** Reminder: INV-2038

<details><summary>Message body</summary>

    Hi Marcus,

    The following invoice is now past due on Net 30 terms:

      INV-2038   issued 2025-03-26   due 2025-04-25   $9,752.28   [13 days overdue]

    Total outstanding: $9,752.28

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-05-08 · C-10 Thackeray Advisory · `second_chase`

- **Disposition:** AUTO-SEND
- **Recipient:** Beth Calder <beth.calder@thackeray.com> — tier `ap_contact`
- **Invoices:** INV-2326
- **Amount:** $13,870.45
- **Trigger:** ladder
- **Why:** step second_chase (offset +18d, shifted +0d for this customer's established pattern)
- **Subject:** Overdue: INV-2326 — $13,870.45 outstanding

<details><summary>Message body</summary>

    Hi Beth,

    I have not been able to close off the following, now 21 days past due:

      INV-2326   issued 2025-03-03   due 2025-04-17   $13,870.45   [21 days overdue]

    Total outstanding: $13,870.45

    Could you confirm a payment date this week? If there is a problem with any of
    these I would rather hear about it than keep sending reminders — a query I know
    about is something I can fix, and one I do not is something that ends up in
    front of your controller.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-05-09 · C-02 Cormack Retail Group · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2040
- **Amount:** $13,771.56
- **Trigger:** guardrail
- **Why:** Last contacted 2025-05-08; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-05-12 · C-08 Kesteven Industrial · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2271
- **Amount:** $91,439.29
- **Trigger:** guardrail
- **Why:** Last contacted 2025-05-05; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-05-12 · C-10 Thackeray Advisory · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2325
- **Amount:** $18,601.48
- **Trigger:** guardrail
- **Why:** Last contacted 2025-05-08; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-05-12 · C-12 Woodvale Systems · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Lucia Ferrari <lucia.ferrari@woodvale.com> — tier `ap_contact`
- **Invoices:** INV-2383
- **Amount:** $11,220.95
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2383

<details><summary>Message body</summary>

    Hi Lucia,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2383   issued 2025-04-18   due 2025-05-18   $11,220.95   [due in 6 days]

    Total: $11,220.95

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-05-15 · C-07 Saltmarsh Media · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Peter Lindgren <peter.lindgren@saltmarsh.com> — tier `ap_contact`
- **Invoices:** INV-2237, INV-2238
- **Amount:** $12,277.38
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +0d for this customer's established pattern); 2 invoices consolidated into one message
- **Subject:** Reminder: INV-2237, INV-2238

<details><summary>Message body</summary>

    Hi Peter,

    The following 2 invoices are now past due on Net 30 terms:

      INV-2237   issued 2025-04-12   due 2025-05-12   $5,221.51   [3 days overdue]
      INV-2238   issued 2025-04-14   due 2025-05-14   $7,055.87   [1 days overdue]

    Total outstanding: $12,277.38

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-05-15 · C-08 Kesteven Industrial · `first_chase`

- **Disposition:** AUTO-SEND
- **Recipient:** Nadia Haddad <nadia.haddad@kesteven.com> — tier `ap_contact`
- **Invoices:** INV-2271
- **Amount:** $91,439.29
- **Trigger:** ladder
- **Why:** step first_chase (offset +8d, shifted +0d for this customer's established pattern)
- **Subject:** Reminder: INV-2271

<details><summary>Message body</summary>

    Hi Nadia,

    The following invoice is now past due on Net 45 terms:

      INV-2271   issued 2025-03-26   due 2025-05-10   $91,439.29   [5 days overdue]

    Total outstanding: $91,439.29

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-05-16 · C-11 Ingleby Transport · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Sam Ito <sam.ito@ingleby.com> — tier `ap_contact`
- **Invoices:** INV-2361
- **Amount:** $18,896.89
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +0d for this customer's established pattern)
- **Subject:** Reminder: INV-2361

<details><summary>Message body</summary>

    Hi Sam,

    The following invoice is now past due on Net 60 terms:

      INV-2361   issued 2025-03-16   due 2025-05-15   $18,896.89   [1 days overdue]

    Total outstanding: $18,896.89

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-05-19 · C-02 Cormack Retail Group · `second_chase` **[J]**

- **Disposition:** HELD FOR SIGN-OFF
- **Recipient:** Marcus Whitfield <marcus.whitfield@cormack.com> — tier `ap_contact`
- **Invoices:** INV-2038, INV-2040, INV-2041, INV-2042
- **Amount:** $41,817.77
- **Trigger:** ladder
- **Why:** step second_chase (offset +18d, shifted +0d for this customer's established pattern); 4 invoices consolidated into one message; held: $41,817.77 exceeds the $40,000.00 unattended limit
- **Subject:** Overdue: 4 invoices — $41,817.77 outstanding

<details><summary>Message body</summary>

    Hi Marcus,

    I have not been able to close off the following, now 24 days past due:

      INV-2038   issued 2025-03-26   due 2025-04-25   $9,752.28   [24 days overdue]
      INV-2040   issued 2025-04-01   due 2025-05-01   $13,771.56   [18 days overdue]
      INV-2041   issued 2025-04-20   due 2025-05-20   $9,996.26   [due in 1 days]
      INV-2042   issued 2025-04-26   due 2025-05-26   $8,297.67   [due in 7 days]

    Total outstanding: $41,817.77

    Could you confirm a payment date this week? If there is a problem with any of
    these I would rather hear about it than keep sending reminders — a query I know
    about is something I can fix, and one I do not is something that ends up in
    front of your controller.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-05-19 · C-10 Thackeray Advisory · `controller`

- **Disposition:** AUTO-SEND
- **Recipient:** Ed Stubbs <ed.stubbs@thackeray.com> — tier `controller`
- **Invoices:** INV-2326, INV-2325
- **Amount:** $32,471.93
- **Trigger:** ladder
- **Why:** step controller (offset +30d, shifted +0d for this customer's established pattern); 2 invoices consolidated into one message
- **Subject:** Overdue: INV-2326, INV-2325 — $32,471.93 outstanding

<details><summary>Message body</summary>

    Hi Ed,

    I have not been able to close off the following, now 32 days past due:

      INV-2326   issued 2025-03-03   due 2025-04-17   $13,870.45   [32 days overdue]
      INV-2325   issued 2025-03-09   due 2025-04-23   $18,601.48   [26 days overdue]

    Total outstanding: $32,471.93

    Could you confirm a payment date this week? If there is a problem with any of
    these I would rather hear about it than keep sending reminders — a query I know
    about is something I can fix, and one I do not is something that ends up in
    front of your controller.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-05-19 · C-12 Woodvale Systems · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2383
- **Amount:** $11,220.95
- **Trigger:** guardrail
- **Why:** Last contacted 2025-05-12; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-05-20 · C-07 Saltmarsh Media · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2237
- **Amount:** $5,221.51
- **Trigger:** guardrail
- **Why:** Last contacted 2025-05-15; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-05-21 · C-08 Kesteven Industrial · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2271
- **Amount:** $91,439.29
- **Trigger:** guardrail
- **Why:** Last contacted 2025-05-15; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-05-21 · C-09 Dunmore Foods · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Owen Pryce <owen.pryce@dunmore.com> — tier `ap_contact`
- **Invoices:** INV-2292
- **Amount:** $4,410.78
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +0d for this customer's established pattern)
- **Subject:** Reminder: INV-2292

<details><summary>Message body</summary>

    Hi Owen,

    The following invoice is now past due on Net 30 terms:

      INV-2292   issued 2025-04-20   due 2025-05-20   $4,410.78   [1 days overdue]

    Total outstanding: $4,410.78

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-05-22 · C-12 Woodvale Systems · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Lucia Ferrari <lucia.ferrari@woodvale.com> — tier `ap_contact`
- **Invoices:** INV-2383
- **Amount:** $11,220.95
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +0d for this customer's established pattern)
- **Subject:** Reminder: INV-2383

<details><summary>Message body</summary>

    Hi Lucia,

    The following invoice is now past due on Net 30 terms:

      INV-2383   issued 2025-04-18   due 2025-05-18   $11,220.95   [4 days overdue]

    Total outstanding: $11,220.95

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-05-23 · C-10 Thackeray Advisory · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2328, INV-2327
- **Amount:** $34,668.58
- **Trigger:** guardrail
- **Why:** Last contacted 2025-05-19; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-05-26 · C-02 Cormack Retail Group · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Marcus Whitfield <marcus.whitfield@cormack.com> — tier `ap_contact`
- **Invoices:** INV-2043
- **Amount:** $7,922.12
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2043

<details><summary>Message body</summary>

    Hi Marcus,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2043   issued 2025-05-02   due 2025-06-01   $7,922.12   [due in 6 days]

    Total: $7,922.12

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-05-26 · C-07 Saltmarsh Media · `first_chase`

- **Disposition:** AUTO-SEND
- **Recipient:** Peter Lindgren <peter.lindgren@saltmarsh.com> — tier `ap_contact`
- **Invoices:** INV-2237, INV-2238, INV-2239
- **Amount:** $15,996.42
- **Trigger:** ladder
- **Why:** step first_chase (offset +8d, shifted +0d for this customer's established pattern); 3 invoices consolidated into one message
- **Subject:** Reminder: INV-2237, INV-2238, INV-2239

<details><summary>Message body</summary>

    Hi Peter,

    The following 3 invoices are now past due on Net 30 terms:

      INV-2237   issued 2025-04-12   due 2025-05-12   $2,610.75 (of $5,221.51; $2,610.76 received)   [14 days overdue]
      INV-2238   issued 2025-04-14   due 2025-05-14   $7,055.87   [12 days overdue]
      INV-2239   issued 2025-05-01   due 2025-05-31   $6,329.80   [due in 5 days]

    Total outstanding: $15,996.42

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-05-26 · C-08 Kesteven Industrial · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Nadia Haddad <nadia.haddad@kesteven.com> — tier `ap_contact`
- **Invoices:** INV-2272
- **Amount:** $101,986.25
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +0d for this customer's established pattern)
- **Subject:** Reminder: INV-2272

<details><summary>Message body</summary>

    Hi Nadia,

    The following invoice is now past due on Net 45 terms:

      INV-2272   issued 2025-04-15   due 2025-05-30   $101,986.25   [due in 4 days]

    Total outstanding: $101,986.25

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-05-27 · C-05 Ardley & Sons · `de_minimis_review` **[J]**

- **Disposition:** AUTO-SEND
- **Recipient:** Josh Kirby <josh.kirby@provider.example> — tier `sales_owner`
- **Invoices:** INV-2163
- **Amount:** $318.53
- **Trigger:** ladder
- **Why:** entire balance below the de-minimis threshold; routed to a human instead of chased
- **Subject:** [AR] Ardley & Sons — $318.53 ageing, below chase threshold

<details><summary>Message body</summary>

    Ardley & Sons has 1 overdue item(s) totalling $318.53, all individually below the $750.00 threshold at which we chase.

      INV-2163   issued 2025-03-27   due 2025-05-26   $318.53   [1 days overdue]

    No reminder has been sent and none will be. Chasing amounts this size costs more in staff time and goodwill than the balance is worth, and this customer has told us so.

    Your call: collect it on your next call with them, roll it into the next invoice, or write it off.

</details>

#### 2025-05-29 · C-10 Thackeray Advisory · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Beth Calder <beth.calder@thackeray.com> — tier `ap_contact`
- **Invoices:** INV-2328, INV-2327
- **Amount:** $34,668.58
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +0d for this customer's established pattern); 2 invoices consolidated into one message
- **Subject:** Reminder: INV-2328, INV-2327

<details><summary>Message body</summary>

    Hi Beth,

    The following 2 invoices are now past due on Net 45 terms:

      INV-2328   issued 2025-04-08   due 2025-05-23   $16,618.21   [6 days overdue]
      INV-2327   issued 2025-04-14   due 2025-05-29   $18,050.37   [due today]

    Total outstanding: $34,668.58

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-05-30 · C-12 Woodvale Systems · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2387
- **Amount:** $6,404.08
- **Trigger:** guardrail
- **Why:** Last contacted 2025-05-22; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact


### June 2025

#### 2025-06-02 · C-08 Kesteven Industrial · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2272
- **Amount:** $101,986.25
- **Trigger:** guardrail
- **Why:** Last contacted 2025-05-26; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-06-02 · C-10 Thackeray Advisory · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2328
- **Amount:** $16,618.21
- **Trigger:** guardrail
- **Why:** Last contacted 2025-05-29; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-06-02 · C-12 Woodvale Systems · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Lucia Ferrari <lucia.ferrari@woodvale.com> — tier `ap_contact`
- **Invoices:** INV-2387, INV-2385
- **Amount:** $17,210.45
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d); 2 invoices consolidated into one message
- **Subject:** Upcoming: INV-2387, INV-2385

<details><summary>Message body</summary>

    Hi Lucia,

    A note that the following 2 invoices are due shortly. No action is needed if
    payment is already scheduled.

      INV-2387   issued 2025-05-07   due 2025-06-06   $6,404.08   [due in 4 days]
      INV-2385   issued 2025-05-09   due 2025-06-08   $10,806.37   [due in 6 days]

    Total: $17,210.45

    If anything on them needs a PO reference, a copy of the invoice, or a
    correction before them can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-06-04 · C-02 Cormack Retail Group · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2044
- **Amount:** $10,401.70
- **Trigger:** guardrail
- **Why:** Last contacted 2025-05-26; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-06-05 · C-02 Cormack Retail Group · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Marcus Whitfield <marcus.whitfield@cormack.com> — tier `ap_contact`
- **Invoices:** INV-2044
- **Amount:** $10,401.70
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2044

<details><summary>Message body</summary>

    Hi Marcus,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2044   issued 2025-05-12   due 2025-06-11   $10,401.70   [due in 6 days]

    Total: $10,401.70

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-06-05 · C-08 Kesteven Industrial · `first_chase`

- **Disposition:** AUTO-SEND
- **Recipient:** Nadia Haddad <nadia.haddad@kesteven.com> — tier `ap_contact`
- **Invoices:** INV-2272
- **Amount:** $101,986.25
- **Trigger:** ladder
- **Why:** step first_chase (offset +8d, shifted +0d for this customer's established pattern)
- **Subject:** Reminder: INV-2272

<details><summary>Message body</summary>

    Hi Nadia,

    The following invoice is now past due on Net 45 terms:

      INV-2272   issued 2025-04-15   due 2025-05-30   $101,986.25   [6 days overdue]

    Total outstanding: $101,986.25

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-06-09 · C-08 Kesteven Industrial · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2273
- **Amount:** $68,403.65
- **Trigger:** guardrail
- **Why:** Last contacted 2025-06-05; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-06-09 · C-10 Thackeray Advisory · `first_chase`

- **Disposition:** AUTO-SEND
- **Recipient:** Beth Calder <beth.calder@thackeray.com> — tier `ap_contact`
- **Invoices:** INV-2328, INV-2327
- **Amount:** $34,668.58
- **Trigger:** ladder
- **Why:** step first_chase (offset +8d, shifted +0d for this customer's established pattern); 2 invoices consolidated into one message
- **Subject:** Reminder: INV-2328, INV-2327

<details><summary>Message body</summary>

    Hi Beth,

    The following 2 invoices are now past due on Net 45 terms:

      INV-2328   issued 2025-04-08   due 2025-05-23   $16,618.21   [17 days overdue]
      INV-2327   issued 2025-04-14   due 2025-05-29   $18,050.37   [11 days overdue]

    Total outstanding: $34,668.58

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-06-09 · C-12 Woodvale Systems · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2386
- **Amount:** $11,096.62
- **Trigger:** guardrail
- **Why:** Last contacted 2025-06-02; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-06-10 · C-10 Thackeray Advisory · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2328
- **Amount:** $16,618.21
- **Trigger:** guardrail
- **Why:** Last contacted 2025-06-09; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-06-12 · C-09 Dunmore Foods · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Owen Pryce <owen.pryce@dunmore.com> — tier `ap_contact`
- **Invoices:** INV-2294
- **Amount:** $9,222.10
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +1d for this customer's established pattern)
- **Subject:** Reminder: INV-2294

<details><summary>Message body</summary>

    Hi Owen,

    The following invoice is now past due on Net 30 terms:

      INV-2294   issued 2025-05-11   due 2025-06-10   $9,222.10   [2 days overdue]

    Total outstanding: $9,222.10

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-06-12 · C-12 Woodvale Systems · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Lucia Ferrari <lucia.ferrari@woodvale.com> — tier `ap_contact`
- **Invoices:** INV-2386
- **Amount:** $11,096.62
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2386

<details><summary>Message body</summary>

    Hi Lucia,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2386   issued 2025-05-17   due 2025-06-16   $11,096.62   [due in 4 days]

    Total: $11,096.62

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-06-16 · C-08 Kesteven Industrial · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Nadia Haddad <nadia.haddad@kesteven.com> — tier `ap_contact`
- **Invoices:** INV-2273
- **Amount:** $68,403.65
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2273

<details><summary>Message body</summary>

    Hi Nadia,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2273   issued 2025-05-09   due 2025-06-23   $68,403.65   [due in 7 days]

    Total: $68,403.65

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-06-17 · C-07 Saltmarsh Media · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Peter Lindgren <peter.lindgren@saltmarsh.com> — tier `ap_contact`
- **Invoices:** INV-2240
- **Amount:** $6,247.28
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2240

<details><summary>Message body</summary>

    Hi Peter,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2240   issued 2025-05-25   due 2025-06-24   $6,247.28   [due in 7 days]

    Total: $6,247.28

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-06-17 · C-08 Kesteven Industrial · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2273
- **Amount:** $68,403.65
- **Trigger:** guardrail
- **Why:** Last contacted 2025-06-16; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-06-18 · C-02 Cormack Retail Group · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Marcus Whitfield <marcus.whitfield@cormack.com> — tier `ap_contact`
- **Invoices:** INV-2045
- **Amount:** $5,392.58
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2045

<details><summary>Message body</summary>

    Hi Marcus,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2045   issued 2025-05-26   due 2025-06-25   $5,392.58   [due in 7 days]

    Total: $5,392.58

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-06-19 · C-10 Thackeray Advisory · `second_chase` **[J]**

- **Disposition:** HELD FOR SIGN-OFF
- **Recipient:** Beth Calder <beth.calder@thackeray.com> — tier `ap_contact`
- **Invoices:** INV-2328, INV-2327, INV-2330
- **Amount:** $49,852.72
- **Trigger:** ladder
- **Why:** step second_chase (offset +18d, shifted +0d for this customer's established pattern); 3 invoices consolidated into one message; held: $49,852.72 exceeds the $40,000.00 unattended limit
- **Subject:** Overdue: INV-2328, INV-2327, INV-2330 — $49,852.72 outstanding

<details><summary>Message body</summary>

    Hi Beth,

    I have not been able to close off the following, now 27 days past due:

      INV-2328   issued 2025-04-08   due 2025-05-23   $16,618.21   [27 days overdue]
      INV-2327   issued 2025-04-14   due 2025-05-29   $18,050.37   [21 days overdue]
      INV-2330   issued 2025-05-09   due 2025-06-23   $15,184.14   [due in 4 days]

    Total outstanding: $49,852.72

    Could you confirm a payment date this week? If there is a problem with any of
    these I would rather hear about it than keep sending reminders — a query I know
    about is something I can fix, and one I do not is something that ends up in
    front of your controller.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-06-24 · C-02 Cormack Retail Group · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2046
- **Amount:** $6,363.09
- **Trigger:** guardrail
- **Why:** Last contacted 2025-06-18; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-06-26 · C-08 Kesteven Industrial · `first_chase`

- **Disposition:** AUTO-SEND
- **Recipient:** Nadia Haddad <nadia.haddad@kesteven.com> — tier `ap_contact`
- **Invoices:** INV-2273
- **Amount:** $68,403.65
- **Trigger:** ladder
- **Why:** step first_chase (offset +8d, shifted +0d for this customer's established pattern)
- **Subject:** Reminder: INV-2273

<details><summary>Message body</summary>

    Hi Nadia,

    The following invoice is now past due on Net 45 terms:

      INV-2273   issued 2025-05-09   due 2025-06-23   $68,403.65   [3 days overdue]

    Total outstanding: $68,403.65

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-06-30 · C-02 Cormack Retail Group · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Marcus Whitfield <marcus.whitfield@cormack.com> — tier `ap_contact`
- **Invoices:** INV-2046
- **Amount:** $6,363.09
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2046

<details><summary>Message body</summary>

    Hi Marcus,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2046   issued 2025-06-01   due 2025-07-01   $6,363.09   [due in 1 days]

    Total: $6,363.09

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>


### July 2025

#### 2025-07-04 · C-08 Kesteven Industrial · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2273
- **Amount:** $68,403.65
- **Trigger:** guardrail
- **Why:** Last contacted 2025-06-26; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-07-04 · C-10 Thackeray Advisory · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Beth Calder <beth.calder@thackeray.com> — tier `ap_contact`
- **Invoices:** INV-2329
- **Amount:** $11,203.95
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2329

<details><summary>Message body</summary>

    Hi Beth,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2329   issued 2025-05-27   due 2025-07-11   $11,203.95   [due in 7 days]

    Total: $11,203.95

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-07-07 · C-07 Saltmarsh Media · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Peter Lindgren <peter.lindgren@saltmarsh.com> — tier `ap_contact`
- **Invoices:** INV-2241
- **Amount:** $6,950.71
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2241

<details><summary>Message body</summary>

    Hi Peter,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2241   issued 2025-06-14   due 2025-07-14   $6,950.71   [due in 7 days]

    Total: $6,950.71

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-07-07 · C-08 Kesteven Industrial · `second_chase` **[J]**

- **Disposition:** HELD FOR SIGN-OFF
- **Recipient:** Nadia Haddad <nadia.haddad@kesteven.com> — tier `ap_contact`
- **Invoices:** INV-2273
- **Amount:** $68,403.65
- **Trigger:** ladder
- **Why:** step second_chase (offset +18d, shifted +0d for this customer's established pattern); held: $68,403.65 exceeds the $40,000.00 unattended limit
- **Subject:** Overdue: INV-2273 — $68,403.65 outstanding

<details><summary>Message body</summary>

    Hi Nadia,

    I have not been able to close off the following, now 14 days past due:

      INV-2273   issued 2025-05-09   due 2025-06-23   $68,403.65   [14 days overdue]

    Total outstanding: $68,403.65

    Could you confirm a payment date this week? If there is a problem with any of
    these I would rather hear about it than keep sending reminders — a query I know
    about is something I can fix, and one I do not is something that ends up in
    front of your controller.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-07-07 · C-12 Woodvale Systems · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Lucia Ferrari <lucia.ferrari@woodvale.com> — tier `ap_contact`
- **Invoices:** INV-2387
- **Amount:** $6,404.08
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +30d for this customer's established pattern)
- **Subject:** Reminder: INV-2387

<details><summary>Message body</summary>

    Hi Lucia,

    The following invoice is now past due on Net 30 terms:

      INV-2387   issued 2025-05-07   due 2025-06-06   $6,404.08   [31 days overdue]

    Total outstanding: $6,404.08

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-07-09 · C-12 Woodvale Systems · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2387, INV-2386, INV-2389
- **Amount:** $30,022.74
- **Trigger:** guardrail
- **Why:** Last contacted 2025-07-07; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-07-10 · C-02 Cormack Retail Group · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Marcus Whitfield <marcus.whitfield@cormack.com> — tier `ap_contact`
- **Invoices:** INV-2044, INV-2047
- **Amount:** $18,311.12
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +28d for this customer's established pattern); 2 invoices consolidated into one message
- **Subject:** Reminder: INV-2044, INV-2047

<details><summary>Message body</summary>

    Hi Marcus,

    The following 2 invoices are now past due on Net 30 terms:

      INV-2044   issued 2025-05-12   due 2025-06-11   $10,401.70   [29 days overdue]
      INV-2047   issued 2025-06-17   due 2025-07-17   $7,909.42   [due in 7 days]

    Total outstanding: $18,311.12

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-07-14 · C-02 Cormack Retail Group · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2048
- **Amount:** $6,488.29
- **Trigger:** guardrail
- **Why:** Last contacted 2025-07-10; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-07-17 · C-07 Saltmarsh Media · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Peter Lindgren <peter.lindgren@saltmarsh.com> — tier `ap_contact`
- **Invoices:** INV-2240, INV-2242
- **Amount:** $9,512.88
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +22d for this customer's established pattern); 2 invoices consolidated into one message
- **Subject:** Reminder: INV-2240, INV-2242

<details><summary>Message body</summary>

    Hi Peter,

    The following 2 invoices are now past due on Net 30 terms:

      INV-2240   issued 2025-05-25   due 2025-06-24   $3,123.64 (of $6,247.28; $3,123.64 received)   [23 days overdue]
      INV-2242   issued 2025-06-24   due 2025-07-24   $6,389.24   [due in 7 days]

    Total outstanding: $9,512.88

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-07-17 · C-12 Woodvale Systems · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Lucia Ferrari <lucia.ferrari@woodvale.com> — tier `ap_contact`
- **Invoices:** INV-2389, INV-2388
- **Amount:** $24,213.65
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +0d for this customer's established pattern); 2 invoices consolidated into one message; customer is deteriorating, so no behavioural latitude was granted
- **Subject:** Reminder: INV-2389, INV-2388

<details><summary>Message body</summary>

    Hi Lucia,

    The following 2 invoices are now past due on Net 30 terms:

      INV-2389   issued 2025-06-16   due 2025-07-16   $12,522.04   [1 days overdue]
      INV-2388   issued 2025-06-17   due 2025-07-17   $11,691.61   [due today]

    Total outstanding: $24,213.65

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-07-21 · C-02 Cormack Retail Group · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Marcus Whitfield <marcus.whitfield@cormack.com> — tier `ap_contact`
- **Invoices:** INV-2048
- **Amount:** $6,488.29
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2048

<details><summary>Message body</summary>

    Hi Marcus,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2048   issued 2025-06-19   due 2025-07-19   $6,488.29   [2 days overdue]

    Total: $6,488.29

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-07-21 · C-11 Ingleby Transport · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Sam Ito <sam.ito@ingleby.com> — tier `ap_contact`
- **Invoices:** INV-2363
- **Amount:** $13,768.09
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +0d for this customer's established pattern)
- **Subject:** Reminder: INV-2363

<details><summary>Message body</summary>

    Hi Sam,

    The following invoice is now past due on Net 60 terms:

      INV-2363   issued 2025-05-21   due 2025-07-20   $13,768.09   [1 days overdue]

    Total outstanding: $13,768.09

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-07-21 · C-12 Woodvale Systems · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2390
- **Amount:** $12,550.72
- **Trigger:** guardrail
- **Why:** Last contacted 2025-07-17; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-07-24 · C-07 Saltmarsh Media · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2244
- **Amount:** $4,935.17
- **Trigger:** guardrail
- **Why:** Last contacted 2025-07-17; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-07-28 · C-07 Saltmarsh Media · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Peter Lindgren <peter.lindgren@saltmarsh.com> — tier `ap_contact`
- **Invoices:** INV-2244, INV-2243
- **Amount:** $12,662.06
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d); 2 invoices consolidated into one message
- **Subject:** Upcoming: INV-2244, INV-2243

<details><summary>Message body</summary>

    Hi Peter,

    A note that the following 2 invoices are due shortly. No action is needed if
    payment is already scheduled.

      INV-2244   issued 2025-07-01   due 2025-07-31   $4,935.17   [due in 3 days]
      INV-2243   issued 2025-07-04   due 2025-08-03   $7,726.89   [due in 6 days]

    Total: $12,662.06

    If anything on them needs a PO reference, a copy of the invoice, or a
    correction before them can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-07-28 · C-08 Kesteven Industrial · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Nadia Haddad <nadia.haddad@kesteven.com> — tier `ap_contact`
- **Invoices:** INV-2274
- **Amount:** $97,507.47
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2274

<details><summary>Message body</summary>

    Hi Nadia,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2274   issued 2025-06-25   due 2025-08-09   $97,507.47   [due in 12 days]

    Total: $97,507.47

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-07-28 · C-10 Thackeray Advisory · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Beth Calder <beth.calder@thackeray.com> — tier `ap_contact`
- **Invoices:** INV-2331
- **Amount:** $19,087.28
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2331

<details><summary>Message body</summary>

    Hi Beth,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2331   issued 2025-06-18   due 2025-08-02   $19,087.28   [due in 5 days]

    Total: $19,087.28

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-07-28 · C-12 Woodvale Systems · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Lucia Ferrari <lucia.ferrari@woodvale.com> — tier `ap_contact`
- **Invoices:** INV-2390, INV-2393
- **Amount:** $24,240.48
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d); 2 invoices consolidated into one message
- **Subject:** Upcoming: INV-2390, INV-2393

<details><summary>Message body</summary>

    Hi Lucia,

    A note that the following 2 invoices are due shortly. No action is needed if
    payment is already scheduled.

      INV-2390   issued 2025-06-27   due 2025-07-27   $12,550.72   [1 days overdue]
      INV-2393   issued 2025-07-04   due 2025-08-03   $11,689.76   [due in 6 days]

    Total: $24,240.48

    If anything on them needs a PO reference, a copy of the invoice, or a
    correction before them can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-07-31 · C-02 Cormack Retail Group · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Marcus Whitfield <marcus.whitfield@cormack.com> — tier `ap_contact`
- **Invoices:** INV-2049
- **Amount:** $9,668.66
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2049

<details><summary>Message body</summary>

    Hi Marcus,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2049   issued 2025-07-08   due 2025-08-07   $9,668.66   [due in 7 days]

    Total: $9,668.66

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>


### August 2025

#### 2025-08-04 · C-10 Thackeray Advisory · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2332
- **Amount:** $9,747.84
- **Trigger:** guardrail
- **Why:** Last contacted 2025-07-28; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-08-04 · C-12 Woodvale Systems · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2391
- **Amount:** $11,959.69
- **Trigger:** guardrail
- **Why:** Last contacted 2025-07-28; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-08-07 · C-10 Thackeray Advisory · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Beth Calder <beth.calder@thackeray.com> — tier `ap_contact`
- **Invoices:** INV-2332
- **Amount:** $9,747.84
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2332

<details><summary>Message body</summary>

    Hi Beth,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2332   issued 2025-06-25   due 2025-08-09   $9,747.84   [due in 2 days]

    Total: $9,747.84

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-08-07 · C-12 Woodvale Systems · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Lucia Ferrari <lucia.ferrari@woodvale.com> — tier `ap_contact`
- **Invoices:** INV-2391
- **Amount:** $11,959.69
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2391

<details><summary>Message body</summary>

    Hi Lucia,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2391   issued 2025-07-10   due 2025-08-09   $11,959.69   [due in 2 days]

    Total: $11,959.69

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-08-11 · C-02 Cormack Retail Group · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Marcus Whitfield <marcus.whitfield@cormack.com> — tier `ap_contact`
- **Invoices:** INV-2050
- **Amount:** $10,456.52
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2050

<details><summary>Message body</summary>

    Hi Marcus,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2050   issued 2025-07-19   due 2025-08-18   $10,456.52   [due in 7 days]

    Total: $10,456.52

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-08-11 · C-10 Thackeray Advisory · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2329, INV-2333
- **Amount:** $25,580.41
- **Trigger:** guardrail
- **Why:** Last contacted 2025-08-07; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-08-13 · C-02 Cormack Retail Group · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2051
- **Amount:** $11,094.38
- **Trigger:** guardrail
- **Why:** Last contacted 2025-08-11; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-08-18 · C-07 Saltmarsh Media · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Peter Lindgren <peter.lindgren@saltmarsh.com> — tier `ap_contact`
- **Invoices:** INV-2244
- **Amount:** $4,935.17
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +16d for this customer's established pattern)
- **Subject:** Reminder: INV-2244

<details><summary>Message body</summary>

    Hi Peter,

    The following invoice is now past due on Net 30 terms:

      INV-2244   issued 2025-07-01   due 2025-07-31   $4,935.17   [18 days overdue]

    Total outstanding: $4,935.17

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-08-18 · C-08 Kesteven Industrial · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Nadia Haddad <nadia.haddad@kesteven.com> — tier `ap_contact`
- **Invoices:** INV-2274, INV-2275
- **Amount:** $186,602.90
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +13d for this customer's established pattern); 2 invoices consolidated into one message
- **Subject:** Reminder: INV-2274, INV-2275

<details><summary>Message body</summary>

    Hi Nadia,

    The following 2 invoices are now past due on Net 45 terms:

      INV-2274   issued 2025-06-25   due 2025-08-09   $97,507.47   [9 days overdue]
      INV-2275   issued 2025-07-18   due 2025-09-01   $89,095.43   [due in 14 days]

    Total outstanding: $186,602.90

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-08-18 · C-10 Thackeray Advisory · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Beth Calder <beth.calder@thackeray.com> — tier `ap_contact`
- **Invoices:** INV-2333
- **Amount:** $14,376.46
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2333

<details><summary>Message body</summary>

    Hi Beth,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2333   issued 2025-07-03   due 2025-08-17   $14,376.46   [1 days overdue]

    Total: $14,376.46

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-08-18 · C-12 Woodvale Systems · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Lucia Ferrari <lucia.ferrari@woodvale.com> — tier `ap_contact`
- **Invoices:** INV-2392
- **Amount:** $13,133.01
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2392

<details><summary>Message body</summary>

    Hi Lucia,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2392   issued 2025-07-26   due 2025-08-25   $13,133.01   [due in 7 days]

    Total: $13,133.01

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-08-21 · C-02 Cormack Retail Group · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Marcus Whitfield <marcus.whitfield@cormack.com> — tier `ap_contact`
- **Invoices:** INV-2051
- **Amount:** $11,094.38
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2051

<details><summary>Message body</summary>

    Hi Marcus,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2051   issued 2025-07-21   due 2025-08-20   $11,094.38   [1 days overdue]

    Total: $11,094.38

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-08-25 · C-05 Ardley & Sons · `de_minimis_review` **[J]**

- **Disposition:** AUTO-SEND
- **Recipient:** Josh Kirby <josh.kirby@provider.example> — tier `sales_owner`
- **Invoices:** INV-2165
- **Amount:** $261.72
- **Trigger:** ladder
- **Why:** entire balance below the de-minimis threshold; routed to a human instead of chased
- **Subject:** [AR] Ardley & Sons — $261.72 ageing, below chase threshold

<details><summary>Message body</summary>

    Ardley & Sons has 1 overdue item(s) totalling $261.72, all individually below the $750.00 threshold at which we chase.

      INV-2165   issued 2025-05-20   due 2025-07-19   $261.72   [37 days overdue]

    No reminder has been sent and none will be. Chasing amounts this size costs more in staff time and goodwill than the balance is worth, and this customer has told us so.

    Your call: collect it on your next call with them, roll it into the next invoice, or write it off.

</details>

#### 2025-08-25 · C-08 Kesteven Industrial · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2274
- **Amount:** $97,507.47
- **Trigger:** guardrail
- **Why:** Last contacted 2025-08-18; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-08-26 · C-10 Thackeray Advisory · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2334
- **Amount:** $18,579.77
- **Trigger:** guardrail
- **Why:** Last contacted 2025-08-18; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-08-27 · C-02 Cormack Retail Group · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2053
- **Amount:** $10,589.54
- **Trigger:** guardrail
- **Why:** Last contacted 2025-08-21; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-08-28 · C-10 Thackeray Advisory · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Beth Calder <beth.calder@thackeray.com> — tier `ap_contact`
- **Invoices:** INV-2334
- **Amount:** $18,579.77
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2334

<details><summary>Message body</summary>

    Hi Beth,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2334   issued 2025-07-19   due 2025-09-02   $18,579.77   [due in 5 days]

    Total: $18,579.77

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>


### September 2025

#### 2025-09-01 · C-02 Cormack Retail Group · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Marcus Whitfield <marcus.whitfield@cormack.com> — tier `ap_contact`
- **Invoices:** INV-2053, INV-2052
- **Amount:** $20,829.80
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d); 2 invoices consolidated into one message
- **Subject:** Upcoming: INV-2053, INV-2052

<details><summary>Message body</summary>

    Hi Marcus,

    A note that the following 2 invoices are due shortly. No action is needed if
    payment is already scheduled.

      INV-2053   issued 2025-08-04   due 2025-09-03   $10,589.54   [due in 2 days]
      INV-2052   issued 2025-08-08   due 2025-09-07   $10,240.26   [due in 6 days]

    Total: $20,829.80

    If anything on them needs a PO reference, a copy of the invoice, or a
    correction before them can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-09-02 · C-10 Thackeray Advisory · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2331
- **Amount:** $19,087.28
- **Trigger:** guardrail
- **Why:** Last contacted 2025-08-28; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-09-02 · C-12 Woodvale Systems · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Lucia Ferrari <lucia.ferrari@woodvale.com> — tier `ap_contact`
- **Invoices:** INV-2394
- **Amount:** $8,891.26
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2394

<details><summary>Message body</summary>

    Hi Lucia,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2394   issued 2025-08-10   due 2025-09-09   $8,891.26   [due in 7 days]

    Total: $8,891.26

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-09-03 · C-12 Woodvale Systems · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2393
- **Amount:** $11,689.76
- **Trigger:** guardrail
- **Why:** Last contacted 2025-09-02; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-09-08 · C-02 Cormack Retail Group · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2054
- **Amount:** $8,474.04
- **Trigger:** guardrail
- **Why:** Last contacted 2025-09-01; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-09-08 · C-07 Saltmarsh Media · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Peter Lindgren <peter.lindgren@saltmarsh.com> — tier `ap_contact`
- **Invoices:** INV-2246
- **Amount:** $6,593.55
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2246

<details><summary>Message body</summary>

    Hi Peter,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2246   issued 2025-08-15   due 2025-09-14   $6,593.55   [due in 6 days]

    Total: $6,593.55

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-09-08 · C-10 Thackeray Advisory · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Beth Calder <beth.calder@thackeray.com> — tier `ap_contact`
- **Invoices:** INV-2331
- **Amount:** $19,087.28
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +30d for this customer's established pattern)
- **Subject:** Reminder: INV-2331

<details><summary>Message body</summary>

    Hi Beth,

    The following invoice is now past due on Net 45 terms:

      INV-2331   issued 2025-06-18   due 2025-08-02   $19,087.28   [37 days overdue]

    Total outstanding: $19,087.28

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-09-09 · C-10 Thackeray Advisory · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2331
- **Amount:** $19,087.28
- **Trigger:** guardrail
- **Why:** Last contacted 2025-09-08; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-09-11 · C-02 Cormack Retail Group · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Marcus Whitfield <marcus.whitfield@cormack.com> — tier `ap_contact`
- **Invoices:** INV-2054
- **Amount:** $8,474.04
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2054

<details><summary>Message body</summary>

    Hi Marcus,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2054   issued 2025-08-16   due 2025-09-15   $8,474.04   [due in 4 days]

    Total: $8,474.04

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-09-12 · C-12 Woodvale Systems · `first_chase`

- **Disposition:** AUTO-SEND
- **Recipient:** Lucia Ferrari <lucia.ferrari@woodvale.com> — tier `ap_contact`
- **Invoices:** INV-2393, INV-2396, INV-2395
- **Amount:** $36,957.09
- **Trigger:** ladder
- **Why:** step first_chase (offset +8d, shifted +30d for this customer's established pattern); 3 invoices consolidated into one message
- **Subject:** Reminder: INV-2393, INV-2396, INV-2395

<details><summary>Message body</summary>

    Hi Lucia,

    The following 3 invoices are now past due on Net 30 terms:

      INV-2393   issued 2025-07-04   due 2025-08-03   $11,689.76   [40 days overdue]
      INV-2396   issued 2025-08-14   due 2025-09-13   $13,165.31   [due in 1 days]
      INV-2395   issued 2025-08-15   due 2025-09-14   $12,102.02   [due in 2 days]

    Total outstanding: $36,957.09

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-09-15 · C-02 Cormack Retail Group · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2051
- **Amount:** $11,094.38
- **Trigger:** guardrail
- **Why:** Last contacted 2025-09-11; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-09-15 · C-07 Saltmarsh Media · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2245
- **Amount:** $6,278.86
- **Trigger:** guardrail
- **Why:** Last contacted 2025-09-08; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-09-17 · C-08 Kesteven Industrial · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Nadia Haddad <nadia.haddad@kesteven.com> — tier `ap_contact`
- **Invoices:** INV-2276
- **Amount:** $107,908.20
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2276

<details><summary>Message body</summary>

    Hi Nadia,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2276   issued 2025-08-17   due 2025-10-01   $107,908.20   [due in 14 days]

    Total: $107,908.20

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-09-18 · C-07 Saltmarsh Media · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Peter Lindgren <peter.lindgren@saltmarsh.com> — tier `ap_contact`
- **Invoices:** INV-2245
- **Amount:** $3,139.43
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2245

<details><summary>Message body</summary>

    Hi Peter,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2245   issued 2025-08-21   due 2025-09-20   $3,139.43 (of $6,278.86; $3,139.43 received)   [due in 2 days]

    Total: $3,139.43

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-09-18 · C-10 Thackeray Advisory · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Beth Calder <beth.calder@thackeray.com> — tier `ap_contact`
- **Invoices:** INV-2336
- **Amount:** $9,914.37
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2336

<details><summary>Message body</summary>

    Hi Beth,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2336   issued 2025-08-05   due 2025-09-19   $9,914.37   [due in 1 days]

    Total: $9,914.37

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-09-22 · C-10 Thackeray Advisory · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2335
- **Amount:** $9,656.12
- **Trigger:** guardrail
- **Why:** Last contacted 2025-09-18; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-09-24 · C-12 Woodvale Systems · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Lucia Ferrari <lucia.ferrari@woodvale.com> — tier `ap_contact`
- **Invoices:** INV-2397
- **Amount:** $14,267.10
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2397

<details><summary>Message body</summary>

    Hi Lucia,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2397   issued 2025-09-01   due 2025-10-01   $14,267.10   [due in 7 days]

    Total: $14,267.10

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-09-29 · C-07 Saltmarsh Media · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Peter Lindgren <peter.lindgren@saltmarsh.com> — tier `ap_contact`
- **Invoices:** INV-2248
- **Amount:** $5,298.50
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2248

<details><summary>Message body</summary>

    Hi Peter,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2248   issued 2025-09-06   due 2025-10-06   $5,298.50   [due in 7 days]

    Total: $5,298.50

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-09-29 · C-10 Thackeray Advisory · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Beth Calder <beth.calder@thackeray.com> — tier `ap_contact`
- **Invoices:** INV-2335
- **Amount:** $9,656.12
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2335

<details><summary>Message body</summary>

    Hi Beth,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2335   issued 2025-08-14   due 2025-09-28   $9,656.12   [1 days overdue]

    Total: $9,656.12

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-09-30 · C-02 Cormack Retail Group · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Marcus Whitfield <marcus.whitfield@cormack.com> — tier `ap_contact`
- **Invoices:** INV-2056
- **Amount:** $9,273.60
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2056

<details><summary>Message body</summary>

    Hi Marcus,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2056   issued 2025-09-07   due 2025-10-07   $9,273.60   [due in 7 days]

    Total: $9,273.60

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>


### October 2025

#### 2025-10-01 · C-02 Cormack Retail Group · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2057
- **Amount:** $7,232.24
- **Trigger:** guardrail
- **Why:** Last contacted 2025-09-30; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-10-06 · C-07 Saltmarsh Media · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2247
- **Amount:** $4,677.76
- **Trigger:** guardrail
- **Why:** Last contacted 2025-09-29; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-10-08 · C-08 Kesteven Industrial · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Nadia Haddad <nadia.haddad@kesteven.com> — tier `ap_contact`
- **Invoices:** INV-2276
- **Amount:** $107,908.20
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +13d for this customer's established pattern)
- **Subject:** Reminder: INV-2276

<details><summary>Message body</summary>

    Hi Nadia,

    The following invoice is now past due on Net 45 terms:

      INV-2276   issued 2025-08-17   due 2025-10-01   $107,908.20   [7 days overdue]

    Total outstanding: $107,908.20

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-10-08 · C-12 Woodvale Systems · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Lucia Ferrari <lucia.ferrari@woodvale.com> — tier `ap_contact`
- **Invoices:** INV-2398
- **Amount:** $12,142.21
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2398

<details><summary>Message body</summary>

    Hi Lucia,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2398   issued 2025-09-15   due 2025-10-15   $12,142.21   [due in 7 days]

    Total: $12,142.21

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-10-09 · C-07 Saltmarsh Media · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Peter Lindgren <peter.lindgren@saltmarsh.com> — tier `ap_contact`
- **Invoices:** INV-2247
- **Amount:** $4,677.76
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2247

<details><summary>Message body</summary>

    Hi Peter,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2247   issued 2025-09-12   due 2025-10-12   $4,677.76   [due in 3 days]

    Total: $4,677.76

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-10-10 · C-02 Cormack Retail Group · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Marcus Whitfield <marcus.whitfield@cormack.com> — tier `ap_contact`
- **Invoices:** INV-2057
- **Amount:** $7,232.24
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2057

<details><summary>Message body</summary>

    Hi Marcus,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2057   issued 2025-09-08   due 2025-10-08   $7,232.24   [2 days overdue]

    Total: $7,232.24

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-10-14 · C-10 Thackeray Advisory · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Beth Calder <beth.calder@thackeray.com> — tier `ap_contact`
- **Invoices:** INV-2338
- **Amount:** $12,727.84
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2338

<details><summary>Message body</summary>

    Hi Beth,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2338   issued 2025-09-06   due 2025-10-21   $12,727.84   [due in 7 days]

    Total: $12,727.84

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-10-20 · C-02 Cormack Retail Group · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Marcus Whitfield <marcus.whitfield@cormack.com> — tier `ap_contact`
- **Invoices:** INV-2055
- **Amount:** $10,693.50
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2055

<details><summary>Message body</summary>

    Hi Marcus,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2055   issued 2025-09-26   due 2025-10-26   $10,693.50   [due in 6 days]

    Total: $10,693.50

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-10-20 · C-10 Thackeray Advisory · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2336
- **Amount:** $9,914.37
- **Trigger:** guardrail
- **Why:** Last contacted 2025-10-14; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-10-20 · C-12 Woodvale Systems · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Lucia Ferrari <lucia.ferrari@woodvale.com> — tier `ap_contact`
- **Invoices:** INV-2399
- **Amount:** $5,652.84
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2399

<details><summary>Message body</summary>

    Hi Lucia,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2399   issued 2025-09-26   due 2025-10-26   $5,652.84   [due in 6 days]

    Total: $5,652.84

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-10-21 · C-09 Dunmore Foods · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Owen Pryce <owen.pryce@dunmore.com> — tier `ap_contact`
- **Invoices:** INV-2302
- **Amount:** $9,220.98
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +0d for this customer's established pattern)
- **Subject:** Reminder: INV-2302

<details><summary>Message body</summary>

    Hi Owen,

    The following invoice is now past due on Net 30 terms:

      INV-2302   issued 2025-09-20   due 2025-10-20   $9,220.98   [1 days overdue]

    Total outstanding: $9,220.98

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-10-23 · C-07 Saltmarsh Media · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Peter Lindgren <peter.lindgren@saltmarsh.com> — tier `ap_contact`
- **Invoices:** INV-2248
- **Amount:** $5,298.50
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +16d for this customer's established pattern)
- **Subject:** Reminder: INV-2248

<details><summary>Message body</summary>

    Hi Peter,

    The following invoice is now past due on Net 30 terms:

      INV-2248   issued 2025-09-06   due 2025-10-06   $5,298.50   [17 days overdue]

    Total outstanding: $5,298.50

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-10-24 · C-10 Thackeray Advisory · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Beth Calder <beth.calder@thackeray.com> — tier `ap_contact`
- **Invoices:** INV-2336, INV-2337
- **Amount:** $27,082.03
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +30d for this customer's established pattern); 2 invoices consolidated into one message
- **Subject:** Reminder: INV-2336, INV-2337

<details><summary>Message body</summary>

    Hi Beth,

    The following 2 invoices are now past due on Net 45 terms:

      INV-2336   issued 2025-08-05   due 2025-09-19   $9,914.37   [35 days overdue]
      INV-2337   issued 2025-09-15   due 2025-10-30   $17,167.66   [due in 6 days]

    Total outstanding: $27,082.03

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-10-27 · C-08 Kesteven Industrial · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Nadia Haddad <nadia.haddad@kesteven.com> — tier `ap_contact`
- **Invoices:** INV-2277
- **Amount:** $94,992.97
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2277

<details><summary>Message body</summary>

    Hi Nadia,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2277   issued 2025-09-24   due 2025-11-08   $94,992.97   [due in 12 days]

    Total: $94,992.97

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-10-27 · C-10 Thackeray Advisory · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2336
- **Amount:** $9,914.37
- **Trigger:** guardrail
- **Why:** Last contacted 2025-10-24; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-10-29 · C-07 Saltmarsh Media · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2247
- **Amount:** $4,677.76
- **Trigger:** guardrail
- **Why:** Last contacted 2025-10-23; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact


### November 2025

#### 2025-11-03 · C-02 Cormack Retail Group · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Marcus Whitfield <marcus.whitfield@cormack.com> — tier `ap_contact`
- **Invoices:** INV-2058
- **Amount:** $7,462.50
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2058

<details><summary>Message body</summary>

    Hi Marcus,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2058   issued 2025-10-11   due 2025-11-10   $7,462.50   [due in 7 days]

    Total: $7,462.50

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-11-03 · C-07 Saltmarsh Media · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Peter Lindgren <peter.lindgren@saltmarsh.com> — tier `ap_contact`
- **Invoices:** INV-2247
- **Amount:** $4,677.76
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +16d for this customer's established pattern)
- **Subject:** Reminder: INV-2247

<details><summary>Message body</summary>

    Hi Peter,

    The following invoice is now past due on Net 30 terms:

      INV-2247   issued 2025-09-12   due 2025-10-12   $4,677.76   [22 days overdue]

    Total outstanding: $4,677.76

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-11-03 · C-10 Thackeray Advisory · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Beth Calder <beth.calder@thackeray.com> — tier `ap_contact`
- **Invoices:** INV-2335
- **Amount:** $9,656.12
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +30d for this customer's established pattern)
- **Subject:** Reminder: INV-2335

<details><summary>Message body</summary>

    Hi Beth,

    The following invoice is now past due on Net 45 terms:

      INV-2335   issued 2025-08-14   due 2025-09-28   $9,656.12   [36 days overdue]

    Total outstanding: $9,656.12

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-11-03 · C-12 Woodvale Systems · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Lucia Ferrari <lucia.ferrari@woodvale.com> — tier `ap_contact`
- **Invoices:** INV-2397
- **Amount:** $14,267.10
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +30d for this customer's established pattern)
- **Subject:** Reminder: INV-2397

<details><summary>Message body</summary>

    Hi Lucia,

    The following invoice is now past due on Net 30 terms:

      INV-2397   issued 2025-09-01   due 2025-10-01   $14,267.10   [33 days overdue]

    Total outstanding: $14,267.10

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-11-05 · C-07 Saltmarsh Media · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2247
- **Amount:** $4,677.76
- **Trigger:** guardrail
- **Why:** Last contacted 2025-11-03; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-11-05 · C-10 Thackeray Advisory · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2335
- **Amount:** $9,656.12
- **Trigger:** guardrail
- **Why:** Last contacted 2025-11-03; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-11-07 · C-12 Woodvale Systems · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2401
- **Amount:** $13,702.86
- **Trigger:** guardrail
- **Why:** Last contacted 2025-11-03; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-11-13 · C-07 Saltmarsh Media · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Peter Lindgren <peter.lindgren@saltmarsh.com> — tier `ap_contact`
- **Invoices:** INV-2250
- **Amount:** $7,687.95
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2250

<details><summary>Message body</summary>

    Hi Peter,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2250   issued 2025-10-14   due 2025-11-13   $7,687.95   [due today]

    Total: $7,687.95

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-11-13 · C-12 Woodvale Systems · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Lucia Ferrari <lucia.ferrari@woodvale.com> — tier `ap_contact`
- **Invoices:** INV-2401, INV-2400
- **Amount:** $23,766.80
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d); 2 invoices consolidated into one message
- **Subject:** Upcoming: INV-2401, INV-2400

<details><summary>Message body</summary>

    Hi Lucia,

    A note that the following 2 invoices are due shortly. No action is needed if
    payment is already scheduled.

      INV-2401   issued 2025-10-15   due 2025-11-14   $13,702.86   [due in 1 days]
      INV-2400   issued 2025-10-18   due 2025-11-17   $10,063.94   [due in 4 days]

    Total: $23,766.80

    If anything on them needs a PO reference, a copy of the invoice, or a
    correction before them can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-11-14 · C-08 Kesteven Industrial · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Nadia Haddad <nadia.haddad@kesteven.com> — tier `ap_contact`
- **Invoices:** INV-2277
- **Amount:** $94,992.97
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +12d for this customer's established pattern)
- **Subject:** Reminder: INV-2277

<details><summary>Message body</summary>

    Hi Nadia,

    The following invoice is now past due on Net 45 terms:

      INV-2277   issued 2025-09-24   due 2025-11-08   $94,992.97   [6 days overdue]

    Total outstanding: $94,992.97

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-11-17 · C-02 Cormack Retail Group · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Marcus Whitfield <marcus.whitfield@cormack.com> — tier `ap_contact`
- **Invoices:** INV-2059, INV-2060
- **Amount:** $21,862.98
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d); 2 invoices consolidated into one message
- **Subject:** Upcoming: INV-2059, INV-2060

<details><summary>Message body</summary>

    Hi Marcus,

    A note that the following 2 invoices are due shortly. No action is needed if
    payment is already scheduled.

      INV-2059   issued 2025-10-23   due 2025-11-22   $13,816.70   [due in 5 days]
      INV-2060   issued 2025-10-25   due 2025-11-24   $8,046.28   [due in 7 days]

    Total: $21,862.98

    If anything on them needs a PO reference, a copy of the invoice, or a
    correction before them can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-11-17 · C-07 Saltmarsh Media · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2249
- **Amount:** $3,846.36
- **Trigger:** guardrail
- **Why:** Last contacted 2025-11-13; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-11-17 · C-12 Woodvale Systems · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2398
- **Amount:** $12,142.21
- **Trigger:** guardrail
- **Why:** Last contacted 2025-11-13; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-11-21 · C-08 Kesteven Industrial · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2277, INV-2278
- **Amount:** $178,647.18
- **Trigger:** guardrail
- **Why:** Last contacted 2025-11-14; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-11-21 · C-10 Thackeray Advisory · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Beth Calder <beth.calder@thackeray.com> — tier `ap_contact`
- **Invoices:** INV-2338
- **Amount:** $12,727.84
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +30d for this customer's established pattern)
- **Subject:** Reminder: INV-2338

<details><summary>Message body</summary>

    Hi Beth,

    The following invoice is now past due on Net 45 terms:

      INV-2338   issued 2025-09-06   due 2025-10-21   $12,727.84   [31 days overdue]

    Total outstanding: $12,727.84

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-11-24 · C-05 Ardley & Sons · `de_minimis_review` **[J]**

- **Disposition:** AUTO-SEND
- **Recipient:** Josh Kirby <josh.kirby@provider.example> — tier `sales_owner`
- **Invoices:** INV-2168, INV-2169
- **Amount:** $769.93
- **Trigger:** ladder
- **Why:** entire balance below the de-minimis threshold; routed to a human instead of chased
- **Subject:** [AR] Ardley & Sons — $769.93 ageing, below chase threshold

<details><summary>Message body</summary>

    Ardley & Sons has 2 overdue item(s) totalling $769.93, all individually below the $750.00 threshold at which we chase.

      INV-2168   issued 2025-08-07   due 2025-10-06   $383.22   [49 days overdue]
      INV-2169   issued 2025-09-19   due 2025-11-18   $386.71   [6 days overdue]

    No reminder has been sent and none will be. Chasing amounts this size costs more in staff time and goodwill than the balance is worth, and this customer has told us so.

    Your call: collect it on your next call with them, roll it into the next invoice, or write it off.

</details>

#### 2025-11-24 · C-07 Saltmarsh Media · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Peter Lindgren <peter.lindgren@saltmarsh.com> — tier `ap_contact`
- **Invoices:** INV-2249
- **Amount:** $3,846.36
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2249

<details><summary>Message body</summary>

    Hi Peter,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2249   issued 2025-10-25   due 2025-11-24   $3,846.36   [due today]

    Total: $3,846.36

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-11-24 · C-08 Kesteven Industrial · `first_chase`

- **Disposition:** AUTO-SEND
- **Recipient:** Nadia Haddad <nadia.haddad@kesteven.com> — tier `ap_contact`
- **Invoices:** INV-2277, INV-2278
- **Amount:** $178,647.18
- **Trigger:** ladder
- **Why:** step first_chase (offset +8d, shifted +12d for this customer's established pattern); 2 invoices consolidated into one message
- **Subject:** Reminder: INV-2277, INV-2278

<details><summary>Message body</summary>

    Hi Nadia,

    The following 2 invoices are now past due on Net 45 terms:

      INV-2277   issued 2025-09-24   due 2025-11-08   $94,992.97   [16 days overdue]
      INV-2278   issued 2025-10-21   due 2025-12-05   $83,654.21   [due in 11 days]

    Total outstanding: $178,647.18

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-11-24 · C-10 Thackeray Advisory · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2339
- **Amount:** $13,659.64
- **Trigger:** guardrail
- **Why:** Last contacted 2025-11-21; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-11-24 · C-12 Woodvale Systems · `first_chase`

- **Disposition:** AUTO-SEND
- **Recipient:** Lucia Ferrari <lucia.ferrari@woodvale.com> — tier `ap_contact`
- **Invoices:** INV-2398, INV-2402
- **Amount:** $24,833.89
- **Trigger:** ladder
- **Why:** step first_chase (offset +8d, shifted +30d for this customer's established pattern); 2 invoices consolidated into one message
- **Subject:** Reminder: INV-2398, INV-2402

<details><summary>Message body</summary>

    Hi Lucia,

    The following 2 invoices are now past due on Net 30 terms:

      INV-2398   issued 2025-09-15   due 2025-10-15   $12,142.21   [40 days overdue]
      INV-2402   issued 2025-10-26   due 2025-11-25   $12,691.68   [due in 1 days]

    Total outstanding: $24,833.89

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-11-25 · C-09 Dunmore Foods · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Owen Pryce <owen.pryce@dunmore.com> — tier `ap_contact`
- **Invoices:** INV-2303
- **Amount:** $10,090.80
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +0d for this customer's established pattern)
- **Subject:** Reminder: INV-2303

<details><summary>Message body</summary>

    Hi Owen,

    The following invoice is now past due on Net 30 terms:

      INV-2303   issued 2025-10-25   due 2025-11-24   $10,090.80   [1 days overdue]

    Total outstanding: $10,090.80

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-11-26 · C-12 Woodvale Systems · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2399
- **Amount:** $5,652.84
- **Trigger:** guardrail
- **Why:** Last contacted 2025-11-24; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact


### December 2025

#### 2025-12-01 · C-02 Cormack Retail Group · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Marcus Whitfield <marcus.whitfield@cormack.com> — tier `ap_contact`
- **Invoices:** INV-2058
- **Amount:** $7,462.50
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +20d for this customer's established pattern)
- **Subject:** Reminder: INV-2058

<details><summary>Message body</summary>

    Hi Marcus,

    The following invoice is now past due on Net 30 terms:

      INV-2058   issued 2025-10-11   due 2025-11-10   $7,462.50   [21 days overdue]

    Total outstanding: $7,462.50

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-12-01 · C-10 Thackeray Advisory · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Beth Calder <beth.calder@thackeray.com> — tier `ap_contact`
- **Invoices:** INV-2339, INV-2340
- **Amount:** $29,339.71
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d); 2 invoices consolidated into one message
- **Subject:** Upcoming: INV-2339, INV-2340

<details><summary>Message body</summary>

    Hi Beth,

    A note that the following 2 invoices are due shortly. No action is needed if
    payment is already scheduled.

      INV-2339   issued 2025-10-15   due 2025-11-29   $13,659.64   [2 days overdue]
      INV-2340   issued 2025-10-18   due 2025-12-02   $15,680.07   [due in 1 days]

    Total: $29,339.71

    If anything on them needs a PO reference, a copy of the invoice, or a
    correction before them can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-12-03 · C-08 Kesteven Industrial · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2279
- **Amount:** $77,053.88
- **Trigger:** guardrail
- **Why:** Last contacted 2025-11-24; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-12-04 · C-08 Kesteven Industrial · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Nadia Haddad <nadia.haddad@kesteven.com> — tier `ap_contact`
- **Invoices:** INV-2279
- **Amount:** $77,053.88
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2279

<details><summary>Message body</summary>

    Hi Nadia,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2279   issued 2025-11-02   due 2025-12-17   $77,053.88   [due in 13 days]

    Total: $77,053.88

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-12-04 · C-12 Woodvale Systems · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Lucia Ferrari <lucia.ferrari@woodvale.com> — tier `ap_contact`
- **Invoices:** INV-2403
- **Amount:** $9,572.95
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2403

<details><summary>Message body</summary>

    Hi Lucia,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2403   issued 2025-11-04   due 2025-12-04   $9,572.95   [due today]

    Total: $9,572.95

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-12-05 · C-07 Saltmarsh Media · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Peter Lindgren <peter.lindgren@saltmarsh.com> — tier `ap_contact`
- **Invoices:** INV-2250
- **Amount:** $7,687.95
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +21d for this customer's established pattern)
- **Subject:** Reminder: INV-2250

<details><summary>Message body</summary>

    Hi Peter,

    The following invoice is now past due on Net 30 terms:

      INV-2250   issued 2025-10-14   due 2025-11-13   $7,687.95   [22 days overdue]

    Total outstanding: $7,687.95

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-12-08 · C-02 Cormack Retail Group · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2061
- **Amount:** $10,208.15
- **Trigger:** guardrail
- **Why:** Last contacted 2025-12-01; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-12-08 · C-10 Thackeray Advisory · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2337
- **Amount:** $17,167.66
- **Trigger:** guardrail
- **Why:** Last contacted 2025-12-01; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-12-11 · C-02 Cormack Retail Group · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Marcus Whitfield <marcus.whitfield@cormack.com> — tier `ap_contact`
- **Invoices:** INV-2061
- **Amount:** $10,208.15
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2061

<details><summary>Message body</summary>

    Hi Marcus,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2061   issued 2025-11-15   due 2025-12-15   $10,208.15   [due in 4 days]

    Total: $10,208.15

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-12-11 · C-10 Thackeray Advisory · `first_chase`

- **Disposition:** AUTO-SEND
- **Recipient:** Beth Calder <beth.calder@thackeray.com> — tier `ap_contact`
- **Invoices:** INV-2337
- **Amount:** $17,167.66
- **Trigger:** ladder
- **Why:** step first_chase (offset +8d, shifted +30d for this customer's established pattern)
- **Subject:** Reminder: INV-2337

<details><summary>Message body</summary>

    Hi Beth,

    The following invoice is now past due on Net 45 terms:

      INV-2337   issued 2025-09-15   due 2025-10-30   $17,167.66   [42 days overdue]

    Total outstanding: $17,167.66

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-12-11 · C-12 Woodvale Systems · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2404
- **Amount:** $13,518.62
- **Trigger:** guardrail
- **Why:** Last contacted 2025-12-04; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-12-15 · C-02 Cormack Retail Group · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2059, INV-2060
- **Amount:** $21,862.98
- **Trigger:** guardrail
- **Why:** Last contacted 2025-12-11; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-12-15 · C-07 Saltmarsh Media · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Peter Lindgren <peter.lindgren@saltmarsh.com> — tier `ap_contact`
- **Invoices:** INV-2251
- **Amount:** $5,654.10
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2251

<details><summary>Message body</summary>

    Hi Peter,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2251   issued 2025-11-21   due 2025-12-21   $5,654.10   [due in 6 days]

    Total: $5,654.10

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-12-15 · C-12 Woodvale Systems · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Lucia Ferrari <lucia.ferrari@woodvale.com> — tier `ap_contact`
- **Invoices:** INV-2404
- **Amount:** $13,518.62
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2404

<details><summary>Message body</summary>

    Hi Lucia,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2404   issued 2025-11-18   due 2025-12-18   $13,518.62   [due in 3 days]

    Total: $13,518.62

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-12-17 · C-06 Northbrook Health · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Grace Oduya <grace.oduya@northbrook.com> — tier `ap_contact`
- **Invoices:** INV-2205
- **Amount:** $24,618.72
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +0d for this customer's established pattern)
- **Subject:** Reminder: INV-2205

<details><summary>Message body</summary>

    Hi Grace,

    The following invoice is now past due on Net 45 terms:

      INV-2205   issued 2025-11-01   due 2025-12-16   $24,618.72   [1 days overdue]

    Total outstanding: $24,618.72

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-12-18 · C-12 Woodvale Systems · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2400
- **Amount:** $10,063.94
- **Trigger:** guardrail
- **Why:** Last contacted 2025-12-15; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2025-12-22 · C-02 Cormack Retail Group · `first_chase`

- **Disposition:** AUTO-SEND
- **Recipient:** Marcus Whitfield <marcus.whitfield@cormack.com> — tier `ap_contact`
- **Invoices:** INV-2059, INV-2062, INV-2063
- **Amount:** $31,683.55
- **Trigger:** ladder
- **Why:** step first_chase (offset +8d, shifted +20d for this customer's established pattern); 3 invoices consolidated into one message
- **Subject:** Reminder: INV-2059, INV-2062, INV-2063

<details><summary>Message body</summary>

    Hi Marcus,

    The following 3 invoices are now past due on Net 30 terms:

      INV-2059   issued 2025-10-23   due 2025-11-22   $13,816.70   [30 days overdue]
      INV-2062   issued 2025-11-26   due 2025-12-26   $8,462.88   [due in 4 days]
      INV-2063   issued 2025-11-26   due 2025-12-26   $9,403.97   [due in 4 days]

    Total outstanding: $31,683.55

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2025-12-22 · C-07 Saltmarsh Media · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2252
- **Amount:** $5,332.79
- **Trigger:** guardrail
- **Why:** Last contacted 2025-12-15; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact


### January 2026

#### 2026-01-02 · C-07 Saltmarsh Media · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Peter Lindgren <peter.lindgren@saltmarsh.com> — tier `ap_contact`
- **Invoices:** INV-2252
- **Amount:** $5,332.79
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2252

<details><summary>Message body</summary>

    Hi Peter,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2252   issued 2025-11-27   due 2025-12-27   $5,332.79   [6 days overdue]

    Total: $5,332.79

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-01-02 · C-08 Kesteven Industrial · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Nadia Haddad <nadia.haddad@kesteven.com> — tier `ap_contact`
- **Invoices:** INV-2279
- **Amount:** $77,053.88
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +18d for this customer's established pattern)
- **Subject:** Reminder: INV-2279

<details><summary>Message body</summary>

    Hi Nadia,

    The following invoice is now past due on Net 45 terms:

      INV-2279   issued 2025-11-02   due 2025-12-17   $77,053.88   [16 days overdue]

    Total outstanding: $77,053.88

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-01-02 · C-10 Thackeray Advisory · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Beth Calder <beth.calder@thackeray.com> — tier `ap_contact`
- **Invoices:** INV-2339, INV-2340, INV-2341
- **Amount:** $46,333.88
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +30d for this customer's established pattern); 3 invoices consolidated into one message
- **Subject:** Reminder: INV-2339, INV-2340, INV-2341

<details><summary>Message body</summary>

    Hi Beth,

    The following 3 invoices are now past due on Net 45 terms:

      INV-2339   issued 2025-10-15   due 2025-11-29   $13,659.64   [34 days overdue]
      INV-2340   issued 2025-10-18   due 2025-12-02   $15,680.07   [31 days overdue]
      INV-2341   issued 2025-11-21   due 2026-01-05   $16,994.17   [due in 3 days]

    Total outstanding: $46,333.88

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-01-05 · C-07 Saltmarsh Media · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2253
- **Amount:** $5,967.72
- **Trigger:** guardrail
- **Why:** Last contacted 2026-01-02; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2026-01-05 · C-08 Kesteven Industrial · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2279
- **Amount:** $77,053.88
- **Trigger:** guardrail
- **Why:** Last contacted 2026-01-02; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2026-01-05 · C-10 Thackeray Advisory · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2342
- **Amount:** $19,249.14
- **Trigger:** guardrail
- **Why:** Last contacted 2026-01-02; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2026-01-12 · C-07 Saltmarsh Media · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Peter Lindgren <peter.lindgren@saltmarsh.com> — tier `ap_contact`
- **Invoices:** INV-2253, INV-2254
- **Amount:** $12,018.39
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d); 2 invoices consolidated into one message
- **Subject:** Upcoming: INV-2253, INV-2254

<details><summary>Message body</summary>

    Hi Peter,

    A note that the following 2 invoices are due shortly. No action is needed if
    payment is already scheduled.

      INV-2253   issued 2025-12-11   due 2026-01-10   $5,967.72   [2 days overdue]
      INV-2254   issued 2025-12-16   due 2026-01-15   $6,050.67   [due in 3 days]

    Total: $12,018.39

    If anything on them needs a PO reference, a copy of the invoice, or a
    correction before them can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-01-12 · C-08 Kesteven Industrial · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Nadia Haddad <nadia.haddad@kesteven.com> — tier `ap_contact`
- **Invoices:** INV-2280
- **Amount:** $75,332.71
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2280

<details><summary>Message body</summary>

    Hi Nadia,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2280   issued 2025-12-09   due 2026-01-23   $75,332.71   [due in 11 days]

    Total: $75,332.71

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-01-12 · C-10 Thackeray Advisory · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Beth Calder <beth.calder@thackeray.com> — tier `ap_contact`
- **Invoices:** INV-2342
- **Amount:** $19,249.14
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2342

<details><summary>Message body</summary>

    Hi Beth,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2342   issued 2025-11-26   due 2026-01-10   $19,249.14   [2 days overdue]

    Total: $19,249.14

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-01-14 · C-02 Cormack Retail Group · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Marcus Whitfield <marcus.whitfield@cormack.com> — tier `ap_contact`
- **Invoices:** INV-2066
- **Amount:** $9,329.88
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2066

<details><summary>Message body</summary>

    Hi Marcus,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2066   issued 2025-12-22   due 2026-01-21   $9,329.88   [due in 7 days]

    Total: $9,329.88

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-01-15 · C-02 Cormack Retail Group · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2065
- **Amount:** $11,506.10
- **Trigger:** guardrail
- **Why:** Last contacted 2026-01-14; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2026-01-19 · C-10 Thackeray Advisory · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2344, INV-2343
- **Amount:** $34,368.12
- **Trigger:** guardrail
- **Why:** Last contacted 2026-01-12; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2026-01-19 · C-12 Woodvale Systems · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Lucia Ferrari <lucia.ferrari@woodvale.com> — tier `ap_contact`
- **Invoices:** INV-2407, INV-2408
- **Amount:** $24,769.08
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d); 2 invoices consolidated into one message
- **Subject:** Upcoming: INV-2407, INV-2408

<details><summary>Message body</summary>

    Hi Lucia,

    A note that the following 2 invoices are due shortly. No action is needed if
    payment is already scheduled.

      INV-2407   issued 2025-12-25   due 2026-01-24   $11,249.41   [due in 5 days]
      INV-2408   issued 2025-12-26   due 2026-01-25   $13,519.67   [due in 6 days]

    Total: $24,769.08

    If anything on them needs a PO reference, a copy of the invoice, or a
    correction before them can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-01-22 · C-10 Thackeray Advisory · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Beth Calder <beth.calder@thackeray.com> — tier `ap_contact`
- **Invoices:** INV-2344, INV-2343
- **Amount:** $34,368.12
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d); 2 invoices consolidated into one message
- **Subject:** Upcoming: INV-2344, INV-2343

<details><summary>Message body</summary>

    Hi Beth,

    A note that the following 2 invoices are due shortly. No action is needed if
    payment is already scheduled.

      INV-2344   issued 2025-12-11   due 2026-01-25   $24,578.30   [due in 3 days]
      INV-2343   issued 2025-12-12   due 2026-01-26   $9,789.82   [due in 4 days]

    Total: $34,368.12

    If anything on them needs a PO reference, a copy of the invoice, or a
    correction before them can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-01-23 · C-07 Saltmarsh Media · `first_chase`

- **Disposition:** AUTO-SEND
- **Recipient:** Peter Lindgren <peter.lindgren@saltmarsh.com> — tier `ap_contact`
- **Invoices:** INV-2253, INV-2254
- **Amount:** $12,018.39
- **Trigger:** ladder
- **Why:** step first_chase (offset +8d, shifted +0d for this customer's established pattern); 2 invoices consolidated into one message; customer is deteriorating, so no behavioural latitude was granted
- **Subject:** Reminder: INV-2253, INV-2254

<details><summary>Message body</summary>

    Hi Peter,

    The following 2 invoices are now past due on Net 30 terms:

      INV-2253   issued 2025-12-11   due 2026-01-10   $5,967.72   [13 days overdue]
      INV-2254   issued 2025-12-16   due 2026-01-15   $6,050.67   [8 days overdue]

    Total outstanding: $12,018.39

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-01-26 · C-02 Cormack Retail Group · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Marcus Whitfield <marcus.whitfield@cormack.com> — tier `ap_contact`
- **Invoices:** INV-2065, INV-2064, INV-2068
- **Amount:** $27,669.14
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d); 3 invoices consolidated into one message
- **Subject:** Upcoming: INV-2065, INV-2064, INV-2068

<details><summary>Message body</summary>

    Hi Marcus,

    A note that the following 3 invoices are due shortly. No action is needed if
    payment is already scheduled.

      INV-2065   issued 2025-12-23   due 2026-01-22   $11,506.10   [4 days overdue]
      INV-2064   issued 2025-12-25   due 2026-01-24   $7,905.16   [2 days overdue]
      INV-2068   issued 2026-01-02   due 2026-02-01   $8,257.88   [due in 6 days]

    Total: $27,669.14

    If anything on them needs a PO reference, a copy of the invoice, or a
    correction before them can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-01-27 · C-02 Cormack Retail Group · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2069
- **Amount:** $10,248.79
- **Trigger:** guardrail
- **Why:** Last contacted 2026-01-26; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2026-01-27 · C-04 Vantage Metalworks · `controller`

- **Disposition:** AUTO-SEND
- **Recipient:** Sofia Bell <sofia.bell@vantage.com> — tier `controller`
- **Invoices:** INV-2143, INV-2146, INV-2145
- **Amount:** $34,921.54
- **Trigger:** ladder
- **Why:** step controller (offset +30d, shifted +2d for this customer's established pattern); 3 invoices consolidated into one message
- **Subject:** Overdue: INV-2143, INV-2146, INV-2145 — $34,921.54 outstanding

<details><summary>Message body</summary>

    Hi Sofia,

    I have not been able to close off the following, now 34 days past due:

      INV-2143   issued 2025-11-24   due 2025-12-24   $9,766.48   [34 days overdue]
      INV-2146   issued 2025-12-04   due 2026-01-03   $8,321.31   [24 days overdue]
      INV-2145   issued 2025-12-24   due 2026-01-23   $16,833.75   [4 days overdue]

    Total outstanding: $34,921.54

    Could you confirm a payment date this week? If there is a problem with any of
    these I would rather hear about it than keep sending reminders — a query I know
    about is something I can fix, and one I do not is something that ends up in
    front of your controller.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-01-27 · C-12 Woodvale Systems · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2408
- **Amount:** $13,519.67
- **Trigger:** guardrail
- **Why:** Last contacted 2026-01-19; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2026-01-28 · C-07 Saltmarsh Media · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2253
- **Amount:** $2,983.86
- **Trigger:** guardrail
- **Why:** Last contacted 2026-01-23; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact


### February 2026

#### 2026-02-02 · C-07 Saltmarsh Media · `second_chase`

- **Disposition:** AUTO-SEND
- **Recipient:** Peter Lindgren <peter.lindgren@saltmarsh.com> — tier `ap_contact`
- **Invoices:** INV-2253, INV-2254, INV-2255
- **Amount:** $15,065.96
- **Trigger:** ladder
- **Why:** step second_chase (offset +18d, shifted +0d for this customer's established pattern); 3 invoices consolidated into one message; customer is deteriorating, so no behavioural latitude was granted
- **Subject:** Overdue: INV-2253, INV-2254, INV-2255 — $15,065.96 outstanding

<details><summary>Message body</summary>

    Hi Peter,

    I have not been able to close off the following, now 23 days past due:

      INV-2253   issued 2025-12-11   due 2026-01-10   $2,983.86 (of $5,967.72; $2,983.86 received)   [23 days overdue]
      INV-2254   issued 2025-12-16   due 2026-01-15   $6,050.67   [18 days overdue]
      INV-2255   issued 2026-01-10   due 2026-02-09   $6,031.43   [due in 7 days]

    Total outstanding: $15,065.96

    Could you confirm a payment date this week? If there is a problem with any of
    these I would rather hear about it than keep sending reminders — a query I know
    about is something I can fix, and one I do not is something that ends up in
    front of your controller.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-02-04 · C-08 Kesteven Industrial · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Nadia Haddad <nadia.haddad@kesteven.com> — tier `ap_contact`
- **Invoices:** INV-2280
- **Amount:** $75,332.71
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +18d for this customer's established pattern)
- **Subject:** Reminder: INV-2280

<details><summary>Message body</summary>

    Hi Nadia,

    The following invoice is now past due on Net 45 terms:

      INV-2280   issued 2025-12-09   due 2026-01-23   $75,332.71   [12 days overdue]

    Total outstanding: $75,332.71

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-02-05 · C-02 Cormack Retail Group · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Marcus Whitfield <marcus.whitfield@cormack.com> — tier `ap_contact`
- **Invoices:** INV-2069, INV-2067
- **Amount:** $22,138.05
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d); 2 invoices consolidated into one message
- **Subject:** Upcoming: INV-2069, INV-2067

<details><summary>Message body</summary>

    Hi Marcus,

    A note that the following 2 invoices are due shortly. No action is needed if
    payment is already scheduled.

      INV-2069   issued 2026-01-04   due 2026-02-03   $10,248.79   [2 days overdue]
      INV-2067   issued 2026-01-09   due 2026-02-08   $11,889.26   [due in 3 days]

    Total: $22,138.05

    If anything on them needs a PO reference, a copy of the invoice, or a
    correction before them can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-02-09 · C-08 Kesteven Industrial · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2281
- **Amount:** $114,256.24
- **Trigger:** guardrail
- **Why:** Last contacted 2026-02-04; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2026-02-11 · C-03 Perrin Life Sciences · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Ilse Bakker <ilse.bakker@perrin.com> — tier `ap_contact`
- **Invoices:** INV-2110
- **Amount:** $39,029.86
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +0d for this customer's established pattern)
- **Subject:** Reminder: INV-2110

<details><summary>Message body</summary>

    Hi Ilse,

    The following invoice is now past due on Net 45 terms:

      INV-2110   issued 2025-12-27   due 2026-02-10   $39,029.86   [1 days overdue]

    Total outstanding: $39,029.86

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-02-16 · C-02 Cormack Retail Group · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Marcus Whitfield <marcus.whitfield@cormack.com> — tier `ap_contact`
- **Invoices:** INV-2065
- **Amount:** $11,506.10
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +24d for this customer's established pattern)
- **Subject:** Reminder: INV-2065

<details><summary>Message body</summary>

    Hi Marcus,

    The following invoice is now past due on Net 30 terms:

      INV-2065   issued 2025-12-23   due 2026-01-22   $11,506.10   [25 days overdue]

    Total outstanding: $11,506.10

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-02-16 · C-04 Vantage Metalworks · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Ravi Menon <ravi.menon@vantage.com> — tier `ap_contact`
- **Invoices:** INV-2148, INV-2147
- **Amount:** $20,411.23
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +0d for this customer's established pattern); 2 invoices consolidated into one message; customer is deteriorating, so no behavioural latitude was granted
- **Subject:** Reminder: INV-2148, INV-2147

<details><summary>Message body</summary>

    Hi Ravi,

    The following 2 invoices are now past due on Net 30 terms:

      INV-2148   issued 2026-01-12   due 2026-02-11   $9,462.81   [5 days overdue]
      INV-2147   issued 2026-01-17   due 2026-02-16   $10,948.42   [due today]

    Total outstanding: $20,411.23

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-02-16 · C-07 Saltmarsh Media · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Peter Lindgren <peter.lindgren@saltmarsh.com> — tier `ap_contact`
- **Invoices:** INV-2256
- **Amount:** $9,655.67
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2256

<details><summary>Message body</summary>

    Hi Peter,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2256   issued 2026-01-24   due 2026-02-23   $9,655.67   [due in 7 days]

    Total: $9,655.67

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-02-16 · C-08 Kesteven Industrial · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Nadia Haddad <nadia.haddad@kesteven.com> — tier `ap_contact`
- **Invoices:** INV-2281
- **Amount:** $114,256.24
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2281

<details><summary>Message body</summary>

    Hi Nadia,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2281   issued 2026-01-08   due 2026-02-22   $114,256.24   [due in 6 days]

    Total: $114,256.24

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-02-18 · C-02 Cormack Retail Group · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2064
- **Amount:** $7,905.16
- **Trigger:** guardrail
- **Why:** Last contacted 2026-02-16; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2026-02-19 · C-04 Vantage Metalworks · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2148
- **Amount:** $9,462.81
- **Trigger:** guardrail
- **Why:** Last contacted 2026-02-16; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2026-02-23 · C-05 Ardley & Sons · `de_minimis_review` **[J]**

- **Disposition:** AUTO-SEND
- **Recipient:** Josh Kirby <josh.kirby@provider.example> — tier `sales_owner`
- **Invoices:** INV-2170, INV-2171, INV-2172
- **Amount:** $1,043.47
- **Trigger:** ladder
- **Why:** entire balance below the de-minimis threshold; routed to a human instead of chased
- **Subject:** [AR] Ardley & Sons — $1,043.47 ageing, below chase threshold

<details><summary>Message body</summary>

    Ardley & Sons has 3 overdue item(s) totalling $1,043.47, all individually below the $750.00 threshold at which we chase.

      INV-2170   issued 2025-10-11   due 2025-12-10   $277.23   [75 days overdue]
      INV-2171   issued 2025-11-17   due 2026-01-16   $350.89   [38 days overdue]
      INV-2172   issued 2025-12-16   due 2026-02-14   $415.35   [9 days overdue]

    No reminder has been sent and none will be. Chasing amounts this size costs more in staff time and goodwill than the balance is worth, and this customer has told us so.

    Your call: collect it on your next call with them, roll it into the next invoice, or write it off.

</details>

#### 2026-02-23 · C-10 Thackeray Advisory · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Beth Calder <beth.calder@thackeray.com> — tier `ap_contact`
- **Invoices:** INV-2346
- **Amount:** $17,726.28
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2346

<details><summary>Message body</summary>

    Hi Beth,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2346   issued 2026-01-16   due 2026-03-02   $17,726.28   [due in 7 days]

    Total: $17,726.28

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-02-23 · C-12 Woodvale Systems · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Lucia Ferrari <lucia.ferrari@woodvale.com> — tier `ap_contact`
- **Invoices:** INV-2410
- **Amount:** $10,593.56
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +1d for this customer's established pattern)
- **Subject:** Reminder: INV-2410

<details><summary>Message body</summary>

    Hi Lucia,

    The following invoice is now past due on Net 30 terms:

      INV-2410   issued 2026-01-20   due 2026-02-19   $10,593.56   [4 days overdue]

    Total outstanding: $10,593.56

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-02-24 · C-07 Saltmarsh Media · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2257
- **Amount:** $6,652.33
- **Trigger:** guardrail
- **Why:** Last contacted 2026-02-16; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2026-02-25 · C-10 Thackeray Advisory · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2344, INV-2345
- **Amount:** $40,107.44
- **Trigger:** guardrail
- **Why:** Last contacted 2026-02-23; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2026-02-26 · C-02 Cormack Retail Group · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Marcus Whitfield <marcus.whitfield@cormack.com> — tier `ap_contact`
- **Invoices:** INV-2068
- **Amount:** $8,257.88
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +24d for this customer's established pattern)
- **Subject:** Reminder: INV-2068

<details><summary>Message body</summary>

    Hi Marcus,

    The following invoice is now past due on Net 30 terms:

      INV-2068   issued 2026-01-02   due 2026-02-01   $8,257.88   [25 days overdue]

    Total outstanding: $8,257.88

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-02-26 · C-04 Vantage Metalworks · `first_chase`

- **Disposition:** AUTO-SEND
- **Recipient:** Ravi Menon <ravi.menon@vantage.com> — tier `ap_contact`
- **Invoices:** INV-2148, INV-2147
- **Amount:** $20,411.23
- **Trigger:** ladder
- **Why:** step first_chase (offset +8d, shifted +0d for this customer's established pattern); 2 invoices consolidated into one message; customer is deteriorating, so no behavioural latitude was granted
- **Subject:** Reminder: INV-2148, INV-2147

<details><summary>Message body</summary>

    Hi Ravi,

    The following 2 invoices are now past due on Net 30 terms:

      INV-2148   issued 2026-01-12   due 2026-02-11   $9,462.81   [15 days overdue]
      INV-2147   issued 2026-01-17   due 2026-02-16   $10,948.42   [10 days overdue]

    Total outstanding: $20,411.23

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-02-26 · C-07 Saltmarsh Media · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Peter Lindgren <peter.lindgren@saltmarsh.com> — tier `ap_contact`
- **Invoices:** INV-2257
- **Amount:** $6,652.33
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2257

<details><summary>Message body</summary>

    Hi Peter,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2257   issued 2026-02-01   due 2026-03-03   $6,652.33   [due in 5 days]

    Total: $6,652.33

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>


### March 2026

#### 2026-03-02 · C-02 Cormack Retail Group · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2071
- **Amount:** $10,319.68
- **Trigger:** guardrail
- **Why:** Last contacted 2026-02-26; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2026-03-02 · C-04 Vantage Metalworks · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2148
- **Amount:** $9,462.81
- **Trigger:** guardrail
- **Why:** Last contacted 2026-02-26; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2026-03-04 · C-08 Kesteven Industrial · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Nadia Haddad <nadia.haddad@kesteven.com> — tier `ap_contact`
- **Invoices:** INV-2281
- **Amount:** $114,256.24
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +16d for this customer's established pattern)
- **Subject:** Reminder: INV-2281

<details><summary>Message body</summary>

    Hi Nadia,

    The following invoice is now past due on Net 45 terms:

      INV-2281   issued 2026-01-08   due 2026-02-22   $114,256.24   [10 days overdue]

    Total outstanding: $114,256.24

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-03-04 · C-12 Woodvale Systems · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2413
- **Amount:** $8,086.29
- **Trigger:** guardrail
- **Why:** Last contacted 2026-02-23; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2026-03-05 · C-10 Thackeray Advisory · `first_chase`

- **Disposition:** AUTO-SEND
- **Recipient:** Beth Calder <beth.calder@thackeray.com> — tier `ap_contact`
- **Invoices:** INV-2343, INV-2345
- **Amount:** $25,318.96
- **Trigger:** ladder
- **Why:** step first_chase (offset +8d, shifted +30d for this customer's established pattern); 2 invoices consolidated into one message
- **Subject:** Reminder: INV-2343, INV-2345

<details><summary>Message body</summary>

    Hi Beth,

    The following 2 invoices are now past due on Net 45 terms:

      INV-2343   issued 2025-12-12   due 2026-01-26   $9,789.82   [38 days overdue]
      INV-2345   issued 2026-01-18   due 2026-03-04   $15,529.14   [1 days overdue]

    Total outstanding: $25,318.96

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-03-05 · C-12 Woodvale Systems · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Lucia Ferrari <lucia.ferrari@woodvale.com> — tier `ap_contact`
- **Invoices:** INV-2413
- **Amount:** $8,086.29
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +0d for this customer's established pattern)
- **Subject:** Reminder: INV-2413

<details><summary>Message body</summary>

    Hi Lucia,

    The following invoice is now past due on Net 30 terms:

      INV-2413   issued 2026-02-01   due 2026-03-03   $8,086.29   [2 days overdue]

    Total outstanding: $8,086.29

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-03-09 · C-02 Cormack Retail Group · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Marcus Whitfield <marcus.whitfield@cormack.com> — tier `ap_contact`
- **Invoices:** INV-2071
- **Amount:** $10,319.68
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2071

<details><summary>Message body</summary>

    Hi Marcus,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2071   issued 2026-02-06   due 2026-03-08   $10,319.68   [1 days overdue]

    Total: $10,319.68

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-03-09 · C-04 Vantage Metalworks · `internal_sales_alert`

- **Disposition:** AUTO-SEND
- **Recipient:** Elena Duarte <elena.duarte@provider.example> — tier `sales_owner`
- **Invoices:** INV-2145, INV-2148, INV-2147
- **Amount:** $37,244.98
- **Trigger:** ladder
- **Why:** step internal_sales_alert (offset +40d, shifted +0d for this customer's established pattern); 3 invoices consolidated into one message; customer is deteriorating, so no behavioural latitude was granted
- **Subject:** [AR] Vantage Metalworks — $37,244.98 overdue, please assist

<details><summary>Message body</summary>

    Elena,

    Flagging an AR problem on your account before it escalates further.

    Customer: Vantage Metalworks (Net 30)
    Outstanding: $37,244.98
    Oldest item: 45 days past due
    Reminders sent so far: 2

      INV-2145   issued 2025-12-24   due 2026-01-23   $16,833.75   [45 days overdue]
      INV-2148   issued 2026-01-12   due 2026-02-11   $9,462.81   [26 days overdue]
      INV-2147   issued 2026-01-17   due 2026-02-16   $10,948.42   [21 days overdue]

    AP and the financial controller have both been contacted and the balance has
    not moved. The next step in policy is the customer's CEO, which I would rather
    not take without you having a conversation first.

    Can you make contact this week and let me know what you find? If there is a
    commercial reason this is being held, I need to know so I can stop chasing it.

    Thanks,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-03-11 · C-07 Saltmarsh Media · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Peter Lindgren <peter.lindgren@saltmarsh.com> — tier `ap_contact`
- **Invoices:** INV-2258
- **Amount:** $7,028.79
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2258

<details><summary>Message body</summary>

    Hi Peter,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2258   issued 2026-02-16   due 2026-03-18   $7,028.79   [due in 7 days]

    Total: $7,028.79

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-03-12 · C-08 Kesteven Industrial · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2282
- **Amount:** $80,065.78
- **Trigger:** guardrail
- **Why:** Last contacted 2026-03-04; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2026-03-13 · C-02 Cormack Retail Group · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2072
- **Amount:** $7,367.32
- **Trigger:** guardrail
- **Why:** Last contacted 2026-03-09; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2026-03-16 · C-04 Vantage Metalworks · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2150
- **Amount:** $13,070.44
- **Trigger:** guardrail
- **Why:** Last contacted 2026-03-09; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2026-03-16 · C-08 Kesteven Industrial · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Nadia Haddad <nadia.haddad@kesteven.com> — tier `ap_contact`
- **Invoices:** INV-2282
- **Amount:** $80,065.78
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2282

<details><summary>Message body</summary>

    Hi Nadia,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2282   issued 2026-02-09   due 2026-03-26   $80,065.78   [due in 10 days]

    Total: $80,065.78

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-03-18 · C-10 Thackeray Advisory · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Beth Calder <beth.calder@thackeray.com> — tier `ap_contact`
- **Invoices:** INV-2348
- **Amount:** $15,377.51
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2348

<details><summary>Message body</summary>

    Hi Beth,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2348   issued 2026-02-08   due 2026-03-25   $15,377.51   [due in 7 days]

    Total: $15,377.51

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-03-19 · C-02 Cormack Retail Group · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Marcus Whitfield <marcus.whitfield@cormack.com> — tier `ap_contact`
- **Invoices:** INV-2072
- **Amount:** $7,367.32
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2072

<details><summary>Message body</summary>

    Hi Marcus,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2072   issued 2026-02-18   due 2026-03-20   $7,367.32   [due in 1 days]

    Total: $7,367.32

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-03-19 · C-04 Vantage Metalworks · `ceo` **[J]**

- **Disposition:** HELD FOR SIGN-OFF
- **Recipient:** Frank Vantage <frank.vantage@vantage.com> — tier `ceo`
- **Invoices:** INV-2145, INV-2150, INV-2149
- **Amount:** $36,632.20
- **Trigger:** ladder
- **Why:** step ceo (offset +55d, shifted +0d for this customer's established pattern); 3 invoices consolidated into one message; customer is deteriorating, so no behavioural latitude was granted; held: policy marks the ceo step as never unattended; messages to a customer's ceo always carry a person's name, not a robot's
- **Subject:** Overdue account: Vantage Metalworks — $36,632.20

<details><summary>Message body</summary>

    Dear Frank Vantage,

    I am writing to you directly because the balance below has not been resolved
    through our normal contacts in your accounts payable and finance teams.

      INV-2145   issued 2025-12-24   due 2026-01-23   $16,833.75   [55 days overdue]
      INV-2150   issued 2026-02-19   due 2026-03-21   $13,070.44   [due in 2 days]
      INV-2149   issued 2026-02-24   due 2026-03-26   $6,728.01   [due in 7 days]

    Total outstanding: $36,632.20
    Oldest item: 55 days past due on Net 30 terms.

    We have sent 2 reminders on this balance and have not had a
    payment date. I am not aware of any dispute or query that would explain the
    delay; if one exists, I would be grateful if you could point me to it.

    Could you or a member of your team confirm when payment will be made? I would
    much prefer to resolve this between us than to take it any further.

    Yours sincerely,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-03-23 · C-02 Cormack Retail Group · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2070
- **Amount:** $8,659.09
- **Trigger:** guardrail
- **Why:** Last contacted 2026-03-19; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2026-03-23 · C-10 Thackeray Advisory · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2347
- **Amount:** $21,201.82
- **Trigger:** guardrail
- **Why:** Last contacted 2026-03-18; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2026-03-26 · C-07 Saltmarsh Media · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Peter Lindgren <peter.lindgren@saltmarsh.com> — tier `ap_contact`
- **Invoices:** INV-2259
- **Amount:** $5,761.64
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2259

<details><summary>Message body</summary>

    Hi Peter,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2259   issued 2026-03-03   due 2026-04-02   $5,761.64   [due in 7 days]

    Total: $5,761.64

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-03-30 · C-02 Cormack Retail Group · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Marcus Whitfield <marcus.whitfield@cormack.com> — tier `ap_contact`
- **Invoices:** INV-2070
- **Amount:** $8,659.09
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2070

<details><summary>Message body</summary>

    Hi Marcus,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2070   issued 2026-02-26   due 2026-03-28   $8,659.09   [2 days overdue]

    Total: $8,659.09

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-03-30 · C-10 Thackeray Advisory · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Beth Calder <beth.calder@thackeray.com> — tier `ap_contact`
- **Invoices:** INV-2347
- **Amount:** $21,201.82
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2347

<details><summary>Message body</summary>

    Hi Beth,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2347   issued 2026-02-13   due 2026-03-30   $21,201.82   [due today]

    Total: $21,201.82

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>


### April 2026

#### 2026-04-02 · C-10 Thackeray Advisory · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2346
- **Amount:** $17,726.28
- **Trigger:** guardrail
- **Why:** Last contacted 2026-03-30; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2026-04-03 · C-02 Cormack Retail Group · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2073
- **Amount:** $8,859.68
- **Trigger:** guardrail
- **Why:** Last contacted 2026-03-30; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2026-04-03 · C-03 Perrin Life Sciences · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Ilse Bakker <ilse.bakker@perrin.com> — tier `ap_contact`
- **Invoices:** INV-2113
- **Amount:** $15,113.26
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +2d for this customer's established pattern)
- **Subject:** Reminder: INV-2113

<details><summary>Message body</summary>

    Hi Ilse,

    The following invoice is now past due on Net 45 terms:

      INV-2113   issued 2026-02-14   due 2026-03-31   $15,113.26   [3 days overdue]

    Total outstanding: $15,113.26

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-04-08 · C-08 Kesteven Industrial · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Nadia Haddad <nadia.haddad@kesteven.com> — tier `ap_contact`
- **Invoices:** INV-2283
- **Amount:** $62,703.00
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2283

<details><summary>Message body</summary>

    Hi Nadia,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2283   issued 2026-03-08   due 2026-04-22   $62,703.00   [due in 14 days]

    Total: $62,703.00

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-04-09 · C-02 Cormack Retail Group · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Marcus Whitfield <marcus.whitfield@cormack.com> — tier `ap_contact`
- **Invoices:** INV-2073, INV-2074
- **Amount:** $16,411.06
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d); 2 invoices consolidated into one message
- **Subject:** Upcoming: INV-2073, INV-2074

<details><summary>Message body</summary>

    Hi Marcus,

    A note that the following 2 invoices are due shortly. No action is needed if
    payment is already scheduled.

      INV-2073   issued 2026-03-11   due 2026-04-10   $8,859.68   [due in 1 days]
      INV-2074   issued 2026-03-13   due 2026-04-12   $7,551.38   [due in 3 days]

    Total: $16,411.06

    If anything on them needs a PO reference, a copy of the invoice, or a
    correction before them can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-04-10 · C-03 Perrin Life Sciences · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2113
- **Amount:** $15,113.26
- **Trigger:** guardrail
- **Why:** Last contacted 2026-04-03; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2026-04-13 · C-02 Cormack Retail Group · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2075
- **Amount:** $11,724.82
- **Trigger:** guardrail
- **Why:** Last contacted 2026-04-09; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2026-04-13 · C-03 Perrin Life Sciences · `first_chase`

- **Disposition:** AUTO-SEND
- **Recipient:** Ilse Bakker <ilse.bakker@perrin.com> — tier `ap_contact`
- **Invoices:** INV-2113
- **Amount:** $15,113.26
- **Trigger:** ladder
- **Why:** step first_chase (offset +8d, shifted +2d for this customer's established pattern)
- **Subject:** Reminder: INV-2113

<details><summary>Message body</summary>

    Hi Ilse,

    The following invoice is now past due on Net 45 terms:

      INV-2113   issued 2026-02-14   due 2026-03-31   $15,113.26   [13 days overdue]

    Total outstanding: $15,113.26

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-04-13 · C-04 Vantage Metalworks · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Ravi Menon <ravi.menon@vantage.com> — tier `ap_contact`
- **Invoices:** INV-2152
- **Amount:** $12,242.55
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d); customer is deteriorating, so no behavioural latitude was granted
- **Subject:** Upcoming: INV-2152

<details><summary>Message body</summary>

    Hi Ravi,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2152   issued 2026-03-20   due 2026-04-19   $12,242.55   [due in 6 days]

    Total: $12,242.55

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-04-16 · C-03 Perrin Life Sciences · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2114
- **Amount:** $37,523.75
- **Trigger:** guardrail
- **Why:** Last contacted 2026-04-13; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2026-04-16 · C-10 Thackeray Advisory · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Beth Calder <beth.calder@thackeray.com> — tier `ap_contact`
- **Invoices:** INV-2349
- **Amount:** $21,334.29
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2349

<details><summary>Message body</summary>

    Hi Beth,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2349   issued 2026-03-09   due 2026-04-23   $21,334.29   [due in 7 days]

    Total: $21,334.29

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-04-17 · C-07 Saltmarsh Media · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Peter Lindgren <peter.lindgren@saltmarsh.com> — tier `ap_contact`
- **Invoices:** INV-2260
- **Amount:** $3,091.23
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2260

<details><summary>Message body</summary>

    Hi Peter,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2260   issued 2026-03-25   due 2026-04-24   $3,091.23   [due in 7 days]

    Total: $3,091.23

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-04-20 · C-02 Cormack Retail Group · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Marcus Whitfield <marcus.whitfield@cormack.com> — tier `ap_contact`
- **Invoices:** INV-2075
- **Amount:** $11,724.82
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2075

<details><summary>Message body</summary>

    Hi Marcus,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2075   issued 2026-03-21   due 2026-04-20   $11,724.82   [due today]

    Total: $11,724.82

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-04-20 · C-04 Vantage Metalworks · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2151
- **Amount:** $10,428.64
- **Trigger:** guardrail
- **Why:** Last contacted 2026-04-13; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2026-04-23 · C-03 Perrin Life Sciences · `second_chase` **[J]**

- **Disposition:** HELD FOR SIGN-OFF
- **Recipient:** Ilse Bakker <ilse.bakker@perrin.com> — tier `ap_contact`
- **Invoices:** INV-2113, INV-2114
- **Amount:** $52,637.01
- **Trigger:** ladder
- **Why:** step second_chase (offset +18d, shifted +2d for this customer's established pattern); 2 invoices consolidated into one message; held: $52,637.01 exceeds the $40,000.00 unattended limit
- **Subject:** Overdue: INV-2113, INV-2114 — $52,637.01 outstanding

<details><summary>Message body</summary>

    Hi Ilse,

    I have not been able to close off the following, now 23 days past due:

      INV-2113   issued 2026-02-14   due 2026-03-31   $15,113.26   [23 days overdue]
      INV-2114   issued 2026-02-27   due 2026-04-13   $37,523.75   [10 days overdue]

    Total outstanding: $52,637.01

    Could you confirm a payment date this week? If there is a problem with any of
    these I would rather hear about it than keep sending reminders — a query I know
    about is something I can fix, and one I do not is something that ends up in
    front of your controller.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-04-23 · C-04 Vantage Metalworks · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Ravi Menon <ravi.menon@vantage.com> — tier `ap_contact`
- **Invoices:** INV-2151
- **Amount:** $10,428.64
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2151

<details><summary>Message body</summary>

    Hi Ravi,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2151   issued 2026-03-27   due 2026-04-26   $10,428.64   [due in 3 days]

    Total: $10,428.64

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-04-27 · C-07 Saltmarsh Media · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Peter Lindgren <peter.lindgren@saltmarsh.com> — tier `ap_contact`
- **Invoices:** INV-2261
- **Amount:** $7,267.07
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2261

<details><summary>Message body</summary>

    Hi Peter,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2261   issued 2026-04-03   due 2026-05-03   $7,267.07   [due in 6 days]

    Total: $7,267.07

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-04-27 · C-10 Thackeray Advisory · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Beth Calder <beth.calder@thackeray.com> — tier `ap_contact`
- **Invoices:** INV-2348, INV-2350
- **Amount:** $29,465.43
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +30d for this customer's established pattern); 2 invoices consolidated into one message
- **Subject:** Reminder: INV-2348, INV-2350

<details><summary>Message body</summary>

    Hi Beth,

    The following 2 invoices are now past due on Net 45 terms:

      INV-2348   issued 2026-02-08   due 2026-03-25   $15,377.51   [33 days overdue]
      INV-2350   issued 2026-03-18   due 2026-05-02   $14,087.92   [due in 5 days]

    Total outstanding: $29,465.43

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-04-29 · C-03 Perrin Life Sciences · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Ilse Bakker <ilse.bakker@perrin.com> — tier `ap_contact`
- **Invoices:** INV-2115
- **Amount:** $22,789.82
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +2d for this customer's established pattern)
- **Subject:** Reminder: INV-2115

<details><summary>Message body</summary>

    Hi Ilse,

    The following invoice is now past due on Net 45 terms:

      INV-2115   issued 2026-03-12   due 2026-04-26   $22,789.82   [3 days overdue]

    Total outstanding: $22,789.82

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-04-30 · C-07 Saltmarsh Media · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2262
- **Amount:** $8,383.23
- **Trigger:** guardrail
- **Why:** Last contacted 2026-04-27; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact


### May 2026

#### 2026-05-04 · C-08 Kesteven Industrial · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Nadia Haddad <nadia.haddad@kesteven.com> — tier `ap_contact`
- **Invoices:** INV-2283, INV-2284
- **Amount:** $172,114.78
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +16d for this customer's established pattern); 2 invoices consolidated into one message
- **Subject:** Reminder: INV-2283, INV-2284

<details><summary>Message body</summary>

    Hi Nadia,

    The following 2 invoices are now past due on Net 45 terms:

      INV-2283   issued 2026-03-08   due 2026-04-22   $62,703.00   [12 days overdue]
      INV-2284   issued 2026-04-02   due 2026-05-17   $109,411.78   [due in 13 days]

    Total outstanding: $172,114.78

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-05-04 · C-10 Thackeray Advisory · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2348
- **Amount:** $15,377.51
- **Trigger:** guardrail
- **Why:** Last contacted 2026-04-27; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2026-05-06 · C-02 Cormack Retail Group · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Marcus Whitfield <marcus.whitfield@cormack.com> — tier `ap_contact`
- **Invoices:** INV-2076
- **Amount:** $6,477.99
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2076

<details><summary>Message body</summary>

    Hi Marcus,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2076   issued 2026-04-13   due 2026-05-13   $6,477.99   [due in 7 days]

    Total: $6,477.99

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-05-07 · C-03 Perrin Life Sciences · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2115
- **Amount:** $22,789.82
- **Trigger:** guardrail
- **Why:** Last contacted 2026-04-29; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2026-05-07 · C-07 Saltmarsh Media · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Peter Lindgren <peter.lindgren@saltmarsh.com> — tier `ap_contact`
- **Invoices:** INV-2262
- **Amount:** $8,383.23
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2262

<details><summary>Message body</summary>

    Hi Peter,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2262   issued 2026-04-07   due 2026-05-07   $8,383.23   [due today]

    Total: $8,383.23

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-05-08 · C-02 Cormack Retail Group · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2073
- **Amount:** $8,859.68
- **Trigger:** guardrail
- **Why:** Last contacted 2026-05-06; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2026-05-11 · C-03 Perrin Life Sciences · `first_chase`

- **Disposition:** AUTO-SEND
- **Recipient:** Ilse Bakker <ilse.bakker@perrin.com> — tier `ap_contact`
- **Invoices:** INV-2115
- **Amount:** $22,789.82
- **Trigger:** ladder
- **Why:** step first_chase (offset +8d, shifted +3d for this customer's established pattern)
- **Subject:** Reminder: INV-2115

<details><summary>Message body</summary>

    Hi Ilse,

    The following invoice is now past due on Net 45 terms:

      INV-2115   issued 2026-03-12   due 2026-04-26   $22,789.82   [15 days overdue]

    Total outstanding: $22,789.82

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-05-13 · C-04 Vantage Metalworks · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Ravi Menon <ravi.menon@vantage.com> — tier `ap_contact`
- **Invoices:** INV-2153
- **Amount:** $12,725.02
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2153

<details><summary>Message body</summary>

    Hi Ravi,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2153   issued 2026-04-20   due 2026-05-20   $12,725.02   [due in 7 days]

    Total: $12,725.02

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-05-13 · C-12 Woodvale Systems · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Lucia Ferrari <lucia.ferrari@woodvale.com> — tier `ap_contact`
- **Invoices:** INV-2418
- **Amount:** $9,450.31
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +1d for this customer's established pattern)
- **Subject:** Reminder: INV-2418

<details><summary>Message body</summary>

    Hi Lucia,

    The following invoice is now past due on Net 30 terms:

      INV-2418   issued 2026-04-11   due 2026-05-11   $9,450.31   [2 days overdue]

    Total outstanding: $9,450.31

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-05-15 · C-03 Perrin Life Sciences · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2116
- **Amount:** $33,974.70
- **Trigger:** guardrail
- **Why:** Last contacted 2026-05-11; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2026-05-15 · C-04 Vantage Metalworks · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2154
- **Amount:** $12,558.48
- **Trigger:** guardrail
- **Why:** Last contacted 2026-05-13; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2026-05-18 · C-02 Cormack Retail Group · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Marcus Whitfield <marcus.whitfield@cormack.com> — tier `ap_contact`
- **Invoices:** INV-2077, INV-2078
- **Amount:** $18,375.08
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d); 2 invoices consolidated into one message
- **Subject:** Upcoming: INV-2077, INV-2078

<details><summary>Message body</summary>

    Hi Marcus,

    A note that the following 2 invoices are due shortly. No action is needed if
    payment is already scheduled.

      INV-2077   issued 2026-04-18   due 2026-05-18   $10,350.79   [due today]
      INV-2078   issued 2026-04-22   due 2026-05-22   $8,024.29   [due in 4 days]

    Total: $18,375.08

    If anything on them needs a PO reference, a copy of the invoice, or a
    correction before them can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-05-18 · C-10 Thackeray Advisory · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Beth Calder <beth.calder@thackeray.com> — tier `ap_contact`
- **Invoices:** INV-2352
- **Amount:** $19,961.63
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2352

<details><summary>Message body</summary>

    Hi Beth,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2352   issued 2026-04-10   due 2026-05-25   $19,961.63   [due in 7 days]

    Total: $19,961.63

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-05-21 · C-03 Perrin Life Sciences · `second_chase` **[J]**

- **Disposition:** HELD FOR SIGN-OFF
- **Recipient:** Ilse Bakker <ilse.bakker@perrin.com> — tier `ap_contact`
- **Invoices:** INV-2115, INV-2116
- **Amount:** $56,764.52
- **Trigger:** ladder
- **Why:** step second_chase (offset +18d, shifted +3d for this customer's established pattern); 2 invoices consolidated into one message; held: $56,764.52 exceeds the $40,000.00 unattended limit
- **Subject:** Overdue: INV-2115, INV-2116 — $56,764.52 outstanding

<details><summary>Message body</summary>

    Hi Ilse,

    I have not been able to close off the following, now 25 days past due:

      INV-2115   issued 2026-03-12   due 2026-04-26   $22,789.82   [25 days overdue]
      INV-2116   issued 2026-03-27   due 2026-05-11   $33,974.70   [10 days overdue]

    Total outstanding: $56,764.52

    Could you confirm a payment date this week? If there is a problem with any of
    these I would rather hear about it than keep sending reminders — a query I know
    about is something I can fix, and one I do not is something that ends up in
    front of your controller.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-05-25 · C-05 Ardley & Sons · `de_minimis_review` **[J]**

- **Disposition:** AUTO-SEND
- **Recipient:** Josh Kirby <josh.kirby@provider.example> — tier `sales_owner`
- **Invoices:** INV-2173, INV-2174, INV-2175
- **Amount:** $1,024.14
- **Trigger:** ladder
- **Why:** entire balance below the de-minimis threshold; routed to a human instead of chased
- **Subject:** [AR] Ardley & Sons — $1,024.14 ageing, below chase threshold

<details><summary>Message body</summary>

    Ardley & Sons has 3 overdue item(s) totalling $1,024.14, all individually below the $750.00 threshold at which we chase.

      INV-2173   issued 2026-01-20   due 2026-03-21   $339.10   [65 days overdue]
      INV-2174   issued 2026-02-16   due 2026-04-17   $412.65   [38 days overdue]
      INV-2175   issued 2026-03-25   due 2026-05-24   $272.39   [1 days overdue]

    No reminder has been sent and none will be. Chasing amounts this size costs more in staff time and goodwill than the balance is worth, and this customer has told us so.

    Your call: collect it on your next call with them, roll it into the next invoice, or write it off.

</details>

#### 2026-05-26 · C-07 Saltmarsh Media · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Peter Lindgren <peter.lindgren@saltmarsh.com> — tier `ap_contact`
- **Invoices:** INV-2264
- **Amount:** $6,391.06
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2264

<details><summary>Message body</summary>

    Hi Peter,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2264   issued 2026-05-03   due 2026-06-02   $6,391.06   [due in 7 days]

    Total: $6,391.06

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-05-29 · C-02 Cormack Retail Group · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Marcus Whitfield <marcus.whitfield@cormack.com> — tier `ap_contact`
- **Invoices:** INV-2080
- **Amount:** $5,954.35
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2080

<details><summary>Message body</summary>

    Hi Marcus,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2080   issued 2026-05-06   due 2026-06-05   $5,954.35   [due in 7 days]

    Total: $5,954.35

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>


### June 2026

#### 2026-06-01 · C-02 Cormack Retail Group · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2081
- **Amount:** $7,220.16
- **Trigger:** guardrail
- **Why:** Last contacted 2026-05-29; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2026-06-01 · C-03 Perrin Life Sciences · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Ilse Bakker <ilse.bakker@perrin.com> — tier `ap_contact`
- **Invoices:** INV-2117
- **Amount:** $28,500.06
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +3d for this customer's established pattern)
- **Subject:** Reminder: INV-2117

<details><summary>Message body</summary>

    Hi Ilse,

    The following invoice is now past due on Net 45 terms:

      INV-2117   issued 2026-04-11   due 2026-05-26   $28,500.06   [6 days overdue]

    Total outstanding: $28,500.06

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-06-01 · C-10 Thackeray Advisory · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Beth Calder <beth.calder@thackeray.com> — tier `ap_contact`
- **Invoices:** INV-2351
- **Amount:** $11,976.02
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2351

<details><summary>Message body</summary>

    Hi Beth,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2351   issued 2026-04-23   due 2026-06-07   $11,976.02   [due in 6 days]

    Total: $11,976.02

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-06-08 · C-02 Cormack Retail Group · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Marcus Whitfield <marcus.whitfield@cormack.com> — tier `ap_contact`
- **Invoices:** INV-2081
- **Amount:** $7,220.16
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2081

<details><summary>Message body</summary>

    Hi Marcus,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2081   issued 2026-05-08   due 2026-06-07   $7,220.16   [1 days overdue]

    Total: $7,220.16

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-06-08 · C-03 Perrin Life Sciences · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2117
- **Amount:** $28,500.06
- **Trigger:** guardrail
- **Why:** Last contacted 2026-06-01; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2026-06-09 · C-02 Cormack Retail Group · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2076
- **Amount:** $6,477.99
- **Trigger:** guardrail
- **Why:** Last contacted 2026-06-08; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2026-06-11 · C-03 Perrin Life Sciences · `first_chase`

- **Disposition:** AUTO-SEND
- **Recipient:** Ilse Bakker <ilse.bakker@perrin.com> — tier `ap_contact`
- **Invoices:** INV-2117
- **Amount:** $28,500.06
- **Trigger:** ladder
- **Why:** step first_chase (offset +8d, shifted +3d for this customer's established pattern)
- **Subject:** Reminder: INV-2117

<details><summary>Message body</summary>

    Hi Ilse,

    The following invoice is now past due on Net 45 terms:

      INV-2117   issued 2026-04-11   due 2026-05-26   $28,500.06   [16 days overdue]

    Total outstanding: $28,500.06

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-06-12 · C-03 Perrin Life Sciences · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2118
- **Amount:** $29,011.08
- **Trigger:** guardrail
- **Why:** Last contacted 2026-06-11; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2026-06-16 · C-07 Saltmarsh Media · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Peter Lindgren <peter.lindgren@saltmarsh.com> — tier `ap_contact`
- **Invoices:** INV-2263
- **Amount:** $4,539.10
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2263

<details><summary>Message body</summary>

    Hi Peter,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2263   issued 2026-05-24   due 2026-06-23   $4,539.10   [due in 7 days]

    Total: $4,539.10

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-06-18 · C-02 Cormack Retail Group · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Marcus Whitfield <marcus.whitfield@cormack.com> — tier `ap_contact`
- **Invoices:** INV-2079
- **Amount:** $7,684.55
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2079

<details><summary>Message body</summary>

    Hi Marcus,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2079   issued 2026-05-18   due 2026-06-17   $7,684.55   [1 days overdue]

    Total: $7,684.55

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-06-22 · C-03 Perrin Life Sciences · `second_chase` **[J]**

- **Disposition:** HELD FOR SIGN-OFF
- **Recipient:** Ilse Bakker <ilse.bakker@perrin.com> — tier `ap_contact`
- **Invoices:** INV-2117, INV-2118, INV-2120, INV-2119
- **Amount:** $112,491.58
- **Trigger:** ladder
- **Why:** step second_chase (offset +18d, shifted +0d for this customer's established pattern); 4 invoices consolidated into one message; customer is deteriorating, so no behavioural latitude was granted; held: $112,491.58 exceeds the $40,000.00 unattended limit
- **Subject:** Overdue: 4 invoices — $112,491.58 outstanding

<details><summary>Message body</summary>

    Hi Ilse,

    I have not been able to close off the following, now 27 days past due:

      INV-2117   issued 2026-04-11   due 2026-05-26   $28,500.06   [27 days overdue]
      INV-2118   issued 2026-04-24   due 2026-06-08   $29,011.08   [14 days overdue]
      INV-2120   issued 2026-05-09   due 2026-06-23   $29,487.59   [due in 1 days]
      INV-2119   issued 2026-05-14   due 2026-06-28   $25,492.85   [due in 6 days]

    Total outstanding: $112,491.58

    Could you confirm a payment date this week? If there is a problem with any of
    these I would rather hear about it than keep sending reminders — a query I know
    about is something I can fix, and one I do not is something that ends up in
    front of your controller.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-06-22 · C-10 Thackeray Advisory · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Beth Calder <beth.calder@thackeray.com> — tier `ap_contact`
- **Invoices:** INV-2353
- **Amount:** $15,128.58
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2353

<details><summary>Message body</summary>

    Hi Beth,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2353   issued 2026-05-14   due 2026-06-28   $15,128.58   [due in 6 days]

    Total: $15,128.58

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-06-25 · C-10 Thackeray Advisory · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2352
- **Amount:** $19,961.63
- **Trigger:** guardrail
- **Why:** Last contacted 2026-06-22; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2026-06-26 · C-08 Kesteven Industrial · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Nadia Haddad <nadia.haddad@kesteven.com> — tier `ap_contact`
- **Invoices:** INV-2285
- **Amount:** $74,675.47
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2285

<details><summary>Message body</summary>

    Hi Nadia,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2285   issued 2026-05-26   due 2026-07-10   $74,675.47   [due in 14 days]

    Total: $74,675.47

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>


### July 2026

#### 2026-07-01 · C-07 Saltmarsh Media · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Peter Lindgren <peter.lindgren@saltmarsh.com> — tier `ap_contact`
- **Invoices:** INV-2265
- **Amount:** $8,015.73
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2265

<details><summary>Message body</summary>

    Hi Peter,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2265   issued 2026-06-08   due 2026-07-08   $8,015.73   [due in 7 days]

    Total: $8,015.73

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-07-02 · C-10 Thackeray Advisory · `first_chase`

- **Disposition:** AUTO-SEND
- **Recipient:** Beth Calder <beth.calder@thackeray.com> — tier `ap_contact`
- **Invoices:** INV-2352, INV-2354
- **Amount:** $26,252.96
- **Trigger:** ladder
- **Why:** step first_chase (offset +8d, shifted +30d for this customer's established pattern); 2 invoices consolidated into one message
- **Subject:** Reminder: INV-2352, INV-2354

<details><summary>Message body</summary>

    Hi Beth,

    The following 2 invoices are now past due on Net 45 terms:

      INV-2352   issued 2026-04-10   due 2026-05-25   $19,961.63   [38 days overdue]
      INV-2354   issued 2026-05-23   due 2026-07-07   $6,291.33   [due in 5 days]

    Total outstanding: $26,252.96

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-07-07 · C-07 Saltmarsh Media · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2266
- **Amount:** $7,733.98
- **Trigger:** guardrail
- **Why:** Last contacted 2026-07-01; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2026-07-08 · C-10 Thackeray Advisory · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2351
- **Amount:** $11,976.02
- **Trigger:** guardrail
- **Why:** Last contacted 2026-07-02; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2026-07-13 · C-07 Saltmarsh Media · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Peter Lindgren <peter.lindgren@saltmarsh.com> — tier `ap_contact`
- **Invoices:** INV-2266
- **Amount:** $7,733.98
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2266

<details><summary>Message body</summary>

    Hi Peter,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2266   issued 2026-06-14   due 2026-07-14   $7,733.98   [due in 1 days]

    Total: $7,733.98

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-07-14 · C-10 Thackeray Advisory · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Beth Calder <beth.calder@thackeray.com> — tier `ap_contact`
- **Invoices:** INV-2356
- **Amount:** $18,989.52
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2356

<details><summary>Message body</summary>

    Hi Beth,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2356   issued 2026-06-06   due 2026-07-21   $18,989.52   [due in 7 days]

    Total: $18,989.52

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-07-15 · C-02 Cormack Retail Group · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Marcus Whitfield <marcus.whitfield@cormack.com> — tier `ap_contact`
- **Invoices:** INV-2082, INV-2083
- **Amount:** $22,084.35
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d); 2 invoices consolidated into one message
- **Subject:** Upcoming: INV-2082, INV-2083

<details><summary>Message body</summary>

    Hi Marcus,

    A note that the following 2 invoices are due shortly. No action is needed if
    payment is already scheduled.

      INV-2082   issued 2026-06-22   due 2026-07-22   $14,060.35   [due in 7 days]
      INV-2083   issued 2026-06-22   due 2026-07-22   $8,024.00   [due in 7 days]

    Total: $22,084.35

    If anything on them needs a PO reference, a copy of the invoice, or a
    correction before them can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-07-16 · C-08 Kesteven Industrial · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Nadia Haddad <nadia.haddad@kesteven.com> — tier `ap_contact`
- **Invoices:** INV-2286
- **Amount:** $116,220.20
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2286

<details><summary>Message body</summary>

    Hi Nadia,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2286   issued 2026-06-15   due 2026-07-30   $116,220.20   [due in 14 days]

    Total: $116,220.20

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-07-16 · C-10 Thackeray Advisory · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2355
- **Amount:** $18,720.96
- **Trigger:** guardrail
- **Why:** Last contacted 2026-07-14; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2026-07-20 · C-02 Cormack Retail Group · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2084
- **Amount:** $9,801.29
- **Trigger:** guardrail
- **Why:** Last contacted 2026-07-15; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2026-07-20 · C-08 Kesteven Industrial · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2285
- **Amount:** $74,675.47
- **Trigger:** guardrail
- **Why:** Last contacted 2026-07-16; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2026-07-21 · C-03 Perrin Life Sciences · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Ilse Bakker <ilse.bakker@perrin.com> — tier `ap_contact`
- **Invoices:** INV-2122
- **Amount:** $24,731.97
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d); customer is deteriorating, so no behavioural latitude was granted
- **Subject:** Upcoming: INV-2122

<details><summary>Message body</summary>

    Hi Ilse,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2122   issued 2026-06-13   due 2026-07-28   $24,731.97   [due in 7 days]

    Total: $24,731.97

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-07-24 · C-10 Thackeray Advisory · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Beth Calder <beth.calder@thackeray.com> — tier `ap_contact`
- **Invoices:** INV-2355
- **Amount:** $18,720.96
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2355

<details><summary>Message body</summary>

    Hi Beth,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2355   issued 2026-06-08   due 2026-07-23   $18,720.96   [1 days overdue]

    Total: $18,720.96

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-07-27 · C-02 Cormack Retail Group · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Marcus Whitfield <marcus.whitfield@cormack.com> — tier `ap_contact`
- **Invoices:** INV-2084, INV-2087
- **Amount:** $19,753.82
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d); 2 invoices consolidated into one message
- **Subject:** Upcoming: INV-2084, INV-2087

<details><summary>Message body</summary>

    Hi Marcus,

    A note that the following 2 invoices are due shortly. No action is needed if
    payment is already scheduled.

      INV-2084   issued 2026-06-27   due 2026-07-27   $9,801.29   [due today]
      INV-2087   issued 2026-07-02   due 2026-08-01   $9,952.53   [due in 5 days]

    Total: $19,753.82

    If anything on them needs a PO reference, a copy of the invoice, or a
    correction before them can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-07-29 · C-03 Perrin Life Sciences · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2122
- **Amount:** $24,731.97
- **Trigger:** guardrail
- **Why:** Last contacted 2026-07-21; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2026-07-29 · C-07 Saltmarsh Media · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Peter Lindgren <peter.lindgren@saltmarsh.com> — tier `ap_contact`
- **Invoices:** INV-2265
- **Amount:** $8,015.73
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +20d for this customer's established pattern)
- **Subject:** Reminder: INV-2265

<details><summary>Message body</summary>

    Hi Peter,

    The following invoice is now past due on Net 30 terms:

      INV-2265   issued 2026-06-08   due 2026-07-08   $8,015.73   [21 days overdue]

    Total outstanding: $8,015.73

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-07-29 · C-10 Thackeray Advisory · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2353
- **Amount:** $15,128.58
- **Trigger:** guardrail
- **Why:** Last contacted 2026-07-24; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2026-07-30 · C-07 Saltmarsh Media · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2267
- **Amount:** $7,101.18
- **Trigger:** guardrail
- **Why:** Last contacted 2026-07-29; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2026-07-31 · C-03 Perrin Life Sciences · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Ilse Bakker <ilse.bakker@perrin.com> — tier `ap_contact`
- **Invoices:** INV-2122
- **Amount:** $24,731.97
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +0d for this customer's established pattern); customer is deteriorating, so no behavioural latitude was granted
- **Subject:** Reminder: INV-2122

<details><summary>Message body</summary>

    Hi Ilse,

    The following invoice is now past due on Net 45 terms:

      INV-2122   issued 2026-06-13   due 2026-07-28   $24,731.97   [3 days overdue]

    Total outstanding: $24,731.97

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>


### August 2026

#### 2026-08-04 · C-03 Perrin Life Sciences · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2121
- **Amount:** $31,165.01
- **Trigger:** guardrail
- **Why:** Last contacted 2026-07-31; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2026-08-05 · C-02 Cormack Retail Group · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2085
- **Amount:** $10,664.57
- **Trigger:** guardrail
- **Why:** Last contacted 2026-07-27; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2026-08-06 · C-02 Cormack Retail Group · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Marcus Whitfield <marcus.whitfield@cormack.com> — tier `ap_contact`
- **Invoices:** INV-2085
- **Amount:** $10,664.57
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2085

<details><summary>Message body</summary>

    Hi Marcus,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2085   issued 2026-07-13   due 2026-08-12   $10,664.57   [due in 6 days]

    Total: $10,664.57

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-08-07 · C-02 Cormack Retail Group · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2086
- **Amount:** $8,797.11
- **Trigger:** guardrail
- **Why:** Last contacted 2026-08-06; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2026-08-07 · C-08 Kesteven Industrial · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Nadia Haddad <nadia.haddad@kesteven.com> — tier `ap_contact`
- **Invoices:** INV-2286
- **Amount:** $116,220.20
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +14d for this customer's established pattern)
- **Subject:** Reminder: INV-2286

<details><summary>Message body</summary>

    Hi Nadia,

    The following invoice is now past due on Net 45 terms:

      INV-2286   issued 2026-06-15   due 2026-07-30   $116,220.20   [8 days overdue]

    Total outstanding: $116,220.20

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-08-10 · C-03 Perrin Life Sciences · `first_chase`

- **Disposition:** AUTO-SEND
- **Recipient:** Ilse Bakker <ilse.bakker@perrin.com> — tier `ap_contact`
- **Invoices:** INV-2122, INV-2121
- **Amount:** $55,896.98
- **Trigger:** ladder
- **Why:** step first_chase (offset +8d, shifted +0d for this customer's established pattern); 2 invoices consolidated into one message; customer is deteriorating, so no behavioural latitude was granted
- **Subject:** Reminder: INV-2122, INV-2121

<details><summary>Message body</summary>

    Hi Ilse,

    The following 2 invoices are now past due on Net 45 terms:

      INV-2122   issued 2026-06-13   due 2026-07-28   $24,731.97   [13 days overdue]
      INV-2121   issued 2026-06-27   due 2026-08-11   $31,165.01   [due in 1 days]

    Total outstanding: $55,896.98

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-08-10 · C-07 Saltmarsh Media · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Peter Lindgren <peter.lindgren@saltmarsh.com> — tier `ap_contact`
- **Invoices:** INV-2267
- **Amount:** $7,101.18
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2267

<details><summary>Message body</summary>

    Hi Peter,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2267   issued 2026-07-07   due 2026-08-06   $7,101.18   [4 days overdue]

    Total: $7,101.18

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-08-10 · C-09 Dunmore Foods · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Owen Pryce <owen.pryce@dunmore.com> — tier `ap_contact`
- **Invoices:** INV-2322
- **Amount:** $6,955.27
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +0d for this customer's established pattern)
- **Subject:** Reminder: INV-2322

<details><summary>Message body</summary>

    Hi Owen,

    The following invoice is now past due on Net 30 terms:

      INV-2322   issued 2026-07-09   due 2026-08-08   $6,955.27   [2 days overdue]

    Total outstanding: $6,955.27

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-08-12 · C-03 Perrin Life Sciences · `reply_ack:promise_recorded` **[J]**

- **Disposition:** AUTO-SEND
- **Recipient:** Ilse Bakker <ilse.bakker@perrin.com> — tier `ap_contact`
- **Invoices:** INV-2121
- **Amount:** $31,165.01
- **Trigger:** reply:15_reply.txt
- **Why:** Firm commitment to pay on 2026-08-29. Dunning is suppressed until 2026-09-01 and the promise is tracked. If it breaks, the ladder resumes one step harder than where it paused -- a missed commitment is worse news than simple lateness.
- **Subject:** Thank you — noted

<details><summary>Message body</summary>

    Hi Ilse,

    Thank you for confirming. I have the payment noted for 2026-08-29.

    I have noted that against the account and you will not hear from me about it
    before then.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-08-12 · C-03 Perrin Life Sciences · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2124
- **Amount:** $37,685.06
- **Trigger:** guardrail
- **Why:** Last contacted 2026-08-12; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2026-08-13 · C-05 Ardley & Sons · `reply_review:PAYMENT_PLAN_REQUEST` **[J]**

- **Disposition:** HELD FOR SIGN-OFF
- **Recipient:** Ana Belova <ana.belova@provider.example> — tier `collections`
- **Invoices:** INV-2178
- **Amount:** $269.57
- **Trigger:** reply:14_reply.txt
- **Why:** Controller to approve or refuse terms and paper them. The agent may not vary payment terms.
- **Subject:** [REVIEW] Requests a payment plan — Ardley & Sons (INV-2178)

<details><summary>Message body</summary>

    Inbound reply 14_reply.txt from tom.ashworth@ardley.com
    Classified: Requests a payment plan [PAYMENT_PLAN_REQUEST]
    Matched on: "payment plan" (request for a formal payment plan)
    Attribution: known ap_contact on C-05
    Outstanding referenced: $269.57

    AGENT READING
    Asks to spread the balance over months and offers to sign for it. Varying agreed terms is a credit decision with a cost of capital and a bad-debt implication attached. That is a person's call, always.

    ACTION REQUIRED
    Controller to approve or refuse terms and paper them. The agent may not vary payment terms.

    --- original message ---
    From: tom.ashworth@ardley.com
    Date: 2026-08-13
    Subject: RE: Invoice INV-2178

    Could we agree a payment plan across the next three months? Happy to sign
    something if you need it.

</details>

#### 2026-08-13 · C-07 Saltmarsh Media · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2268
- **Amount:** $6,768.87
- **Trigger:** guardrail
- **Why:** Last contacted 2026-08-10; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2026-08-13 · C-08 Kesteven Industrial · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2287
- **Amount:** $72,054.53
- **Trigger:** guardrail
- **Why:** Last contacted 2026-08-07; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2026-08-14 · C-04 Vantage Metalworks · `reply_review:CONTACT_CHANGE` **[J]**

- **Disposition:** HELD FOR SIGN-OFF
- **Recipient:** Ana Belova <ana.belova@provider.example> — tier `collections`
- **Invoices:** INV-2162
- **Amount:** $12,659.32
- **Trigger:** reply:06_reply.txt
- **Why:** Verify by phone against a number we already hold -- not one in this email -- that ap-team@vantage.com is genuine, then update contacts.csv by hand.
- **Subject:** [REVIEW] Asks us to redirect correspondence — Vantage Metalworks (INV-2162)

<details><summary>Message body</summary>

    Inbound reply 06_reply.txt from ravi.menon@vantage.com
    Classified: Asks us to redirect correspondence [CONTACT_CHANGE]
    Matched on: "has left the business" (instruction to redirect correspondence)
    Attribution: known ap_contact on C-04
    Outstanding referenced: $12,659.32

    AGENT READING
    Asks us to redirect all future invoices and correspondence to a new address (ap-team@vantage.com). Not applied. An emailed instruction to redirect billing is the exact shape of a payment-redirection fraud, and the agent cannot tell the difference from the text alone. Proposed for out-of-band verification instead.

    ACTION REQUIRED
    Verify by phone against a number we already hold -- not one in this email -- that ap-team@vantage.com is genuine, then update contacts.csv by hand.

    --- original message ---
    From: ravi.menon@vantage.com
    Date: 2026-08-14
    Subject: RE: Invoice INV-2162

    C-04 has left the business. Please send all future invoices and
    correspondence to ap-team@vantage.com going forward.

    Thanks

</details>

#### 2026-08-15 · C-11 Ingleby Transport · `reply_review:HARD_BOUNCE` **[J]**

- **Disposition:** HELD FOR SIGN-OFF
- **Recipient:** Ana Belova <ana.belova@provider.example> — tier `collections`
- **Invoices:** INV-2377
- **Amount:** $24,021.85
- **Trigger:** reply:09_reply.txt
- **Why:** Obtain a working AP contact for C-11; sam.ito@ingleby.com is dead. Correct contacts.csv.
- **Subject:** [REVIEW] Address does not exist (hard bounce) — Ingleby Transport (INV-2377)

<details><summary>Message body</summary>

    Inbound reply 09_reply.txt from mailer-daemon@ingleby.com
    Classified: Address does not exist (hard bounce) [HARD_BOUNCE]
    Matched on: "Undeliverable" (bounce headers / SMTP permanent-failure code)
    Attribution: unknown sender; matched via INV-2377
    Outstanding referenced: $24,021.85

    AGENT READING
    Permanent delivery failure. sam.ito@ingleby.com is suppressed and will not be written to again. Chasing continues at the next contact up the ladder -- the debt is real even though our contact record is not.

    ACTION REQUIRED
    Obtain a working AP contact for C-11; sam.ito@ingleby.com is dead. Correct contacts.csv.

    --- original message ---
    From: mailer-daemon@ingleby.com
    Date: 2026-08-15
    Subject: Undeliverable: Invoice INV-2377

    Delivery to the following recipient failed permanently:

      sam.ito@ingleby.com

    Technical details: 550 5.1.1 The email account that you tried to reach does
    not exist.

</details>

#### 2026-08-16 · C-08 Kesteven Industrial · `reply_review:PORTAL_ACK` **[J]**

- **Disposition:** HELD FOR SIGN-OFF
- **Recipient:** Ana Belova <ana.belova@provider.example> — tier `collections`
- **Invoices:** INV-2287
- **Amount:** $72,054.53
- **Trigger:** reply:10_reply.txt
- **Why:** Confirm no-reply@kesteven-ap.com is authorised on this account before acting on it.
- **Subject:** [REVIEW] AP portal auto-acknowledgement — Kesteven Industrial (INV-2287)

<details><summary>Message body</summary>

    Inbound reply 10_reply.txt from no-reply@kesteven-ap.com
    Classified: AP portal auto-acknowledgement [PORTAL_ACK]
    Matched on: "Ticket #" (no-reply portal acknowledgement)
    Attribution: unknown sender; matched via INV-2287
    Outstanding referenced: $72,054.53

    AGENT READING
    AP portal acknowledgement carrying a 10-business-day review SLA. Paused to 2026-08-30. Chasing inside a window they have told us about wastes the email and costs credibility for the one that follows. Note the sending domain (kesteven-ap.com) is not one we hold for this account (kesteven.com), so the message is treated as unverified even though its content is routine.

    ACTION REQUIRED
    Confirm no-reply@kesteven-ap.com is authorised on this account before acting on it.

    --- original message ---
    From: no-reply@kesteven-ap.com
    Date: 2026-08-16
    Subject: [Ticket #44219] Invoice INV-2287 received

    Your message has been received and a ticket has been created in our Accounts
    Payable portal. Tickets are reviewed within 10 business days. Do not reply to
    this address.

</details>

#### 2026-08-17 · C-10 Thackeray Advisory · `reply_review:DISPUTE_BILLING` **[J]**

- **Disposition:** HELD FOR SIGN-OFF
- **Recipient:** Ana Belova <ana.belova@provider.example> — tier `collections`
- **Invoices:** INV-2356
- **Amount:** $18,989.52
- **Trigger:** reply:04_reply.txt
- **Why:** Account director plus billing to produce the breakdown the customer asked for; do not chase until it is sent.
- **Subject:** [REVIEW] Disputes the amount billed — Thackeray Advisory (INV-2356)

<details><summary>Message body</summary>

    Inbound reply 04_reply.txt from beth.calder@thackeray.com
    Classified: Disputes the amount billed [DISPUTE_BILLING]
    Matched on: "can't approve" (explicit disagreement with the amount)
    Attribution: known ap_contact on C-10
    Outstanding referenced: $18,989.52

    AGENT READING
    Substantive dispute over what was billed. The clock stops entirely: while we owe them an answer they are not late, they are waiting. Chasing through a live dispute is how a billing error becomes a lost account.

    ACTION REQUIRED
    Account director plus billing to produce the breakdown the customer asked for; do not chase until it is sent.

    --- original message ---
    From: beth.calder@thackeray.com
    Date: 2026-08-17
    Subject: RE: Invoice INV-2356 - query

    Hello,

    We can't approve this. The hours billed for the June engagement don't match what
    our project lead signed off - we show 112 hours, you have invoiced 140. Also the
    rate on line 3 looks like the old rate.

    Holding payment until this is resolved. Can someone come back to us with a
    breakdown?

    C-10

</details>

#### 2026-08-17 · C-04 Vantage Metalworks · `reply_review:DISPUTE_PO` **[J]**

- **Disposition:** HELD FOR SIGN-OFF
- **Recipient:** Ana Belova <ana.belova@provider.example> — tier `collections`
- **Invoices:** INV-2161
- **Amount:** $7,045.90
- **Trigger:** reply:20_reply.txt
- **Why:** Billing to reissue with PO-77431 and confirm receipt.
- **Subject:** [REVIEW] PO reference wrong; will auto-reject — Vantage Metalworks (INV-2161)

<details><summary>Message body</summary>

    Inbound reply 20_reply.txt from ravi.menon@vantage.com
    Classified: PO reference wrong; will auto-reject [DISPUTE_PO]
    Matched on: "PO number on this invoice is wrong" (purchase-order mismatch)
    Attribution: known ap_contact on C-04
    Outstanding referenced: $7,045.90

    AGENT READING
    Wrong PO reference; their system rejects on mismatch. Dunning stops. No reminder can fix this -- the invoice is uncollectable in its current form and only a reissue moves it.

    ACTION REQUIRED
    Billing to reissue with PO-77431 and confirm receipt.

    --- original message ---
    From: ravi.menon@vantage.com
    Date: 2026-08-17
    Subject: RE: Invoice INV-2161

    The PO number on this invoice is wrong - it should be PO-77431, not the one
    shown. Our system auto-rejects on PO mismatch so this will need reissuing.

</details>

#### 2026-08-17 · C-02 Cormack Retail Group · `due_reminder`

- **Disposition:** AUTO-SEND
- **Recipient:** Marcus Whitfield <marcus.whitfield@cormack.com> — tier `ap_contact`
- **Invoices:** INV-2083, INV-2086
- **Amount:** $16,821.11
- **Trigger:** ladder
- **Why:** step due_reminder (offset +1d, shifted +24d for this customer's established pattern); 2 invoices consolidated into one message
- **Subject:** Reminder: INV-2083, INV-2086

<details><summary>Message body</summary>

    Hi Marcus,

    The following 2 invoices are now past due on Net 30 terms:

      INV-2083   issued 2026-06-22   due 2026-07-22   $8,024.00   [26 days overdue]
      INV-2086   issued 2026-07-15   due 2026-08-14   $8,797.11   [3 days overdue]

    Total outstanding: $16,821.11

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-08-17 · C-08 Kesteven Industrial · `first_chase`

- **Disposition:** AUTO-SEND
- **Recipient:** Nadia Haddad <nadia.haddad@kesteven.com> — tier `ap_contact`
- **Invoices:** INV-2286
- **Amount:** $116,220.20
- **Trigger:** ladder
- **Why:** step first_chase (offset +8d, shifted +14d for this customer's established pattern)
- **Subject:** Reminder: INV-2286

<details><summary>Message body</summary>

    Hi Nadia,

    The following invoice is now past due on Net 45 terms:

      INV-2286   issued 2026-06-15   due 2026-07-30   $116,220.20   [18 days overdue]

    Total outstanding: $116,220.20

    If payment is already in a run, just reply with the date and I will close this
    off. If something is blocking it — a missing PO, a query on the amount, an
    invoice you never received — let me know and I will get it resolved rather than
    chase you again.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-08-18 · C-09 Dunmore Foods · `reply_noted:OUT_OF_OFFICE` **[J]**

- **Disposition:** NO ACTION
- **Invoices:** INV-2324
- **Amount:** $6,758.56
- **Trigger:** reply:01_reply.txt
- **Why:** Autoresponder, not a person. Contact paused until 2026-09-01. This is explicitly not treated as engagement: the ladder position does not move and the invoice is no less overdue for it.
- **Subject:** No response sent — Out-of-office auto-reply

#### 2026-08-18 · C-02 Cormack Retail Group · `reply_review:INVOICE_NOT_RECEIVED` **[J]**

- **Disposition:** HELD FOR SIGN-OFF
- **Recipient:** Ana Belova <ana.belova@provider.example> — tier `collections`
- **Invoices:** INV-2085
- **Amount:** $10,664.57
- **Trigger:** reply:13_reply.txt
- **Why:** Reissue the invoice carrying the PO reference they require.
- **Subject:** [REVIEW] Says the invoice never arrived — Cormack Retail Group (INV-2085)

<details><summary>Message body</summary>

    Inbound reply 13_reply.txt from marcus.whitfield@cormack.com
    Classified: Says the invoice never arrived [INVOICE_NOT_RECEIVED]
    Matched on: "never received this invoice" (invoice never arrived)
    Attribution: known ap_contact on C-02
    Outstanding referenced: $10,664.57

    AGENT READING
    Says the invoice never arrived and cannot be processed without a PO. Reminders are pointless until it is reissued, so the clock stops and the work lands on us.

    ACTION REQUIRED
    Reissue the invoice carrying the PO reference they require.

    --- original message ---
    From: marcus.whitfield@cormack.com
    Date: 2026-08-18
    Subject: RE: Invoice INV-2085

    We never received this invoice. Can you resend it with the PO number on it?
    We can't process anything without a PO reference.

</details>

#### 2026-08-19 · C-06 Northbrook Health · `reply_ack:payment_verified` **[J]**

- **Disposition:** AUTO-SEND
- **Recipient:** Grace Oduya <grace.oduya@northbrook.com> — tier `ap_contact`
- **Invoices:** INV-2231
- **Trigger:** reply:02_reply.txt
- **Why:** Claim checked against the payment record and confirmed: INV-2231 settled in full on 2026-08-11 ($34,354.30). The accounting export still shows it open, so the customer is right and our books are wrong. Chasing stops immediately and the discrepancy is raised as a ledger exception rather than argued.
- **Subject:** Thank you — closed off

<details><summary>Message body</summary>

    Hi Grace,

    Thank you, and apologies for the chase. I have located the payment and the
    invoice is closed at our end; INV-2231 was settled in full on 2026-08-11.

    The reminder was sent because our accounting export had this still showing as
    open. That is our error, not yours, and I have raised it internally so it does
    not happen again.

    Nothing further is needed from you.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-08-19 · C-12 Woodvale Systems · `reply_noted:ACKNOWLEDGEMENT` **[J]**

- **Disposition:** NO ACTION
- **Invoices:** INV-2431
- **Amount:** $11,706.36
- **Trigger:** reply:08_reply.txt
- **Why:** Acknowledges the reminder and commits to nothing. Bought a short pause, nothing more: the ladder position does not reset, so the next message is the next step up rather than a repeat of the last one.
- **Subject:** No response sent — Acknowledges, commits to nothing

#### 2026-08-19 · C-06 Northbrook Health · `reply_review:DOCUMENT_REQUEST` **[J]**

- **Disposition:** HELD FOR SIGN-OFF
- **Recipient:** Ana Belova <ana.belova@provider.example> — tier `collections`
- **Invoices:** INV-2229
- **Amount:** $26,801.74
- **Trigger:** reply:16_reply.txt
- **Why:** Prepare the document, confirm the requester is entitled to it, and send it manually.
- **Subject:** [REVIEW] Wants a document from us before paying — Northbrook Health (INV-2229)

<details><summary>Message body</summary>

    Inbound reply 16_reply.txt from grace.oduya@northbrook.com
    Classified: Wants a document from us before paying [DOCUMENT_REQUEST]
    Matched on: "full statement" (request for a document from us)
    Attribution: known ap_contact on C-06
    Outstanding referenced: $26,801.74

    AGENT READING
    They want something from us before they will pay. The agent will assemble it but will not release it: sending a statement or an invoice copy is a disclosure decision, and disclosure is a human's call, particularly when the requester is not a contact we hold.

    ACTION REQUIRED
    Prepare the document, confirm the requester is entitled to it, and send it manually.

    --- original message ---
    From: grace.oduya@northbrook.com
    Date: 2026-08-19
    Subject: RE: Invoice INV-2229

    Before we process anything further, can you send a full statement of account
    for the last twelve months? We want to reconcile at our end first.

</details>

#### 2026-08-20 · C-02 Cormack Retail Group · `reply_review:PAYMENT_CLAIMED` **[J]**

- **Disposition:** HELD FOR SIGN-OFF
- **Recipient:** Ana Belova <ana.belova@provider.example> — tier `collections`
- **Invoices:** INV-2087
- **Amount:** $9,952.53
- **Trigger:** reply:03_reply.txt
- **Why:** Ask for remittance detail on INV-2087 and check for unapplied cash before chasing again.
- **Subject:** [REVIEW] Claims already paid — Cormack Retail Group (INV-2087)

<details><summary>Message body</summary>

    Inbound reply 03_reply.txt from marcus.whitfield@cormack.com
    Classified: Claims already paid [PAYMENT_CLAIMED]
    Matched on: "already settled" (assertion that payment has already been made)
    Attribution: known ap_contact on C-02
    Outstanding referenced: $9,952.53

    AGENT READING
    Customer states INV-2087 is settled, but no matching receipt exists in the payment record. The agent neither accepts nor rejects this: it pauses, asks for the remittance, and puts it in front of a person. Writing off on an unverified assertion and calling the customer wrong are both bad outcomes.

    ACTION REQUIRED
    Ask for remittance detail on INV-2087 and check for unapplied cash before chasing again.

    --- original message ---
    From: marcus.whitfield@cormack.com
    Date: 2026-08-20
    Subject: RE: Invoice INV-2087

    We've already settled this one. Nothing outstanding at our end.

    C-02

</details>

#### 2026-08-20 · C-01 Halvorsen Logistics · `reply_review:INVOICE_NOT_RECOGNISED` **[J]**

- **Disposition:** HELD FOR SIGN-OFF
- **Recipient:** Ana Belova <ana.belova@provider.example> — tier `collections`
- **Invoices:** INV-2033
- **Amount:** $18,548.72
- **Trigger:** reply:12_reply.txt
- **Why:** Reconcile our reference against theirs before any further contact. They quote INV-9911, which is not in our ledger at all.
- **Subject:** [REVIEW] Does not recognise the invoice reference — Halvorsen Logistics (INV-2033)

<details><summary>Message body</summary>

    Inbound reply 12_reply.txt from dana.reyes@halvorsen.com
    Classified: Does not recognise the invoice reference [INVOICE_NOT_RECOGNISED]
    Matched on: "Which invoice is this" (reference not recognised by the customer)
    Attribution: known ap_contact on C-01
    Outstanding referenced: $18,548.72

    AGENT READING
    The customer cannot find the invoice we are chasing. They quote INV-9911, which is not in our ledger at all. Either our reference is wrong or theirs is, and pressing harder on a reference they cannot match just makes us look careless.

    ACTION REQUIRED
    Reconcile our reference against theirs before any further contact. They quote INV-9911, which is not in our ledger at all.

    --- original message ---
    From: dana.reyes@halvorsen.com
    Date: 2026-08-20
    Subject: RE: Invoice INV-2033

    Which invoice is this about? The one you reference doesn't match anything in
    our system. We show INV-9911 as the only open item.

</details>

#### 2026-08-20 · C-10 Thackeray Advisory · `reply_review:DOCUMENT_REQUEST` **[J]**

- **Disposition:** HELD FOR SIGN-OFF
- **Recipient:** Ana Belova <ana.belova@provider.example> — tier `collections`
- **Invoices:** INV-2357
- **Amount:** $13,915.41
- **Trigger:** reply:17_reply.txt
- **Why:** Confirm helen.stubbs@thackeray.com is authorised on this account before acting on it. Prepare the document, confirm the requester is entitled to it, and send it manually.
- **Subject:** [REVIEW] Wants a document from us before paying — Thackeray Advisory (INV-2357)

<details><summary>Message body</summary>

    Inbound reply 17_reply.txt from helen.stubbs@thackeray.com
    Classified: Wants a document from us before paying [DOCUMENT_REQUEST]
    Matched on: "don't have visibility" (request for a document from us)
    Attribution: unknown sender; matched via INV-2357
    Outstanding referenced: $13,915.41

    AGENT READING
    They want something from us before they will pay. The agent will assemble it but will not release it: sending a statement or an invoice copy is a disclosure decision, and disclosure is a human's call, particularly when the requester is not a contact we hold.

    ACTION REQUIRED
    Confirm helen.stubbs@thackeray.com is authorised on this account before acting on it. Prepare the document, confirm the requester is entitled to it, and send it manually.

    --- original message ---
    From: helen.stubbs@thackeray.com
    Date: 2026-08-20
    Subject: FW: Invoice INV-2357

    Copying myself in - I've picked this up while the AP team is short staffed.
    I don't have visibility of the original invoice, can you forward it?

</details>

#### 2026-08-20 · C-07 Saltmarsh Media · `pre_due_courtesy`

- **Disposition:** AUTO-SEND
- **Recipient:** Peter Lindgren <peter.lindgren@saltmarsh.com> — tier `ap_contact`
- **Invoices:** INV-2268
- **Amount:** $6,768.87
- **Trigger:** ladder
- **Why:** step pre_due_courtesy (offset -7d)
- **Subject:** Upcoming: INV-2268

<details><summary>Message body</summary>

    Hi Peter,

    A note that the following invoice is due shortly. No action is needed if
    payment is already scheduled.

      INV-2268   issued 2026-07-21   due 2026-08-20   $6,768.87   [due today]

    Total: $6,768.87

    If anything on it needs a PO reference, a copy of the invoice, or a
    correction before it can be processed, tell me now and I will sort it out
    well ahead of the due date.

    Best regards,
    Ana Belova
    Accounts Receivable
    ana.belova@provider.example

</details>

#### 2026-08-21 · C-07 Saltmarsh Media · `reply_review:PARTIAL_PAYMENT_PROPOSAL` **[J]**

- **Disposition:** HELD FOR SIGN-OFF
- **Recipient:** Ana Belova <ana.belova@provider.example> — tier `collections`
- **Invoices:** INV-2267
- **Amount:** $7,101.18
- **Trigger:** reply:05_reply.txt
- **Why:** Approve or counter the split; the agent will hold the clock either way.
- **Subject:** [REVIEW] Proposes paying in instalments — Saltmarsh Media (INV-2267)

<details><summary>Message body</summary>

    Inbound reply 05_reply.txt from peter.lindgren@saltmarsh.com
    Classified: Proposes paying in instalments [PARTIAL_PAYMENT_PROPOSAL]
    Matched on: "50% this Friday and the balance" (offer to split the payment)
    Attribution: known ap_contact on C-07
    Outstanding referenced: $7,101.18

    AGENT READING
    Offers to pay in two parts, completing 2026-08-30. Worth noting this customer settles roughly half their invoices in two instalments as a matter of habit, so this is their normal behaviour rather than a distress signal. Accepting still changes agreed terms, so it goes to a human.

    ACTION REQUIRED
    Approve or counter the split; the agent will hold the clock either way.

    --- original message ---
    From: peter.lindgren@saltmarsh.com
    Date: 2026-08-21
    Subject: RE: Invoice INV-2267

    Cash is tight this month. We can send 50% this Friday and the balance on the
    30th. Let me know if that works.

    C-07

</details>

#### 2026-08-21 · C-03 Perrin Life Sciences · `reply_review:LEGAL_REFERRAL` **[J]**

- **Disposition:** HELD FOR SIGN-OFF
- **Recipient:** Ana Belova <ana.belova@provider.example> — tier `collections`
- **Invoices:** INV-2122
- **Amount:** $24,731.97
- **Trigger:** reply:11_reply.txt
- **Why:** Hand the whole account to the controller. No further automated contact of any kind, on any invoice, ever.
- **Subject:** [REVIEW] Referred to legal counsel — Perrin Life Sciences (INV-2122)

<details><summary>Message body</summary>

    Inbound reply 11_reply.txt from ilse.bakker@perrin.com
    Classified: Referred to legal counsel [LEGAL_REFERRAL]
    Matched on: "legal counsel" (referral to legal representation)
    Attribution: known ap_contact on C-03
    Outstanding referenced: $24,731.97

    AGENT READING
    Account referred to legal counsel. Every automated message on this account stops permanently -- once counsel is involved, an unattended dunning email is a liability, not a collection.

    ACTION REQUIRED
    Hand the whole account to the controller. No further automated contact of any kind, on any invoice, ever.

    --- original message ---
    From: ilse.bakker@perrin.com
    Date: 2026-08-21
    Subject: RE: Invoice INV-2122

    We do not accept the amounts claimed. All further correspondence on this
    account should be directed to our legal counsel, who will respond in due
    course.

</details>

#### 2026-08-21 · C-02 Cormack Retail Group · `cadence_hold`

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2083
- **Amount:** $8,024.00
- **Trigger:** guardrail
- **Why:** Last contacted 2026-08-17; policy requires 10 days between messages to one customer. Deferred, not cancelled.
- **Subject:** Deferred — too soon after the last contact

#### 2026-08-21 · C-03 Perrin Life Sciences · `frozen` **[J]**

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2122, INV-2124
- **Amount:** $62,417.03
- **Trigger:** guardrail
- **Why:** Account frozen on 2026-08-21 by 11_reply.txt (LEGAL_REFERRAL). 2 invoice(s) would otherwise have been chased today. Nothing automated leaves this account until a person clears the flag.
- **Subject:** Suppressed — account frozen (LEGAL_REFERRAL)

#### 2026-08-22 · C-05 Ardley & Sons · `reply_review:RELATIONSHIP_THREAT` **[J]**

- **Disposition:** HELD FOR SIGN-OFF
- **Recipient:** Ana Belova <ana.belova@provider.example> — tier `collections`
- **Invoices:** INV-2177
- **Amount:** $314.14
- **Trigger:** reply:07_reply.txt
- **Why:** Account director to call, not email. Apologise for the over-chasing and review why this balance was pursued at all.
- **Subject:** [REVIEW] Relationship at risk / threat to leave — Ardley & Sons (INV-2177)

<details><summary>Message body</summary>

    Inbound reply 07_reply.txt from tom.ashworth@ardley.com
    Classified: Relationship at risk / threat to leave [RELATIONSHIP_THREAT]
    Matched on: "take the whole account elsewhere" (explicit threat to end the relationship)
    Attribution: known ap_contact on C-05
    Outstanding referenced: $314.14

    AGENT READING
    Customer is threatening to leave over the chasing itself. Automation off. They explicitly asked not to receive another automated message, and honouring that matters more than the balance.

    ACTION REQUIRED
    Account director to call, not email. Apologise for the over-chasing and review why this balance was pursued at all.

    --- original message ---
    From: tom.ashworth@ardley.com
    Date: 2026-08-22
    Subject: RE: Invoice INV-2177 - THIRD REMINDER

    This is the fourth email I have had about an invoice for THREE HUNDRED AND
    FORTY DOLLARS. We have been a customer for nine years. If someone chases me
    about this again I will take the whole account elsewhere and you can explain
    that to your management.

    Do not reply to this with another automated message.

</details>

#### 2026-08-22 · C-07 Saltmarsh Media · `reply_review:UNCLEAR` **[J]**

- **Disposition:** HELD FOR SIGN-OFF
- **Recipient:** Ana Belova <ana.belova@provider.example> — tier `collections`
- **Invoices:** INV-2268
- **Amount:** $6,768.87
- **Trigger:** reply:18_reply.txt
- **Why:** Read the message and reply; likely just needs a phone call.
- **Subject:** [REVIEW] Cannot be classified confidently — Saltmarsh Media (INV-2268)

<details><summary>Message body</summary>

    Inbound reply 18_reply.txt from peter.lindgren@saltmarsh.com
    Classified: Cannot be classified confidently [UNCLEAR]
    Matched on: "" (no rule matched)
    Attribution: known ap_contact on C-07
    Outstanding referenced: $6,768.87

    AGENT READING
    A reply with no parseable content. Something was read and someone responded, which is worth a short pause, but guessing at intent from a single character would be inventing information. A human reads it.

    ACTION REQUIRED
    Read the message and reply; likely just needs a phone call.

    --- original message ---
    From: peter.lindgren@saltmarsh.com
    Date: 2026-08-22
    Subject: RE: Invoice INV-2268

    ?

</details>

#### 2026-08-22 · C-03 Perrin Life Sciences · `frozen` **[J]**

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2122, INV-2124
- **Amount:** $62,417.03
- **Trigger:** guardrail
- **Why:** Account frozen on 2026-08-21 by 11_reply.txt (LEGAL_REFERRAL). 2 invoice(s) would otherwise have been chased today. Nothing automated leaves this account until a person clears the flag.
- **Subject:** Suppressed — account frozen (LEGAL_REFERRAL)

#### 2026-08-23 · C-03 Perrin Life Sciences · `frozen` **[J]**

- **Disposition:** SUPPRESSED
- **Invoices:** INV-2122, INV-2124
- **Amount:** $62,417.03
- **Trigger:** guardrail
- **Why:** Account frozen on 2026-08-21 by 11_reply.txt (LEGAL_REFERRAL). 2 invoice(s) would otherwise have been chased today. Nothing automated leaves this account until a person clears the flag.
- **Subject:** Suppressed — account frozen (LEGAL_REFERRAL)

#### 2026-08-24 · C-12 Woodvale Systems · `reply_review:REMITTANCE_ADVICE` **[J]**

- **Disposition:** HELD FOR SIGN-OFF
- **Recipient:** Ana Belova <ana.belova@provider.example> — tier `collections`
- **Invoices:** INV-2430
- **Amount:** $15,018.00
- **Trigger:** reply:19_reply.txt
- **Why:** Cash application: post the advised lines and investigate any line we cannot match before the funds land.
- **Subject:** [REVIEW] Remittance advice — Woodvale Systems (INV-2430)

<details><summary>Message body</summary>

    Inbound reply 19_reply.txt from lucia.ferrari@woodvale.com
    Classified: Remittance advice [REMITTANCE_ADVICE]
    Matched on: "Remittance advice" (remittance advice)
    Attribution: known ap_contact on C-12
    Outstanding referenced: $15,018.00

    AGENT READING
    Remittance advice. INV-2430 $15,018.00 matches; INV-9999 $1,200.00 is not in our ledger. A remittance line we cannot match means cash arriving with nowhere to post it, and an invoice that stays open while the customer believes it is closed.

    ACTION REQUIRED
    Cash application: post the advised lines and investigate any line we cannot match before the funds land.

    --- original message ---
    From: lucia.ferrari@woodvale.com
    Date: 2026-08-24
    Subject: Remittance advice - INV-2430

    Remittance advice attached for payment run 24 August.

      INV-2430    15,018.00
      INV-9999      1,200.00

    Total transmitted: 16,218.00

</details>

