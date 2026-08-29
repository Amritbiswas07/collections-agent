# Collections agent

An autonomous accounts-receivable chaser with a human in the loop. It replays 18
months of invoice and payment history one day at a time, decides what it would have
sent on each date, and writes every decision to a file instead of to a mail server.

**Nothing is sent.** There is no SMTP client in this repository and no network call
anywhere in it.

This repository holds both halves of the exercise. Part 1 is the agent, below.
Part 2 — the concrete-defects thought exercise — is [`docs/PART2.md`](docs/PART2.md).

## Running it

Requires **Python 3.11 or newer** (for `tomllib`). There are no third-party
dependencies — nothing to install.

```bash
python3 run.py
```

To open the local dashboard as well:

```bash
python3 run.py --serve
```

To run the invariant checks:

```bash
python3 tests.py
```

Other flags: `--data DIR`, `--policy FILE`, `--out DIR`, `--as-of YYYY-MM-DD`,
`--no-dashboard`, `--quiet`. Run `python3 run.py --help` for details.

`./demo.sh` runs short, focused demonstrations of specific behaviour — the account the
agent refuses to email, the ledger discrepancy, verifiable vs unverifiable payment
claims, a full escalation, and the per-customer profiles. Run it with no argument to
list them.

## What it writes to `out/`

| File | What it is |
|---|---|
| `replay_log.md` | **The main artefact.** Every decision across 544 days: date, invoice, recipient tier, the full message body, and whether it is auto-send or held for sign-off — including the messages deliberately *not* sent. |
| `replay_log.jsonl` | The same log, one JSON object per decision. |
| `review_queue.md` | Only the items the agent refused to send alone, ordered by money at stake. |
| `risk_report.md` | The currently-open invoices: which will go late, why, and how much is expected to land late. |
| `reply_register.md` | All 20 inbound replies: what each was read as, on what words, what it changed, and who had to act. |
| `ledger_exceptions.md` | Where the accounting export disagrees with the payment record. |
| `dashboard.html` | Self-contained local dashboard. No build step, no CDN, works offline. |

## Regenerating the docs

The PDF and the architecture diagram are committed, so nothing needs to be built to
read them. To rebuild after editing:

```bash
python3 tools/build_pdf.py docs/DOCUMENTATION.md
```

The diagram is `tools/architecture.html`, captured with headless Chrome:

```bash
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless \
  --force-device-scale-factor=2 --window-size=1640,805 --hide-scrollbars \
  --screenshot=docs/architecture.png tools/architecture.html
```

Both use Chrome because this machine has no pandoc, no LibreOffice, and an
externally-managed Python that blocks `pip install`. `build_pdf.py` therefore carries a
small Markdown converter rather than depending on one, plus a paginator: Chrome cannot
draw running heads or page numbers from CSS, so the script lays the flow out into fixed
A4 pages itself and prints them at zero page margin. Long tables split across pages with
their header repeated, rather than jumping whole and leaving a page half empty.

## The policy

Every threshold and timing lives in [`policy.toml`](policy.toml) — the escalation
ladder, contact cadence, de-minimis floor, guardrails, reply handling and risk
weights, each with a comment explaining why it is set where it is. Change a number
and the whole 18-month replay changes with it; no code is touched.

## Layout

```
run.py              single entry point
policy.toml         escalation policy — all thresholds and timings
tests.py            29 invariant checks, no test framework needed
demo.sh             short focused demos of specific behaviour
agent/              source
  config.py         policy loading and validation
  model.py          core records
  ledger.py         data loading; point-in-time reconstruction
  replies.py        inbound reply classification and effects
  templates.py      message bodies
  engine.py         the agent: the day-by-day decision loop
  risk.py           risk scoring for open invoices
  reporting.py      the markdown and JSONL writers
  dashboard.py      the self-contained HTML dashboard

data/               the supplied collections pack, vendored so this runs standalone
out/                generated artefacts (committed, so they can be read without
                    running anything)

docs/
  DOCUMENTATION.md  full technical documentation
  DOCUMENTATION.pdf the same, as a PDF
  architecture.png  the architecture diagram
  NOTES.md          why the policy is shaped this way; the auto/human line
  PART2.md          Part 2 — the concrete-defects thought exercise

deck/
  Presentation Deck.pdf    six-slide overview deck
  build_deck.js            its source
  fix_charts.py            repairs a pptxgenjs chart defect (see deck/README.md)

tools/
  build_pdf.py      Markdown -> PDF via headless Chrome, no dependencies
  architecture.html source of docs/architecture.png
```

## Design notes in brief

- **Invoice state comes from `payments.csv`, never from the `status` column.** The
  pack ships one invoice marked `open` that was paid in full two weeks earlier, and a
  customer email pointing it out.
- **Point-in-time throughout.** On each date the agent sees only invoices issued by
  then, payments received by then, and replies delivered by then. Behaviour profiles
  are recomputed daily from settled history alone.
- **The escalation ladder is shifted by each customer's own recent lateness**, from a
  trailing window rather than lifetime history — one customer in this book degrades
  sharply mid-series and another recovers, and a lifetime average is wrong for both.
- **Reply classification is rule-based, not a model call**, so the same message always
  produces the same decision and every classification cites the phrase that triggered
  it. The reasoning is in `docs/NOTES.md`.

Full technical detail — architecture, the daily decision loop, the behaviour model,
every policy key, and the extension guide — is in
[`docs/DOCUMENTATION.md`](docs/DOCUMENTATION.md) — also available as
[`docs/DOCUMENTATION.pdf`](docs/DOCUMENTATION.pdf).

See [`docs/NOTES.md`](docs/NOTES.md) for the policy rationale, the boundary between what the
agent may do alone and what it may not, and what would have to be true before this
touches a real customer.
