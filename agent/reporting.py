"""Writers for the dry-run artefacts.

Nothing here sends anything. Every message the agent decided on is written out
in full, including the ones it decided not to send, because a collections agent
is judged as much on its restraint as on its output.
"""
from __future__ import annotations

import json
import re
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

from .model import Action
from .templates import money

DISPOSITION_LABEL = {
    "AUTO_SEND": "AUTO-SEND",
    "HELD_FOR_SIGNOFF": "HELD FOR SIGN-OFF",
    "SUPPRESSED": "SUPPRESSED",
    "NO_SEND": "NO ACTION",
}

MONTHS = ["", "January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December"]


def _quote(text: str) -> str:
    return "\n".join(f"    {line}" if line.strip() else "" for line in text.splitlines())


def summarise(agent, ledger, policy) -> dict:
    acts = agent.actions
    sent = [a for a in acts if a.disposition == "AUTO_SEND"]
    held = [a for a in acts if a.disposition == "HELD_FOR_SIGNOFF"]
    supp = [a for a in acts if a.disposition == "SUPPRESSED"]
    return {
        "replay_start": policy.replay_start.isoformat(),
        "as_of": policy.as_of.isoformat(),
        "days": (policy.as_of - policy.replay_start).days + 1,
        "invoices": len(ledger.invoices),
        "customers": len(ledger.customers),
        "replies": len(ledger.replies),
        "actions": len(acts),
        "auto_send": len(sent),
        "customer_emails": len([a for a in sent if a.kind == "email"]),
        "internal_emails": len([a for a in sent if a.kind == "internal_email"]),
        "held": len(held),
        "suppressed": len(supp),
        "no_send": len([a for a in acts if a.disposition == "NO_SEND"]),
        "by_step": dict(Counter(a.step.split(":")[0] for a in acts)),
        "by_tier": dict(Counter(a.tier for a in sent)),
    }


# A period is not a sentence boundary when it sits inside "$34,354.30" or
# "sam.ito@ingleby.com". Require whitespace and a capital, or take the whole
# thing.
_SENTENCE = re.compile(r"^(.{20,180}?[.!?])(?:\s+[A-Z(]|$)", re.S)


def _first_sentence(text: str, limit: int = 180) -> str:
    text = " ".join(text.split())
    m = _SENTENCE.match(text)
    if m:
        return m.group(1).rstrip(".").rstrip()
    return text[:limit].rstrip().rstrip(".") + ("…" if len(text) > limit else "")


def _is_judgement_call(a: Action) -> bool:
    """Decisions driven by something other than the calendar.

    Cadence and volume holds are excluded: they are arithmetic, not judgement,
    and counting 119 of them would drown the entries that actually matter.
    """
    if a.step.split(":")[0] in ("cadence_hold", "volume_cap"):
        return False
    return (a.triggered_by.startswith("reply:")
            or a.triggered_by == "promise-tracking"
            or a.disposition in ("SUPPRESSED", "HELD_FOR_SIGNOFF")
            or a.step == "de_minimis_review")


# ------------------------------------------------------------------ replay log

def write_replay_log(agent, ledger, policy, path: Path) -> None:
    s = summarise(agent, ledger, policy)
    by_day: dict[date, list[Action]] = defaultdict(list)
    for a in agent.actions:
        by_day[a.on].append(a)

    out: list[str] = []
    w = out.append

    w("# Dry-run replay log")
    w("")
    w(f"Simulated {s['replay_start']} to {s['as_of']} ({s['days']} days), "
      f"{s['invoices']} invoices across {s['customers']} customers.")
    w("")
    w("**Nothing in this file was sent.** Every entry is what the agent would "
      "have done, written to disk instead of to a mail server.")
    w("")
    w("At each date the agent sees only what was known that morning: invoices "
      "issued by then, payments received by then, replies delivered by then. "
      "Payment behaviour profiles are recomputed daily from settled history "
      "only, so the agent's opinion of a customer in March 2025 is formed "
      "without any knowledge of what they did in 2026.")
    w("")

    w("## What the agent did")
    w("")
    w("| | Count |")
    w("|---|---:|")
    w(f"| Decisions recorded | {s['actions']} |")
    w(f"| Sent unattended — to customers | {s['customer_emails']} |")
    w(f"| Sent unattended — internal | {s['internal_emails']} |")
    w(f"| Held for human sign-off | {s['held']} |")
    w(f"| Suppressed (deliberately not sent) | {s['suppressed']} |")
    w(f"| Inbound replies handled | {s['replies']} |")
    w("")
    w(f"Across {s['days']} days and {s['invoices']} invoices the agent sent "
      f"{s['customer_emails']} emails to customers — roughly "
      f"{s['customer_emails'] / (s['days'] / 30.0):.1f} a month across the whole "
      f"book. The restraint is the point: the suppressed and held entries below "
      f"are where the policy actually earns its keep.")
    w("")

    w("### Ladder steps used")
    w("")
    w("| Step | Times triggered |")
    w("|---|---:|")
    for step, n in sorted(s["by_step"].items(), key=lambda kv: -kv[1]):
        w(f"| `{step}` | {n} |")
    w("")

    # -- the entries a reviewer should not miss ---------------------------
    judgement = [a for a in agent.actions if _is_judgement_call(a)]
    w("## Judgement calls")
    w("")
    mech = len([a for a in agent.actions
                if a.step.split(":")[0] in ("cadence_hold", "volume_cap")])
    w(f"{len(judgement)} of the {len(agent.actions)} decisions were driven by "
      f"something other than the calendar — a reply handled, a commitment "
      f"broken, a message held for a person, or a message deliberately not "
      f"sent. (A further {mech} were mechanical cadence and volume holds, which "
      f"are arithmetic rather than judgement.) They are marked **[J]** in the "
      f"log below. One of each kind:")
    w("")
    seen: set[str] = set()
    for a in judgement:
        key = f"{a.customer_id}:{a.step.split(':')[0]}"
        if key in seen or a.step.startswith(("cadence_hold", "volume_cap")):
            continue
        seen.add(key)
        w(f"- **{a.on}** · `{a.customer_id}` · {a.step} — "
          f"{_first_sentence(a.reason)}.")
    w("")

    w("## Chronological log")
    w("")
    w("Legend: **AUTO-SEND** the agent may send this unattended · "
      "**HELD FOR SIGN-OFF** queued for a person · "
      "**SUPPRESSED** deliberately not sent · "
      "**NO ACTION** noted, no reply warranted.")
    w("")

    current_month = None
    for day in sorted(by_day):
        if (day.year, day.month) != current_month:
            current_month = (day.year, day.month)
            w("")
            w(f"### {MONTHS[day.month]} {day.year}")
            w("")
        for a in by_day[day]:
            cust = ledger.customers.get(a.customer_id)
            name = cust.name if cust else a.customer_id
            mark = " **[J]**" if _is_judgement_call(a) else ""
            w(f"#### {day} · {a.customer_id} {name} · `{a.step}`{mark}")
            w("")
            w(f"- **Disposition:** {DISPOSITION_LABEL[a.disposition]}")
            if a.recipient_email not in ("-", ""):
                w(f"- **Recipient:** {a.recipient_name} "
                  f"<{a.recipient_email}> — tier `{a.tier}`")
            if a.invoice_ids:
                w(f"- **Invoices:** {', '.join(a.invoice_ids)}")
            if a.amount:
                w(f"- **Amount:** {money(a.amount)}")
            w(f"- **Trigger:** {a.triggered_by}")
            w(f"- **Why:** {a.reason}")
            if a.subject:
                w(f"- **Subject:** {a.subject}")
            w("")
            if a.body.strip():
                w("<details><summary>Message body</summary>")
                w("")
                w(_quote(a.body))
                w("")
                w("</details>")
                w("")
    path.write_text("\n".join(out) + "\n", encoding="utf-8")


def write_replay_jsonl(agent, path: Path) -> None:
    with path.open("w", encoding="utf-8") as fh:
        for a in agent.actions:
            fh.write(json.dumps({
                "date": a.on.isoformat(), "kind": a.kind,
                "customer_id": a.customer_id, "invoice_ids": a.invoice_ids,
                "step": a.step, "tier": a.tier,
                "recipient_name": a.recipient_name,
                "recipient_email": a.recipient_email,
                "subject": a.subject, "body": a.body,
                "disposition": a.disposition, "reason": a.reason,
                "amount": round(a.amount, 2), "triggered_by": a.triggered_by,
                "tags": a.tags,
            }, ensure_ascii=False) + "\n")


# --------------------------------------------------------------- review queue

def write_review_queue(agent, ledger, policy, path: Path) -> None:
    held = [a for a in agent.actions if a.disposition == "HELD_FOR_SIGNOFF"]
    held.sort(key=lambda a: (-a.amount, a.on))
    out = ["# Review queue — items the agent will not send alone", "",
           f"{len(held)} items, {money(sum(a.amount for a in held))} referenced. "
           f"Ordered by amount.", "",
           "Every item here is a place the policy stops and asks for a person. "
           "The agent has done the work — drafted the message, gathered the "
           "invoices, stated its reasoning — and then declined to act on it.", ""]
    for a in held:
        cust = ledger.customers.get(a.customer_id)
        out += [f"## {a.on} · {a.customer_id} {cust.name if cust else ''} · "
                f"`{a.step}`", "",
                f"- **Amount:** {money(a.amount)}",
                f"- **Invoices:** {', '.join(a.invoice_ids) or '—'}",
                f"- **Would go to:** {a.recipient_name} <{a.recipient_email}> "
                f"(`{a.tier}`)",
                f"- **Held because:** {a.reason}", "",
                f"**{a.subject}**", "", _quote(a.body), ""]
    path.write_text("\n".join(out) + "\n", encoding="utf-8")


# ---------------------------------------------------------------- risk report

def write_risk_report(items, agent, ledger, policy, path: Path) -> None:
    as_of = policy.as_of
    total = sum(i.outstanding for i in items)
    at_risk = sum(i.at_risk for i in items)
    bands = Counter(i.band for i in items)

    out = ["# Risk report — currently open invoices", "",
           f"As of **{as_of}**. {len(items)} open invoices, "
           f"{money(total)} outstanding.", "",
           "Two questions are answered separately, because they have different "
           "answers. **Score** is how likely this invoice is to go late. "
           "**At risk** is that likelihood applied to the money — the expected "
           "dollars that land late — and it is what the list is ordered by. "
           "Ardley's invoices are the most certain to be late on the entire "
           "ledger and among the least worth anyone's morning; ranking on "
           "expected dollars keeps both facts visible.", "",
           f"**{money(at_risk)}** of the {money(total)} open is expected to go "
           f"late on current behaviour.", "",
           "| Band | Invoices | Outstanding |", "|---|---:|---:|"]
    for band in ("HIGH", "MEDIUM", "LOW"):
        sub = [i for i in items if i.band == band]
        out.append(f"| {band} | {bands[band]} | "
                   f"{money(sum(i.outstanding for i in sub))} |")
    out.append("")

    # -- account level ---------------------------------------------------
    out += ["## By account", "",
            "| Customer | Open | Outstanding | Expected at risk | Position |",
            "|---|---:|---:|---:|---|"]
    per: dict[str, list] = defaultdict(list)
    for i in items:
        per[i.customer_id].append(i)
    for cid in sorted(per, key=lambda c: -sum(i.at_risk for i in per[c])):
        sub = per[cid]
        prof = ledger.profile(cid, as_of, policy)
        acct = agent.accounts[cid]
        note = []
        if acct.frozen_reason:
            note.append(f"**frozen — {acct.frozen_reason.lower().replace('_', ' ')}**")
        if prof.deteriorating:
            note.append(f"deteriorating {prof.trend_days:+.0f}d")
        elif prof.improving:
            note.append(f"improving {prof.trend_days:+.0f}d")
        note.append(f"normally {prof.raw_median_days:+.0f}d vs due")
        if acct.suppressed_emails:
            note.append("AP address bounced")
        out.append(f"| {cid} {sub[0].customer_name} | {len(sub)} | "
                   f"{money(sum(i.outstanding for i in sub))} | "
                   f"{money(sum(i.at_risk for i in sub))} | {'; '.join(note)} |")
    out.append("")

    # -- invoice level ----------------------------------------------------
    out += ["## Invoice by invoice", ""]
    for i in items:
        state = (f"{-i.days_to_due} days overdue" if i.already_late
                 else f"due in {i.days_to_due} days")
        out += [f"### {i.invoice_id} · {i.customer_id} {i.customer_name} · "
                f"{i.band} ({i.score}/100)", "",
                f"- **Outstanding:** {money(i.outstanding)} · "
                f"expected at risk {money(i.at_risk)}",
                f"- **Due:** {i.due_on} ({state})"]
        if i.predicted_pay_on:
            out.append(f"- **Expected payment:** {i.predicted_pay_on} "
                       f"({i.predicted_days_late:+d} days against terms)")
        else:
            out.append(f"- **Expected payment:** not forecastable — "
                       f"{i.blocked_by.lower().replace('_', ' ')}")
        out += ["", "**Why:**", ""]
        out += [f"- {r}" for r in i.reasons]
        if i.mitigations:
            out += ["", "**Against that:**", ""] + [f"- {m}" for m in i.mitigations]
        out.append("")
    path.write_text("\n".join(out) + "\n", encoding="utf-8")


# ----------------------------------------------------------- ledger exceptions

def write_ledger_exceptions(ledger, policy, path: Path) -> None:
    exc = ledger.ledger_exceptions(policy.as_of)
    out = ["# Ledger exceptions", "",
           f"As of {policy.as_of}. Places the accounting export disagrees with "
           f"the payment record.", "",
           "The agent derives every invoice's state from `payments.csv` and "
           "treats the `status` column in `invoices.csv` as a claim rather than "
           "a fact. These are the disagreements. None have been corrected — "
           "correcting the books is not the agent's job. Not chasing money that "
           "has already arrived is.", ""]
    if not exc:
        out.append("No exceptions found.")
    for e in exc:
        out += [f"## {e['invoice_id']} · {e['customer_id']}", "",
                f"- **Type:** `{e['kind']}`",
                f"- **Detail:** {e['detail']}",
                f"- **Amount:** {money(e['amount'])}", ""]
        if e["invoice_id"] == "INV-2231":
            out += ["This one was also reported by the customer. Reply "
                    "`02_reply.txt` on 2026-08-19 states the invoice was paid on "
                    "11 August by ACH. The payment record agrees with them. An "
                    "agent trusting the `status` column would have argued with a "
                    "customer who was right.", ""]
    path.write_text("\n".join(out) + "\n", encoding="utf-8")


# ------------------------------------------------------------- reply register

def write_reply_register(agent, ledger, path: Path) -> None:
    out = ["# Inbound reply register", "",
           f"{len(agent.classifications)} replies received and classified.", "",
           "For each: what the agent read it as, the literal text that triggered "
           "that reading, what it changed, and whether the agent was allowed to "
           "act on it alone.", ""]
    for c in sorted(agent.classifications, key=lambda x: x.reply.ref):
        cust = ledger.customers.get(c.customer_id or "")
        out += [f"## {c.reply.ref} — {c.label}", "",
                f"- **Received:** {c.reply.received_on} from `{c.reply.sender}`",
                f"- **Account:** {c.customer_id or '—'} "
                f"{cust.name if cust else ''} ({c.attribution})",
                f"- **Classified:** `{c.intent}` — matched on "
                f"\"{c.matched_on}\" ({c.rule_description})"]
        if c.invoice_ids:
            out.append(f"- **Invoices:** {', '.join(c.invoice_ids)}")
        if c.unknown_invoice_ids:
            out.append(f"- **References not in our ledger:** "
                       f"{', '.join(c.unknown_invoice_ids)}")
        out.append(f"- **Effects:** {', '.join(c.effects) or 'none'}")
        if c.pause_until:
            out.append(f"- **Dunning paused until:** {c.pause_until}")
        if c.promise_date:
            out.append(f"- **Promise recorded for:** {c.promise_date}")
        out.append(f"- **Handled by:** "
                   f"{'human — held for review' if c.requires_human else 'agent, unattended'}")
        out += ["", "**Agent's reading**", "", c.agent_summary]
        if c.human_task:
            out += ["", "**Action required**", "", c.human_task]
        out += ["", "<details><summary>Original message</summary>", "",
                _quote(c.reply.raw), "", "</details>", ""]
    path.write_text("\n".join(out) + "\n", encoding="utf-8")
