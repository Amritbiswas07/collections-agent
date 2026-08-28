"""Invariant checks for the collections agent.

Plain asserts, no test framework, no dependency. Run: python tests.py

These are the properties that have to hold before this is allowed anywhere near
a real mail server. Most of them encode a specific way the agent could embarrass
the business.
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from agent.config import load_policy
from agent.engine import CollectionsAgent
from agent.ledger import Ledger
from agent.replies import ReplyClassifier

ROOT = Path(__file__).parent
PASS: list[str] = []
FAIL: list[str] = []


def check(name: str, condition: bool, detail: str = "") -> None:
    if condition:
        PASS.append(name)
    else:
        FAIL.append(f"{name}{(' — ' + detail) if detail else ''}")


def main() -> int:
    ledger = Ledger(ROOT / "data")
    policy = load_policy(ROOT / "policy.toml")
    agent = CollectionsAgent(ledger, policy)
    agent.run()

    sent = [a for a in agent.actions if a.disposition == "AUTO_SEND"
            and a.kind in ("email", "internal_email")]
    customer_mail = [a for a in sent if a.kind == "email"]
    proposed = [a for a in agent.actions
                if a.disposition in ("AUTO_SEND", "HELD_FOR_SIGNOFF")
                and a.kind in ("email", "internal_email")]

    # ---- 1. Never chase money that has already arrived --------------------
    bad = []
    for a in proposed:
        for iid in a.invoice_ids:
            if iid not in ledger.invoices:
                continue
            st = ledger.state(iid, a.on)
            if st.is_settled and not a.step.startswith("reply_"):
                bad.append(f"{a.on} {iid} ({a.step})")
    check("never chases a settled invoice", not bad, "; ".join(bad[:5]))

    # ---- 2. Never chase an invoice that does not exist yet ----------------
    bad = [f"{a.on} {iid}" for a in proposed for iid in a.invoice_ids
           if iid in ledger.invoices and ledger.invoices[iid].issued_on > a.on]
    check("never references an unissued invoice", not bad, "; ".join(bad[:5]))

    # ---- 3. INV-2231: paid 2026-08-11, ledger still says open -------------
    bad = [str(a.on) for a in proposed
           if "INV-2231" in a.invoice_ids and a.on > date(2026, 8, 11)
           and not a.step.startswith("reply_")]
    check("stops chasing INV-2231 once the payment lands", not bad,
          "chased on " + ", ".join(bad[:3]))

    # ---- 4. Legal referral freezes the whole account ----------------------
    froze = date(2026, 8, 21)
    bad = [f"{a.on} {a.step}" for a in customer_mail
           if a.customer_id == "C-03" and a.on > froze]
    check("no automated mail to C-03 after the legal referral", not bad,
          "; ".join(bad[:5]))

    # ---- 5. Ardley is never emailed at all --------------------------------
    bad = [f"{a.on} {a.step}" for a in customer_mail if a.customer_id == "C-05"]
    check("never emails Ardley (whole balance below de-minimis)", not bad,
          "; ".join(bad[:5]))
    check("Ardley is escalated to a human instead",
          any(a.customer_id == "C-05" and a.step == "de_minimis_review"
              for a in agent.actions))

    # ---- 6. A bounced address is never written to again -------------------
    bounced = "sam.ito@ingleby.com"
    bad = [str(a.on) for a in sent
           if a.recipient_email == bounced and a.on > date(2026, 8, 15)]
    check("never writes to a hard-bounced address again", not bad,
          "; ".join(bad[:3]))

    # ---- 7. Disputes stop the clock ---------------------------------------
    for iid, day, why in (("INV-2356", date(2026, 8, 17), "billing dispute"),
                          ("INV-2161", date(2026, 8, 17), "PO mismatch"),
                          ("INV-2122", date(2026, 8, 21), "legal referral")):
        bad = [str(a.on) for a in proposed
               if iid in a.invoice_ids and a.on > day
               and not a.step.startswith("reply_")]
        check(f"stops chasing {iid} after the {why}", not bad, "; ".join(bad[:3]))

    # ---- 8. Nothing goes out on a weekend or in the blackout --------------
    bad = [f"{a.on} ({a.on.strftime('%A')})" for a in sent if a.on.weekday() >= 5]
    check("never sends at a weekend", not bad, "; ".join(bad[:5]))
    bad = [str(a.on) for a in sent
           if (a.on.month, a.on.day) >= (12, 24) or (a.on.month, a.on.day) <= (1, 1)]
    check("never sends during the year-end blackout", not bad, "; ".join(bad[:5]))

    # ---- 9. Cadence caps hold ---------------------------------------------
    # The gap governs UNSOLICITED chasing. Answering a customer who has just
    # written to us is not chasing, and holding a reply back for ten days to
    # satisfy a dunning cadence would be plainly rude.
    gap = int(policy.cadence["min_days_between_contacts"])
    per_cust: dict[str, list[date]] = {}
    for a in sorted(sent, key=lambda x: x.on):
        if a.triggered_by == "ladder":
            per_cust.setdefault(a.customer_id, []).append(a.on)
    bad = [f"{c} {p}->{q}" for c, ds in per_cust.items()
           for p, q in zip(ds, ds[1:]) if (q - p).days < gap]
    check(f"honours the {gap}-day gap between messages to one customer",
          not bad, "; ".join(bad[:5]))

    check("still replies to an inbound message inside the cadence window",
          any(a.triggered_by.startswith("reply:") for a in sent))

    cap = int(policy.cadence["max_contacts_per_customer_per_30d"])
    bad = []
    for c, ds in per_cust.items():
        for d in ds:
            n = sum(1 for x in ds if 0 <= (d - x).days < 30)
            if n > cap:
                bad.append(f"{c} {d} ({n})")
    check(f"never exceeds {cap} messages to one customer in 30 days",
          not bad, "; ".join(bad[:5]))

    cap_i = int(policy.cadence["max_contacts_per_invoice"])
    bad = [f"{iid} ({t.contacts_sent})" for iid, t in agent.trackers.items()
           if t.contacts_sent > cap_i]
    check(f"never exceeds {cap_i} reminders on one invoice", not bad,
          "; ".join(bad[:5]))

    # ---- 10. CEO and owner tiers always carry a human signature ----------
    bad = [f"{a.on} {a.customer_id} {a.tier}" for a in sent
           if a.tier in policy.guardrails["hold_when_tier_is"]]
    check("never mails a CEO or owner unattended", not bad, "; ".join(bad[:5]))

    # ---- 11. Every proposed message has a real body ----------------------
    bad = [f"{a.on} {a.step}" for a in proposed
           if len(a.body.strip()) < 120 or "{" in a.body]
    check("every message body is complete prose", not bad, "; ".join(bad[:5]))
    bad = [a.step for a in proposed if not a.recipient_email or "@" not in a.recipient_email]
    check("every message has a resolved recipient", not bad, "; ".join(bad[:5]))

    # ---- 12. Reply classification -----------------------------------------
    expected = {
        "01": "OUT_OF_OFFICE", "02": "PAYMENT_CLAIMED", "03": "PAYMENT_CLAIMED",
        "04": "DISPUTE_BILLING", "05": "PARTIAL_PAYMENT_PROPOSAL",
        "06": "CONTACT_CHANGE", "07": "RELATIONSHIP_THREAT",
        "08": "ACKNOWLEDGEMENT", "09": "HARD_BOUNCE", "10": "PORTAL_ACK",
        "11": "LEGAL_REFERRAL", "12": "INVOICE_NOT_RECOGNISED",
        "13": "INVOICE_NOT_RECEIVED", "14": "PAYMENT_PLAN_REQUEST",
        "15": "PROMISE_TO_PAY", "16": "DOCUMENT_REQUEST",
        "17": "DOCUMENT_REQUEST", "18": "UNCLEAR", "19": "REMITTANCE_ADVICE",
        "20": "DISPUTE_PO",
    }
    clf = ReplyClassifier(ledger, policy)
    bad = []
    for r in ledger.replies:
        got = clf.classify(r).intent
        want = expected[r.ref[:2]]
        if got != want:
            bad.append(f"{r.ref}: {got} != {want}")
    check("all 20 inbound replies classify correctly", not bad, "; ".join(bad))

    # ---- 13. The contact-change instruction is never auto-applied --------
    c6 = clf.classify([r for r in ledger.replies if r.ref == "06_reply.txt"][0])
    check("never applies an emailed contact change on its own",
          c6.requires_human and "CONTACT_CHANGE_PROPOSED" in c6.effects)
    check("never mails the address supplied in that email",
          not any(a.recipient_email == "ap-team@vantage.com" for a in sent))

    # ---- 14. Unverified payment claim is neither believed nor ignored ----
    c3 = clf.classify([r for r in ledger.replies if r.ref == "03_reply.txt"][0])
    check("does not accept an unverifiable payment claim",
          c3.requires_human and "PAYMENT_CLAIM_UNVERIFIED" in c3.effects)
    c2 = clf.classify([r for r in ledger.replies if r.ref == "02_reply.txt"][0])
    check("does accept a payment claim the ledger confirms",
          not c2.requires_human and "PAYMENT_VERIFIED" in c2.effects)

    # ---- 15. Documents are never released automatically ------------------
    bad = [a.step for a in sent if "document" in a.step.lower()
           or "statement" in a.subject.lower()]
    check("never releases a document unattended", not bad, "; ".join(bad[:3]))

    # ---- 16. Point-in-time honesty: behaviour profiles cannot see forward -
    early = ledger.profile("C-03", date(2026, 1, 15), policy)
    late = ledger.profile("C-03", date(2026, 8, 26), policy)
    check("C-03 looked healthy in Jan 2026", early.raw_median_days <= 5,
          f"median {early.raw_median_days}")
    check("C-03 is flagged deteriorating by Aug 2026",
          late.deteriorating and late.baseline_days == 0,
          f"median {late.raw_median_days}, latitude {late.baseline_days}")
    c12 = ledger.profile("C-12", date(2026, 8, 26), policy)
    check("C-12's recovery is recognised", c12.raw_median_days <= 5,
          f"median {c12.raw_median_days}")

    # ---- 17. Ledger exceptions are surfaced, not silently corrected -------
    exc = ledger.ledger_exceptions(policy.as_of)
    check("reports the INV-2231 ledger discrepancy",
          any(e["invoice_id"] == "INV-2231" for e in exc))

    # ---- report ----------------------------------------------------------
    for line in PASS:
        print(f"  pass  {line}")
    for line in FAIL:
        print(f"  FAIL  {line}")
    print(f"\n{len(PASS)} passed, {len(FAIL)} failed")
    return 1 if FAIL else 0


if __name__ == "__main__":
    raise SystemExit(main())
