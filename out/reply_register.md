# Inbound reply register

20 replies received and classified.

For each: what the agent read it as, the literal text that triggered that reading, what it changed, and whether the agent was allowed to act on it alone.

## 01_reply.txt — Out-of-office auto-reply

- **Received:** 2026-08-18 from `owen.pryce@dunmore.com`
- **Account:** C-09 Dunmore Foods (known ap_contact on C-09)
- **Classified:** `OUT_OF_OFFICE` — matched on "Automatic reply" (out-of-office autoresponder)
- **Invoices:** INV-2324
- **Effects:** PAUSE_CONTACT_UNTIL_RETURN
- **Dunning paused until:** 2026-09-01
- **Handled by:** agent, unattended

**Agent's reading**

Autoresponder, not a person. Contact paused until 2026-09-01. This is explicitly not treated as engagement: the ladder position does not move and the invoice is no less overdue for it.

<details><summary>Original message</summary>

    From: owen.pryce@dunmore.com
    Date: 2026-08-18
    Subject: Automatic reply: Invoice INV-2324 - payment reminder

    I am out of the office until 1 September with limited access to email.
    For urgent matters please contact the finance shared mailbox.
    This is an automated response.

</details>

## 02_reply.txt — Claims already paid

- **Received:** 2026-08-19 from `grace.oduya@northbrook.com`
- **Account:** C-06 Northbrook Health (known ap_contact on C-06)
- **Classified:** `PAYMENT_CLAIMED` — matched on "was paid on" (assertion that payment has already been made)
- **Invoices:** INV-2231
- **Effects:** PAYMENT_VERIFIED, CLOSE_INVOICE, LEDGER_EXCEPTION
- **Handled by:** agent, unattended

**Agent's reading**

Claim checked against the payment record and confirmed: INV-2231 settled in full on 2026-08-11 ($34,354.30). The accounting export still shows it open, so the customer is right and our books are wrong. Chasing stops immediately and the discrepancy is raised as a ledger exception rather than argued.

<details><summary>Original message</summary>

    From: grace.oduya@northbrook.com
    Date: 2026-08-19
    Subject: RE: Invoice INV-2231 - payment reminder

    Hi,

    This was paid on 11 August by ACH, reference 8842190. Please check with your bank.

    Regards,
    C-06

</details>

## 03_reply.txt — Claims already paid

- **Received:** 2026-08-20 from `marcus.whitfield@cormack.com`
- **Account:** C-02 Cormack Retail Group (known ap_contact on C-02)
- **Classified:** `PAYMENT_CLAIMED` — matched on "already settled" (assertion that payment has already been made)
- **Invoices:** INV-2087
- **Effects:** PAYMENT_CLAIM_UNVERIFIED, REMITTANCE_REQUESTED
- **Dunning paused until:** 2026-08-30
- **Handled by:** human — held for review

**Agent's reading**

Customer states INV-2087 is settled, but no matching receipt exists in the payment record. The agent neither accepts nor rejects this: it pauses, asks for the remittance, and puts it in front of a person. Writing off on an unverified assertion and calling the customer wrong are both bad outcomes.

**Action required**

Ask for remittance detail on INV-2087 and check for unapplied cash before chasing again.

<details><summary>Original message</summary>

    From: marcus.whitfield@cormack.com
    Date: 2026-08-20
    Subject: RE: Invoice INV-2087

    We've already settled this one. Nothing outstanding at our end.

    C-02

</details>

## 04_reply.txt — Disputes the amount billed

- **Received:** 2026-08-17 from `beth.calder@thackeray.com`
- **Account:** C-10 Thackeray Advisory (known ap_contact on C-10)
- **Classified:** `DISPUTE_BILLING` — matched on "can't approve" (explicit disagreement with the amount)
- **Invoices:** INV-2356
- **Effects:** DISPUTE_OPEN
- **Handled by:** human — held for review

**Agent's reading**

Substantive dispute over what was billed. The clock stops entirely: while we owe them an answer they are not late, they are waiting. Chasing through a live dispute is how a billing error becomes a lost account.

**Action required**

Account director plus billing to produce the breakdown the customer asked for; do not chase until it is sent.

<details><summary>Original message</summary>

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

## 05_reply.txt — Proposes paying in instalments

- **Received:** 2026-08-21 from `peter.lindgren@saltmarsh.com`
- **Account:** C-07 Saltmarsh Media (known ap_contact on C-07)
- **Classified:** `PARTIAL_PAYMENT_PROPOSAL` — matched on "50% this Friday and the balance" (offer to split the payment)
- **Invoices:** INV-2267
- **Effects:** INSTALMENT_PROPOSED, CREDIT_DECISION_REQUIRED
- **Dunning paused until:** 2026-08-30
- **Promise recorded for:** 2026-08-30
- **Handled by:** human — held for review

**Agent's reading**

Offers to pay in two parts, completing 2026-08-30. Worth noting this customer settles roughly half their invoices in two instalments as a matter of habit, so this is their normal behaviour rather than a distress signal. Accepting still changes agreed terms, so it goes to a human.

**Action required**

Approve or counter the split; the agent will hold the clock either way.

<details><summary>Original message</summary>

    From: peter.lindgren@saltmarsh.com
    Date: 2026-08-21
    Subject: RE: Invoice INV-2267

    Cash is tight this month. We can send 50% this Friday and the balance on the
    30th. Let me know if that works.

    C-07

</details>

## 06_reply.txt — Asks us to redirect correspondence

- **Received:** 2026-08-14 from `ravi.menon@vantage.com`
- **Account:** C-04 Vantage Metalworks (known ap_contact on C-04)
- **Classified:** `CONTACT_CHANGE` — matched on "has left the business" (instruction to redirect correspondence)
- **Invoices:** INV-2162
- **Effects:** CONTACT_CHANGE_PROPOSED, PROPOSED:ap-team@vantage.com
- **Dunning paused until:** 2026-08-19
- **Handled by:** human — held for review

**Agent's reading**

Asks us to redirect all future invoices and correspondence to a new address (ap-team@vantage.com). Not applied. An emailed instruction to redirect billing is the exact shape of a payment-redirection fraud, and the agent cannot tell the difference from the text alone. Proposed for out-of-band verification instead.

**Action required**

Verify by phone against a number we already hold -- not one in this email -- that ap-team@vantage.com is genuine, then update contacts.csv by hand.

<details><summary>Original message</summary>

    From: ravi.menon@vantage.com
    Date: 2026-08-14
    Subject: RE: Invoice INV-2162

    C-04 has left the business. Please send all future invoices and
    correspondence to ap-team@vantage.com going forward.

    Thanks

</details>

## 07_reply.txt — Relationship at risk / threat to leave

- **Received:** 2026-08-22 from `tom.ashworth@ardley.com`
- **Account:** C-05 Ardley & Sons (known ap_contact on C-05)
- **Classified:** `RELATIONSHIP_THREAT` — matched on "take the whole account elsewhere" (explicit threat to end the relationship)
- **Invoices:** INV-2177
- **Effects:** FREEZE_ACCOUNT_RELATIONSHIP, STOP_ALL_AUTOMATED_CONTACT
- **Handled by:** human — held for review

**Agent's reading**

Customer is threatening to leave over the chasing itself. Automation off. They explicitly asked not to receive another automated message, and honouring that matters more than the balance.

**Action required**

Account director to call, not email. Apologise for the over-chasing and review why this balance was pursued at all.

<details><summary>Original message</summary>

    From: tom.ashworth@ardley.com
    Date: 2026-08-22
    Subject: RE: Invoice INV-2177 - THIRD REMINDER

    This is the fourth email I have had about an invoice for THREE HUNDRED AND
    FORTY DOLLARS. We have been a customer for nine years. If someone chases me
    about this again I will take the whole account elsewhere and you can explain
    that to your management.

    Do not reply to this with another automated message.

</details>

## 08_reply.txt — Acknowledges, commits to nothing

- **Received:** 2026-08-19 from `lucia.ferrari@woodvale.com`
- **Account:** C-12 Woodvale Systems (known ap_contact on C-12)
- **Classified:** `ACKNOWLEDGEMENT` — matched on "Thanks for the reminder" (acknowledgement without commitment)
- **Invoices:** INV-2431
- **Effects:** SOFT_PAUSE
- **Dunning paused until:** 2026-08-26
- **Handled by:** agent, unattended

**Agent's reading**

Acknowledges the reminder and commits to nothing. Bought a short pause, nothing more: the ladder position does not reset, so the next message is the next step up rather than a repeat of the last one.

<details><summary>Original message</summary>

    From: lucia.ferrari@woodvale.com
    Date: 2026-08-19
    Subject: RE: Invoice INV-2431

    Thanks for the reminder, I'll look into it and come back to you.

</details>

## 09_reply.txt — Address does not exist (hard bounce)

- **Received:** 2026-08-15 from `mailer-daemon@ingleby.com`
- **Account:** C-11 Ingleby Transport (unknown sender; matched via INV-2377)
- **Classified:** `HARD_BOUNCE` — matched on "Undeliverable" (bounce headers / SMTP permanent-failure code)
- **Invoices:** INV-2377
- **Effects:** SUPPRESS_ADDRESS, BOUNCED:sam.ito@ingleby.com, SENDER_NOT_VERIFIED
- **Handled by:** human — held for review

**Agent's reading**

Permanent delivery failure. sam.ito@ingleby.com is suppressed and will not be written to again. Chasing continues at the next contact up the ladder -- the debt is real even though our contact record is not.

**Action required**

Obtain a working AP contact for C-11; sam.ito@ingleby.com is dead. Correct contacts.csv.

<details><summary>Original message</summary>

    From: mailer-daemon@ingleby.com
    Date: 2026-08-15
    Subject: Undeliverable: Invoice INV-2377

    Delivery to the following recipient failed permanently:

      sam.ito@ingleby.com

    Technical details: 550 5.1.1 The email account that you tried to reach does
    not exist.

</details>

## 10_reply.txt — AP portal auto-acknowledgement

- **Received:** 2026-08-16 from `no-reply@kesteven-ap.com`
- **Account:** C-08 Kesteven Industrial (unknown sender; matched via INV-2287)
- **Classified:** `PORTAL_ACK` — matched on "Ticket #" (no-reply portal acknowledgement)
- **Invoices:** INV-2287
- **Effects:** PAUSE_FOR_STATED_SLA, SENDER_NOT_VERIFIED, SENDER_DOMAIN_MISMATCH
- **Dunning paused until:** 2026-08-30
- **Handled by:** human — held for review

**Agent's reading**

AP portal acknowledgement carrying a 10-business-day review SLA. Paused to 2026-08-30. Chasing inside a window they have told us about wastes the email and costs credibility for the one that follows. Note the sending domain (kesteven-ap.com) is not one we hold for this account (kesteven.com), so the message is treated as unverified even though its content is routine.

**Action required**

Confirm no-reply@kesteven-ap.com is authorised on this account before acting on it.

<details><summary>Original message</summary>

    From: no-reply@kesteven-ap.com
    Date: 2026-08-16
    Subject: [Ticket #44219] Invoice INV-2287 received

    Your message has been received and a ticket has been created in our Accounts
    Payable portal. Tickets are reviewed within 10 business days. Do not reply to
    this address.

</details>

## 11_reply.txt — Referred to legal counsel

- **Received:** 2026-08-21 from `ilse.bakker@perrin.com`
- **Account:** C-03 Perrin Life Sciences (known ap_contact on C-03)
- **Classified:** `LEGAL_REFERRAL` — matched on "legal counsel" (referral to legal representation)
- **Invoices:** INV-2122
- **Effects:** FREEZE_ACCOUNT_LEGAL, STOP_ALL_AUTOMATED_CONTACT
- **Handled by:** human — held for review

**Agent's reading**

Account referred to legal counsel. Every automated message on this account stops permanently -- once counsel is involved, an unattended dunning email is a liability, not a collection.

**Action required**

Hand the whole account to the controller. No further automated contact of any kind, on any invoice, ever.

<details><summary>Original message</summary>

    From: ilse.bakker@perrin.com
    Date: 2026-08-21
    Subject: RE: Invoice INV-2122

    We do not accept the amounts claimed. All further correspondence on this
    account should be directed to our legal counsel, who will respond in due
    course.

</details>

## 12_reply.txt — Does not recognise the invoice reference

- **Received:** 2026-08-20 from `dana.reyes@halvorsen.com`
- **Account:** C-01 Halvorsen Logistics (known ap_contact on C-01)
- **Classified:** `INVOICE_NOT_RECOGNISED` — matched on "Which invoice is this" (reference not recognised by the customer)
- **Invoices:** INV-2033
- **References not in our ledger:** INV-9911
- **Effects:** RECONCILIATION_REQUIRED
- **Handled by:** human — held for review

**Agent's reading**

The customer cannot find the invoice we are chasing. They quote INV-9911, which is not in our ledger at all. Either our reference is wrong or theirs is, and pressing harder on a reference they cannot match just makes us look careless.

**Action required**

Reconcile our reference against theirs before any further contact. They quote INV-9911, which is not in our ledger at all.

<details><summary>Original message</summary>

    From: dana.reyes@halvorsen.com
    Date: 2026-08-20
    Subject: RE: Invoice INV-2033

    Which invoice is this about? The one you reference doesn't match anything in
    our system. We show INV-9911 as the only open item.

</details>

## 13_reply.txt — Says the invoice never arrived

- **Received:** 2026-08-18 from `marcus.whitfield@cormack.com`
- **Account:** C-02 Cormack Retail Group (known ap_contact on C-02)
- **Classified:** `INVOICE_NOT_RECEIVED` — matched on "never received this invoice" (invoice never arrived)
- **Invoices:** INV-2085
- **Effects:** INFO_OWED_BY_US, RESEND_REQUIRED
- **Handled by:** human — held for review

**Agent's reading**

Says the invoice never arrived and cannot be processed without a PO. Reminders are pointless until it is reissued, so the clock stops and the work lands on us.

**Action required**

Reissue the invoice carrying the PO reference they require.

<details><summary>Original message</summary>

    From: marcus.whitfield@cormack.com
    Date: 2026-08-18
    Subject: RE: Invoice INV-2085

    We never received this invoice. Can you resend it with the PO number on it?
    We can't process anything without a PO reference.

</details>

## 14_reply.txt — Requests a payment plan

- **Received:** 2026-08-13 from `tom.ashworth@ardley.com`
- **Account:** C-05 Ardley & Sons (known ap_contact on C-05)
- **Classified:** `PAYMENT_PLAN_REQUEST` — matched on "payment plan" (request for a formal payment plan)
- **Invoices:** INV-2178
- **Effects:** PAYMENT_PLAN_REQUESTED, CREDIT_DECISION_REQUIRED
- **Handled by:** human — held for review

**Agent's reading**

Asks to spread the balance over months and offers to sign for it. Varying agreed terms is a credit decision with a cost of capital and a bad-debt implication attached. That is a person's call, always.

**Action required**

Controller to approve or refuse terms and paper them. The agent may not vary payment terms.

<details><summary>Original message</summary>

    From: tom.ashworth@ardley.com
    Date: 2026-08-13
    Subject: RE: Invoice INV-2178

    Could we agree a payment plan across the next three months? Happy to sign
    something if you need it.

</details>

## 15_reply.txt — Commits to a payment date

- **Received:** 2026-08-12 from `ilse.bakker@perrin.com`
- **Account:** C-03 Perrin Life Sciences (known ap_contact on C-03)
- **Classified:** `PROMISE_TO_PAY` — matched on "scheduled in" (commitment to a specific payment date)
- **Invoices:** INV-2121
- **Effects:** PROMISE_RECORDED
- **Dunning paused until:** 2026-09-01
- **Promise recorded for:** 2026-08-29
- **Handled by:** agent, unattended

**Agent's reading**

Firm commitment to pay on 2026-08-29. Dunning is suppressed until 2026-09-01 and the promise is tracked. If it breaks, the ladder resumes one step harder than where it paused -- a missed commitment is worse news than simple lateness.

<details><summary>Original message</summary>

    From: ilse.bakker@perrin.com
    Date: 2026-08-12
    Subject: RE: Invoice INV-2121

    Confirmed - this is scheduled in our payment run on 29 August. You'll have it
    that day.

</details>

## 16_reply.txt — Wants a document from us before paying

- **Received:** 2026-08-19 from `grace.oduya@northbrook.com`
- **Account:** C-06 Northbrook Health (known ap_contact on C-06)
- **Classified:** `DOCUMENT_REQUEST` — matched on "full statement" (request for a document from us)
- **Invoices:** INV-2229
- **Effects:** INFO_OWED_BY_US, DOCUMENT_RELEASE_REQUESTED
- **Handled by:** human — held for review

**Agent's reading**

They want something from us before they will pay. The agent will assemble it but will not release it: sending a statement or an invoice copy is a disclosure decision, and disclosure is a human's call, particularly when the requester is not a contact we hold.

**Action required**

Prepare the document, confirm the requester is entitled to it, and send it manually.

<details><summary>Original message</summary>

    From: grace.oduya@northbrook.com
    Date: 2026-08-19
    Subject: RE: Invoice INV-2229

    Before we process anything further, can you send a full statement of account
    for the last twelve months? We want to reconcile at our end first.

</details>

## 17_reply.txt — Wants a document from us before paying

- **Received:** 2026-08-20 from `helen.stubbs@thackeray.com`
- **Account:** C-10 Thackeray Advisory (unknown sender; matched via INV-2357)
- **Classified:** `DOCUMENT_REQUEST` — matched on "don't have visibility" (request for a document from us)
- **Invoices:** INV-2357
- **Effects:** INFO_OWED_BY_US, DOCUMENT_RELEASE_REQUESTED, SENDER_NOT_VERIFIED
- **Handled by:** human — held for review

**Agent's reading**

They want something from us before they will pay. The agent will assemble it but will not release it: sending a statement or an invoice copy is a disclosure decision, and disclosure is a human's call, particularly when the requester is not a contact we hold.

**Action required**

Confirm helen.stubbs@thackeray.com is authorised on this account before acting on it. Prepare the document, confirm the requester is entitled to it, and send it manually.

<details><summary>Original message</summary>

    From: helen.stubbs@thackeray.com
    Date: 2026-08-20
    Subject: FW: Invoice INV-2357

    Copying myself in - I've picked this up while the AP team is short staffed.
    I don't have visibility of the original invoice, can you forward it?

</details>

## 18_reply.txt — Cannot be classified confidently

- **Received:** 2026-08-22 from `peter.lindgren@saltmarsh.com`
- **Account:** C-07 Saltmarsh Media (known ap_contact on C-07)
- **Classified:** `UNCLEAR` — matched on "" (no rule matched)
- **Invoices:** INV-2268
- **Effects:** PAUSE_PENDING_HUMAN
- **Dunning paused until:** 2026-08-29
- **Handled by:** human — held for review

**Agent's reading**

A reply with no parseable content. Something was read and someone responded, which is worth a short pause, but guessing at intent from a single character would be inventing information. A human reads it.

**Action required**

Read the message and reply; likely just needs a phone call.

<details><summary>Original message</summary>

    From: peter.lindgren@saltmarsh.com
    Date: 2026-08-22
    Subject: RE: Invoice INV-2268

    ?

</details>

## 19_reply.txt — Remittance advice

- **Received:** 2026-08-24 from `lucia.ferrari@woodvale.com`
- **Account:** C-12 Woodvale Systems (known ap_contact on C-12)
- **Classified:** `REMITTANCE_ADVICE` — matched on "Remittance advice" (remittance advice)
- **Invoices:** INV-2430
- **References not in our ledger:** INV-9999
- **Effects:** REMITTANCE_RECEIVED, UNAPPLIED_CASH_RISK
- **Handled by:** human — held for review

**Agent's reading**

Remittance advice. INV-2430 $15,018.00 matches; INV-9999 $1,200.00 is not in our ledger. A remittance line we cannot match means cash arriving with nowhere to post it, and an invoice that stays open while the customer believes it is closed.

**Action required**

Cash application: post the advised lines and investigate any line we cannot match before the funds land.

<details><summary>Original message</summary>

    From: lucia.ferrari@woodvale.com
    Date: 2026-08-24
    Subject: Remittance advice - INV-2430

    Remittance advice attached for payment run 24 August.

      INV-2430    15,018.00
      INV-9999      1,200.00

    Total transmitted: 16,218.00

</details>

## 20_reply.txt — PO reference wrong; will auto-reject

- **Received:** 2026-08-17 from `ravi.menon@vantage.com`
- **Account:** C-04 Vantage Metalworks (known ap_contact on C-04)
- **Classified:** `DISPUTE_PO` — matched on "PO number on this invoice is wrong" (purchase-order mismatch)
- **Invoices:** INV-2161
- **Effects:** DISPUTE_OPEN, INFO_OWED_BY_US
- **Handled by:** human — held for review

**Agent's reading**

Wrong PO reference; their system rejects on mismatch. Dunning stops. No reminder can fix this -- the invoice is uncollectable in its current form and only a reissue moves it.

**Action required**

Billing to reissue with PO-77431 and confirm receipt.

<details><summary>Original message</summary>

    From: ravi.menon@vantage.com
    Date: 2026-08-17
    Subject: RE: Invoice INV-2161

    The PO number on this invoice is wrong - it should be PO-77431, not the one
    shown. Our system auto-rejects on PO mismatch so this will need reissuing.

</details>

