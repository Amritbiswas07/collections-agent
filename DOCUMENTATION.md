# Technical documentation

Collections agent v1.0 — autonomous accounts-receivable chasing with a human in the loop.

- [1. Overview](#1-overview)
- [2. Architecture](#2-architecture)
- [3. The daily decision loop](#3-the-daily-decision-loop)
- [4. Point-in-time correctness](#4-point-in-time-correctness)
- [5. The behaviour model](#5-the-behaviour-model)
- [6. The escalation ladder](#6-the-escalation-ladder)
- [7. Reply handling](#7-reply-handling)
- [8. Risk scoring](#8-risk-scoring)
- [9. Policy reference](#9-policy-reference)
- [10. Module reference](#10-module-reference)
- [11. Outputs](#11-outputs)
- [12. Testing](#12-testing)
- [13. Extending it](#13-extending-it)
- [14. Known limits](#14-known-limits)

---

## 1. Overview

The agent replays 18 months of invoice and payment history one day at a time. On each
simulated date it sees only what was known that morning, decides what it would send,
and writes the decision to a file. It never sends anything: there is no SMTP client in
the repository and no outbound network call anywhere in it.

**Runtime:** Python 3.11+ (for `tomllib`). Zero third-party dependencies.
**Entry point:** `python3 run.py`
**Scale:** 432 invoices, 12 customers, 20 inbound replies, 544 simulated days,
~3 seconds end to end.

### Three principles

1. **`payments.csv` is the truth; `invoices.csv:status` is a claim.** The supplied pack
   contains one invoice marked `open` that was settled in full two weeks earlier.
   Chasing money that has already arrived is the most expensive mistake available.
2. **Nothing looks forward.** Every accessor takes an `as_of` date and filters to it.
   The agent's opinion of a customer in March 2025 is formed without any knowledge of
   what they did in 2026.
3. **Restraint is a feature.** The suppressed and held decisions are logged as
   first-class output, because an AR agent is judged as much on what it declines to
   send as on what it sends.

---

## 2. Architecture

```
                        ┌──────────────┐
                        │ policy.toml  │  all thresholds, timings, guardrails
                        └──────┬───────┘
                               │ validated at startup (config.py)
                               ▼
  data/                 ┌──────────────┐
  ├─ customers.csv ────►│              │
  ├─ contacts.csv  ────►│   Ledger     │  point-in-time reconstruction
  ├─ invoices.csv  ────►│  ledger.py   │  ─ state(invoice, as_of)
  ├─ payments.csv  ────►│              │  ─ profile(customer, as_of)
  └─ inbound_replies/──►│              │  ─ ledger_exceptions()
                        └──────┬───────┘
                               │
                    ┌──────────┴──────────┐
                    ▼                     ▼
          ┌──────────────────┐   ┌──────────────────┐
          │ ReplyClassifier  │   │ CollectionsAgent │
          │   replies.py     │──►│    engine.py     │◄── templates.py
          │                  │   │                  │    (message bodies)
          │ 18 intents       │   │  for each day:   │
          │ ordered rules    │   │   1 ingest       │
          │ cites the phrase │   │   2 age promises │
          │ that matched     │   │   3 chase        │
          └──────────────────┘   └────────┬─────────┘
                                          │
                                    list[Action]
                          (+ trackers, account state)
                                          │
                        ┌─────────────────┼─────────────────┐
                        ▼                 ▼                 ▼
                 ┌───────────┐    ┌─────────────┐   ┌──────────────┐
                 │  risk.py  │    │ reporting.py│   │ dashboard.py │
                 │  scoring  │    │  markdown   │   │  single-file │
                 └─────┬─────┘    │  + jsonl    │   │  HTML        │
                       └──────────┴──────┬──────┴───┴──────┬───────┘
                                         ▼                 ▼
                                       out/*.md      out/dashboard.html
```

### Layering

| Layer | Modules | Knows about |
|---|---|---|
| Configuration | `config.py` | TOML only |
| Records | `model.py` | nothing (plain dataclasses) |
| Data | `ledger.py` | `model`, config values |
| Interpretation | `replies.py` | `ledger`, `model` |
| Decision | `engine.py` | `ledger`, `replies`, `templates`, `config` |
| Analysis | `risk.py` | `ledger`, `engine` state |
| Presentation | `reporting.py`, `dashboard.py` | everything above, read-only |

Dependencies point one way. `ledger.py` never imports `engine.py`; presentation never
mutates state.

---

## 3. The daily decision loop

`CollectionsAgent.run()` walks from `replay_start` to `as_of`, one day at a time. The
order within a day is deliberate:

```python
while day <= as_of:
    self._ingest_replies(day)   # 1
    self._age_promises(day)     # 2
    self._chase(day)            # 3
    day += timedelta(days=1)
```

**1 — Ingest replies.** A customer who wrote to us this morning must not be chased this
afternoon by a step queued yesterday. Each reply is classified, its effects applied to
account and invoice state, and an action emitted (an auto-acknowledgement, a review
task, or a logged no-send).

**2 — Age promises.** A commitment past its date plus grace becomes a *broken promise*
before the ladder is consulted, so the ladder resumes one step harder than where it
paused. A missed commitment is a worse signal than simple lateness — they engaged, gave
a date, and did not keep it.

**3 — Chase.** For each customer, in order:

```
account frozen?          → log a suppression, skip the account entirely
not a send day?          → skip (weekend / year-end blackout)
for each open invoice:
    dunning stopped?     → skip (dispute, legal, info owed)
    paused?              → skip (promise, OOO, portal SLA)
    awaiting sign-off?   → skip (ladder blocked until a human acts)
    contact ceiling hit? → skip, log once
    below de-minimis?    → skip (never chased on its own)
    → compute the highest ladder step whose trigger date has passed
cadence gap not met?     → defer, log once per streak
30-day volume cap hit?   → suppress, log once per streak
→ consolidate into ONE message at the highest tier triggered
→ resolve recipient (climbing past bounced addresses)
→ apply guardrails → AUTO_SEND or HELD_FOR_SIGNOFF
```

### Why the *highest* due step, not the next one

After a 30-day dispute pause an invoice should resume at the step its age deserves, not
replay a friendly reminder it has outgrown. `_due_step()` returns the highest-indexed
step whose trigger date has passed and which has not already been sent.

### Consolidation

Cormack has six open invoices. Without consolidation the agent sends six emails in one
morning and reads as a malfunctioning robot. Everything due for contact on a given day
goes out as a single message, addressed at the highest tier triggered, with
sub-threshold balances swept in as riders rather than generating their own chase later.

This also solves a subtler problem: **CEO and owner are the same person for 8 of the 12
customers.** Consolidation picks the maximum step, so the agent never sends a CEO email
and an owner email to the same address on the same day.

### Held messages block the ladder

A `HELD_FOR_SIGNOFF` action sets `tracker.awaiting_signoff` and stops that invoice's
ladder. It does not keep escalating behind a message that was never actually sent, and
it does not re-propose itself. (An earlier build paused for 3 days instead, which
re-queued the same step forever — 71 identical holds on 18 invoices.)

---

## 4. Point-in-time correctness

This is the property that makes the replay meaningful, and it is enforced structurally
rather than by discipline.

```python
def state(self, invoice_id, as_of) -> InvoiceState:
    paid, settled_on = 0.0, None
    for p in self.payments.get(invoice_id, ()):
        if p.paid_on > as_of:
            break                       # payments are sorted; stop at the horizon
        paid += p.amount
        if settled_on is None and paid >= inv.amount - CENT:
            settled_on = p.paid_on
```

- `visible_invoices(as_of)` filters on `issue_date <= as_of`
- `state(id, as_of)` filters on `payment_date <= as_of`
- `replies_on(day)` returns only replies delivered that day
- `profile(cid, as_of)` uses only invoices **settled strictly before** `as_of`

Two tests assert this directly: no proposed message may reference an unissued invoice,
and none may chase an invoice already settled at that date.

---

## 5. The behaviour model

`Ledger.profile(customer_id, as_of, policy)` produces a `BehaviourProfile` describing
how a customer actually pays, recomputed daily and cached per `(customer, date)`.

| Field | Meaning |
|---|---|
| `raw_median_days` | median lateness over the trailing window — **observed behaviour** |
| `baseline_days` | latitude granted by policy, clamped, possibly revoked — **policy decision** |
| `lifetime_median_days` | median over all settled history (reported, not used for timing) |
| `trend_days` | recent window median minus prior window median |
| `deteriorating` / `improving` | trend beyond `deterioration_threshold_days` |
| `splits_payments` | habitually settles in instalments |
| `median_amount` | median settled invoice size |

### Why a trailing window, not lifetime

| Customer | Lifetime median | Recent median | Trend |
|---|---:|---:|---|
| C-03 Perrin | +1d | **+46d** | broke in Feb 2026: `+2, −3, +33, +37, +51, +40, +41, +49, +44, +51` |
| C-12 Woodvale | +5d | **−2d** | recovered in Mar 2026: `+36 … → −3 to +5` |

A lifetime average is wrong for both, in opposite directions. Six invoices is enough to
detect a step change within roughly two months of it happening.

### `raw_median` vs `baseline` are different quantities

Conflating them was a real bug. `raw_median_days` is *how late they actually run* —
the right predicate for "does this customer need an early nudge". `baseline_days` is
*how much slack we choose to extend* — revoked to zero when the customer is
deteriorating. Gating the pre-due courtesy on `baseline` meant a deteriorating customer
stopped receiving the early nudge precisely when they most needed it.

---

## 6. The escalation ladder

Nine steps, defined entirely in `policy.toml` as `[[ladder]]` entries.

| # | Step | Offset | Recipient | Behavioural | Unattended | Min amount | Gate |
|---|---|---:|---|---|---|---:|---|
| 1 | `pre_due_courtesy` | −7d | ap_contact | no | yes | $750 | only if normally ≥10d late |
| 2 | `due_reminder` | +1d | ap_contact | **yes** | yes | $750 | — |
| 3 | `first_chase` | +8d | ap_contact | yes | yes | $750 | — |
| 4 | `second_chase` | +18d | ap_contact | yes | yes | $750 | — |
| 5 | `controller` | +30d | controller | yes | yes | $2,500 | — |
| 6 | `internal_sales_alert` | +40d | **sales_owner** (internal) | yes | yes | $2,500 | — |
| 7 | `ceo` | +55d | ceo | yes | **never** | $5,000 | — |
| 8 | `owner` | +75d | owner | yes | **never** | $5,000 | — |
| 9 | `final_notice` | +95d | owner | yes | **never** | $5,000 | — |

### Trigger date

```
trigger = due_date
        + offset_days
        + (baseline_days   if step.behavioural)
        − (high_value_acceleration_days  if amount >= high_value_amount)
```

### Notable design points

**Step 1 is gated on lateness, not on everything.** Halvorsen, Northbrook and Dunmore
pay on or before the due date every time; a "due next week" email to them is noise that
trains them to ignore us. This gate is the single largest volume saving in the policy.

**Step 2 is behavioural.** For Cormack, whose baseline is 22 days, a reminder on day one
is exactly the noise the behavioural shift exists to remove. Shifted, it lands as a
nudge just before their payment run.

**Step 6 is internal.** Before escalating to a customer's CEO the agent asks our own
account director to work the relationship first. It is our own inbox, so it sends
unattended.

---

## 7. Reply handling

`ReplyClassifier.classify()` runs an ordered list of rules; first match wins. Hard stops
sit above everything, so a legal referral buried in a message that also mentions a
dispute is read as a legal referral.

Every classification records the **literal phrase** that fired it, so a reviewer can
overrule it in seconds.

### Why rules and not a model call

- The same message must always produce the same decision, and that decision must be
  auditable a year later when someone asks why the CEO got an email.
- It runs offline on the reviewer's machine with no key and no network.
- An LLM belongs in drafting prose *after* a human has approved the action, and in
  triaging the residual `UNCLEAR` bucket — not in the path that decides who gets
  escalated to.

### Intents

| Intent | Reply | Effect on the clock | Who acts |
|---|---|---|---|
| `LEGAL_REFERRAL` | 11 | **freezes the whole account, permanently** | human |
| `RELATIONSHIP_THREAT` | 07 | **freezes the whole account** | human |
| `HARD_BOUNCE` | 09 | suppresses the address; climbs to next contact | human |
| `OUT_OF_OFFICE` | 01 | pause until stated return date | agent |
| `PORTAL_ACK` | 10 | pause for their stated SLA (10 business days) | human |
| `CONTACT_CHANGE` | 06 | **proposed only, never applied** | human |
| `DISPUTE_BILLING` | 04 | stops the clock entirely | human |
| `DISPUTE_PO` | 20 | stops the clock; needs reissue | human |
| `INVOICE_NOT_RECEIVED` | 13 | stops the clock; we owe them | human |
| `INVOICE_NOT_RECOGNISED` | 12 | stops the clock; reconcile references | human |
| `DOCUMENT_REQUEST` | 16, 17 | stops the clock; **document never auto-released** | human |
| `REMITTANCE_ADVICE` | 19 | stops the clock; flags unmatched lines | human |
| `PAYMENT_CLAIMED` → verified | 02 | **closes the invoice**, raises ledger exception | agent |
| `PAYMENT_CLAIMED` → unverified | 03 | pause, request remittance | human |
| `PAYMENT_PLAN_REQUEST` | 14 | stops the clock; credit decision | human |
| `PARTIAL_PAYMENT_PROPOSAL` | 05 | records the date; still a terms change | human |
| `PROMISE_TO_PAY` | 15 | suppress until date + grace | agent |
| `ACKNOWLEDGEMENT` | 08 | short pause; **does not reset the ladder** | agent |
| `UNCLEAR` | 18 | short pause | human |

### Attribution

Which account a reply belongs to, in order:

1. sender is a known contact → that customer, sender **verified**
2. an invoice ID in the message → that invoice's customer, sender **unverified**
3. sender domain matches a known contact domain → that customer, sender **unverified**
4. otherwise unattributable

An unverified sender forces a human hold whatever the intent. Reply 10 arrives from
`no-reply@kesteven-ap.com` while every contact we hold for that account is on
`kesteven.com` — the mismatch is detected and named in the log.

### Inbound email is untrusted input

Two replies are treated as security questions rather than collections questions:

- **Reply 06** asks us to redirect all future invoices to a new address. That is also
  the exact shape of payment-redirection fraud, and nothing in the text distinguishes
  the two. `auto_apply_contact_change = false`; the change is proposed for phone
  verification against a number we already hold — explicitly not one in the email.
- **Reply 17** is from a sender not in `contacts.csv`, surname matching the controller,
  asking us to forward an invoice. Documents are never released automatically.

### Whitespace normalisation

Mail clients hard-wrap at ~78 characters, which lands newlines mid-phrase. Reply 05
wraps as `"the balance on the\n30th"`, which silently defeated the date parser. All
matching runs on `flatten(text)`; the original is kept for display.

---

## 8. Risk scoring

`risk.assess()` scores every currently-open invoice 0–100. Additive and explainable —
every point traces to a sentence a controller can argue with, and every weight lives in
`policy.toml`.

| Signal | Weight | Fires when |
|---|---:|---|
| Expected lateness | 30 | their recent median is positive (scaled to 30d) |
| Already overdue | 25 | past due now (scaled to 45d) |
| Beyond their own norm | 20 | overdue by more than their habit + 5d |
| Deteriorating trend | 20 | recent window worse than prior |
| Active dispute | 35 | dispute flag on the invoice |
| Legal / frozen | 40 | account frozen |
| Unreachable | 25 | bounced address (half if an escalation contact remains) |
| Info owed by us | 15 | they cannot pay until we act |
| Oversized invoice | 10 | >1.75× their median |
| Promise in hand | **−20** | dated commitment, non-hostile account |

Bands: HIGH ≥60, MEDIUM ≥30, LOW below.

### Two axes, not one

`score` answers *will this be late*. `at_risk = outstanding × score/100` answers *should
you care*, and is what the report is ordered by.

On this ledger the two diverge sharply. Ranking on score alone put four Ardley invoices
totalling $1,158 at the top of the book — the most certain to be late and among the
least worth anyone's morning. Expected dollars keeps both facts visible.

### Why no learned model

Twelve customers and 432 invoices is not a dataset you can fit. A model here would be
noise wearing a lab coat, and worse, a controller could not argue with it. The forecast
is deliberately simple — the customer's own recent median applied to the due date —
because on this data lateness is a property of the customer's payment process, not of
the invoice.

---

## 9. Policy reference

All of `policy.toml`. Change any value and re-run; no code is touched.

### `[meta]`
| Key | Default | Effect |
|---|---|---|
| `as_of_date` | 2026-08-26 | ledger date; replay end; risk calculated here |
| `replay_start` | 2025-03-01 | first simulated day |

### `[economics]`
| Key | Default | Effect |
|---|---:|---|
| `de_minimis_amount` | 750 | below this, never chased alone; rides along on other emails |
| `de_minimis_internal_review_days` | 90 | how often a wholly-trivial balance is raised internally |
| `high_value_amount` | 50,000 | above this, every ladder step pulls earlier |
| `high_value_acceleration_days` | 7 | by how much |
| `signoff_required_above_amount` | 40,000 | secondary sign-off threshold |

### `[behaviour]`
| Key | Default | Effect |
|---|---:|---|
| `baseline_window` | 6 | invoices in the trailing window |
| `baseline_min_days` / `baseline_max_days` | 0 / 30 | clamp on granted latitude |
| `min_history_for_baseline` | 3 | below this, treated as an on-time payer |
| `deterioration_threshold_days` | 10 | trend beyond this = deteriorating |
| `deteriorating_baseline_multiplier` | 0.0 | fraction of latitude kept when deteriorating |

### `[[ladder]]`
Per step: `name`, `offset_days`, `recipient`, `behavioural`, `auto_send`, `min_amount`,
`requires_baseline_over`, `tone`. Validated at startup: names unique, roles real,
offsets strictly increasing.

### `[cadence]`
| Key | Default | Effect |
|---|---:|---|
| `min_days_between_contacts` | 10 | minimum gap between chases to one customer |
| `consolidate_per_customer` | true | one email per customer per day |
| `max_contacts_per_invoice` | 6 | hard ceiling, ever |
| `max_contacts_per_customer_per_30d` | 4 | rolling volume cap |
| `send_on_weekends` | false | weekend sends shift forward |
| `blackout_ranges` | Dec 24 – Jan 1 | no sends at all |

### `[guardrails]`
| Key | Default | Effect |
|---|---|---|
| `hold_when_tier_is` | ceo, owner | those tiers always need sign-off |
| `hold_when_amount_above` | 40,000 | amount threshold for a hold |
| `amount_hold_applies_from_tone` | firm, internal, serious, final | **the threshold gates pressure, not politeness** |
| `hold_on_active_dispute` | true | |
| `hold_on_unverified_payment_claim` | true | |
| `hold_on_document_request` | true | release is a disclosure decision |
| `hold_on_unknown_sender` | true | |
| `freeze_on_legal_referral` | true | stops all automated contact |
| `freeze_on_relationship_threat` | true | stops all automated contact |
| `auto_apply_contact_change` | **false** | emailed redirects are never applied |
| `suppress_bounced_addresses` | true | |

### `[replies]`
| Key | Default | Effect |
|---|---:|---|
| `promise_grace_days` | 3 | grace after a committed date |
| `broken_promise_escalation_steps` | 1 | how much harder the ladder resumes |
| `acknowledgement_pause_days` | 7 | pause bought by a vague reply |
| `ooo_default_pause_days` | 5 | when no return date is stated |
| `portal_sla_business_days` | 10 | fallback when the portal states none |
| `portal_sla_grace_days` | 2 | |
| `unverified_claim_pause_days` | 10 | |

### `[risk]`
Band cutoffs, the ten weights in §8, and `oversized_multiple`.

---

## 10. Module reference

| Module | Lines | Responsibility |
|---|---:|---|
| `run.py` | 175 | CLI, orchestration, local dashboard server |
| `agent/config.py` | 112 | load and validate `policy.toml`; fail loudly at startup |
| `agent/model.py` | 150 | `Customer`, `Contact`, `Invoice`, `Payment`, `InvoiceState`, `Reply`, `BehaviourProfile`, `Action` |
| `agent/ledger.py` | 284 | CSV loading, point-in-time state, behaviour profiles, ledger exceptions |
| `agent/replies.py` | 637 | 18 intents, ordered rules, attribution, date parsing, per-intent effects |
| `agent/templates.py` | 266 | six escalating tones + two reply acknowledgements |
| `agent/engine.py` | 633 | trackers, account state, the daily loop, consolidation, guardrails |
| `agent/risk.py` | 247 | scoring, banding, expected-at-risk |
| `agent/reporting.py` | 382 | markdown + JSONL writers |
| `agent/dashboard.py` | 552 | single-file HTML (payload builder + template) |
| `tests.py` | 221 | 29 invariant checks |

### Key types

```python
InvoiceState    # an invoice as it stood on one specific day
  .paid .outstanding .settled_on .days_late .is_overdue .is_part_paid

InvoiceTracker  # per-invoice dunning state, carried forward through the replay
  .step_index .contacts_sent .paused_until .stopped_reason
  .promise_date .promise_broken .escalation_bump .awaiting_signoff

AccountState    # per-customer state
  .frozen_reason .last_contact_on .contact_dates .suppressed_emails
  .contact_paused .pending_contact_change

Action          # one decision on one day — the unit of the replay log
  .on .kind .customer_id .invoice_ids .step .tier
  .recipient_name .recipient_email .subject .body
  .disposition .reason .amount .triggered_by .tags
```

`disposition` is one of `AUTO_SEND`, `HELD_FOR_SIGNOFF`, `SUPPRESSED`, `NO_SEND`.

---

## 11. Outputs

| File | Contents |
|---|---|
| `replay_log.md` | ~8,500 lines. Every decision, grouped by month, with full message bodies in collapsible blocks. Judgement calls flagged `[J]`. |
| `replay_log.jsonl` | One JSON object per decision, for grepping and diffing across policy changes. |
| `review_queue.md` | Held items only, ordered by money at stake. |
| `risk_report.md` | Summary, per-account table, then invoice by invoice with reasons and counter-signals. |
| `reply_register.md` | All 20 replies: classification, matched phrase, effects, action required, original message. |
| `ledger_exceptions.md` | Where the export disagrees with the payment record. |
| `dashboard.html` | Seven tabs; self-contained; no build step; works offline. |

### Comparing policy changes

```bash
python3 run.py --out out_a --quiet
# edit policy.toml
python3 run.py --out out_b --quiet
diff <(jq -r '[.date,.step,.disposition]|@tsv' out_a/replay_log.jsonl) \
     <(jq -r '[.date,.step,.disposition]|@tsv' out_b/replay_log.jsonl)
```

---

## 12. Testing

```bash
python3 tests.py     # 29 checks, no framework, no dependency
```

Grouped by what they prevent:

- **Correctness** — never chases a settled or unissued invoice; stops on INV-2231 once
  the payment lands
- **Holds** — legal freeze silences C-03; disputes stop the clock on INV-2356, INV-2161,
  INV-2122
- **Economics** — Ardley never emailed; escalated internally instead
- **Deliverability** — never writes to a bounced address; every message has a resolved
  recipient and a complete body
- **Cadence** — 10-day gap, 4-per-30-days, 6-per-invoice, no weekends, no year-end
  blackout — and still replies to inbound mail inside the window
- **Authority** — never mails a CEO or owner unattended; never releases a document;
  never applies an emailed contact change; never mails the address that email supplied
- **Interpretation** — all 20 replies classify correctly; verified claims accepted,
  unverified ones held
- **Point-in-time** — C-03 looks healthy in Jan 2026 and deteriorating by Aug 2026 from
  the same code path

---

## 13. Extending it

**Change escalation timing** — edit `offset_days` in `policy.toml`. Steps must stay in
increasing order; startup validation enforces it.

**Add a ladder step** — append a `[[ladder]]` block. The recipient must be a role in
`contacts.csv`. No code change.

**Add a reply intent**
1. Add a constant and a label in `replies.py`
2. Add a `(INTENT, pattern, description)` tuple to `RULES` — order matters, hard stops
   go near the top
3. Add `_on_<intent_lowercase>(self, c)` setting `stop_invoice_dunning`, `pause_until`,
   `requires_human`, `human_task`, `agent_summary`
4. Add a case to `tests.py`

**Wire up real sending** — the boundary is `Action.disposition`. A sender consumes
`replay_log.jsonl`, acts only on `AUTO_SEND`, and pushes `HELD_FOR_SIGNOFF` into a
review UI. Enforce the cadence caps again at that layer: policy is a statement of
intent, transport is where it must be true.

**Swap the data source** — `Ledger._rows()` is the only place that touches CSV. Point it
at a database and everything above is unchanged.

---

## 14. Known limits

- **Business days ignore public holidays.** No calendar was supplied. A real deployment
  needs one per customer jurisdiction.
- **Amounts are floats**, compared with a half-cent tolerance (`CENT`). Correct for this
  data; a production ledger should use `Decimal`.
- **One currency.** No FX, no multi-entity.
- **Promise dates are resolved forward** from the received date, since replies never
  state a year. A promise for a date in the past is read as next year's.
- **The 20 replies are responses to reminders with no log.** The README states reminders
  went out manually and inconsistently, so the replay treats each reply as arriving on
  its stated date against whatever history the agent itself had built.
- **No partial-payment allocation logic.** A payment is applied to the invoice it names.
  Reply 19's unmatched remittance line is surfaced as unapplied-cash risk rather than
  guessed at.
- **Tone is fixed per ladder step.** No per-customer tone or language selection.
