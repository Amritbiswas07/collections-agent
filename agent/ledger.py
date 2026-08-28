"""The ledger: loading, and point-in-time reconstruction.

Two principles drive this module.

1. `payments.csv` is the truth, `invoices.csv:status` is a claim. The pack
   ships with INV-2231 marked `open` while carrying a payment that settles it
   in full on 2026-08-11 -- and reply 02 is the customer telling us so. An
   agent that trusts the status column chases a customer for money they have
   already sent, which is the most expensive mistake in collections.

2. Nothing may look forward. Every accessor takes an `as_of` date and filters
   the underlying rows to it, so the replay cannot accidentally know the
   future.
"""
from __future__ import annotations

import csv
import re
import statistics
from collections import defaultdict
from datetime import date
from pathlib import Path

from .model import (
    CENT,
    BehaviourProfile,
    Contact,
    Customer,
    Invoice,
    InvoiceState,
    Payment,
    Reply,
)

_HEADER = re.compile(r"^(From|Date|Subject):\s*(.*)$", re.MULTILINE)


class DataError(ValueError):
    """The data pack could not be read as expected."""


class Ledger:
    def __init__(self, data_dir: Path):
        self.dir = data_dir
        self.customers: dict[str, Customer] = {}
        self.contacts: dict[str, dict[str, Contact]] = defaultdict(dict)
        self.invoices: dict[str, Invoice] = {}
        self.payments: dict[str, list[Payment]] = defaultdict(list)
        self.replies: list[Reply] = []
        self._by_customer: dict[str, list[Invoice]] = defaultdict(list)
        self._email_index: dict[str, Contact] = {}
        self._profile_cache: dict[tuple[str, date], BehaviourProfile] = {}
        self._load()

    # ---------------------------------------------------------------- loading

    def _rows(self, name: str) -> list[dict[str, str]]:
        path = self.dir / name
        if not path.exists():
            raise DataError(f"missing required file: {path}")
        with path.open(newline="", encoding="utf-8-sig") as fh:
            return [r for r in csv.DictReader(fh) if any(v.strip() for v in r.values())]

    def _load(self) -> None:
        for r in self._rows("customers.csv"):
            self.customers[r["customer_id"]] = Customer(
                r["customer_id"], r["customer_name"], r["payment_terms"]
            )

        for r in self._rows("contacts.csv"):
            c = Contact(
                r["customer_id"], r["side"], r["contact_type"],
                r["name"], r["email"].strip().lower(), r["title"],
            )
            self.contacts[c.customer_id][c.role] = c
            self._email_index.setdefault(c.email, c)

        for r in self._rows("invoices.csv"):
            inv = Invoice(
                r["invoice_id"], r["customer_id"],
                date.fromisoformat(r["issue_date"]),
                date.fromisoformat(r["due_date"]),
                float(r["amount"]), r["terms"], r["status"],
            )
            if inv.customer_id not in self.customers:
                raise DataError(f"{inv.invoice_id} references unknown customer "
                                f"{inv.customer_id}")
            self.invoices[inv.invoice_id] = inv
            self._by_customer[inv.customer_id].append(inv)

        for lst in self._by_customer.values():
            lst.sort(key=lambda i: (i.issued_on, i.invoice_id))

        for r in self._rows("payments.csv"):
            # Payments against unknown invoices are kept, not dropped -- they
            # are surfaced as ledger exceptions rather than silently lost.
            self.payments[r["invoice_id"]].append(
                Payment(r["invoice_id"], date.fromisoformat(r["payment_date"]),
                        float(r["amount"]), r["method"])
            )
        for lst in self.payments.values():
            lst.sort(key=lambda p: p.paid_on)

        rdir = self.dir / "inbound_replies"
        if rdir.exists():
            for path in sorted(rdir.glob("*.txt")):
                self.replies.append(self._parse_reply(path))
        self.replies.sort(key=lambda r: (r.received_on, r.ref))

    @staticmethod
    def _parse_reply(path: Path) -> Reply:
        text = path.read_text(encoding="utf-8")
        fields = {m.group(1): m.group(2).strip() for m in _HEADER.finditer(text)}
        for key in ("From", "Date", "Subject"):
            if key not in fields:
                raise DataError(f"{path.name} has no {key}: header")
        # Body is everything after the last header line.
        end = max(m.end() for m in _HEADER.finditer(text))
        return Reply(
            ref=path.name,
            received_on=date.fromisoformat(fields["Date"]),
            sender=fields["From"].strip().lower(),
            subject=fields["Subject"],
            body=text[end:].strip("\n").strip(),
        )

    # ------------------------------------------------------------- accessors

    def contact(self, customer_id: str, role: str) -> Contact | None:
        return self.contacts.get(customer_id, {}).get(role)

    def contact_by_email(self, email: str) -> Contact | None:
        return self._email_index.get(email.strip().lower())

    def customer_of_email(self, email: str) -> str | None:
        c = self.contact_by_email(email)
        return c.customer_id if c else None

    def state(self, invoice_id: str, as_of: date) -> InvoiceState:
        """Reconstruct an invoice as it stood on `as_of`, from payments only."""
        inv = self.invoices[invoice_id]
        paid = 0.0
        settled_on: date | None = None
        for p in self.payments.get(invoice_id, ()):
            if p.paid_on > as_of:
                break
            paid += p.amount
            if settled_on is None and paid >= inv.amount - CENT:
                settled_on = p.paid_on
        return InvoiceState(
            invoice=inv, as_of=as_of, paid=round(paid, 2),
            outstanding=round(max(inv.amount - paid, 0.0), 2),
            settled_on=settled_on,
        )

    def visible_invoices(self, as_of: date, customer_id: str | None = None
                         ) -> list[Invoice]:
        """Invoices that had been issued by `as_of`. Nothing issued later
        exists as far as the agent on that day is concerned."""
        src = (self._by_customer[customer_id] if customer_id
               else [i for c in sorted(self._by_customer) for i in self._by_customer[c]])
        return [i for i in src if i.issued_on <= as_of]

    def open_states(self, as_of: date, customer_id: str | None = None
                    ) -> list[InvoiceState]:
        out = [self.state(i.invoice_id, as_of)
               for i in self.visible_invoices(as_of, customer_id)]
        return [s for s in out if not s.is_settled]

    def replies_on(self, day: date) -> list[Reply]:
        return [r for r in self.replies if r.received_on == day]

    # --------------------------------------------------------- behaviour

    def profile(self, customer_id: str, as_of: date, policy) -> BehaviourProfile:
        """Payment habits from invoices settled strictly before `as_of`.

        Uses a trailing window rather than lifetime history. Perrin (C-03) has
        a lifetime median of +1 day and a current reality of +45; Woodvale
        (C-12) has the reverse. A lifetime number is wrong for both.
        """
        key = (customer_id, as_of)
        if key in self._profile_cache:
            return self._profile_cache[key]

        b = policy.behaviour
        window = int(b["baseline_window"])

        settled: list[tuple[date, int, float, int]] = []  # settled_on, late, amt, n_pay
        for inv in self._by_customer[customer_id]:
            if inv.issued_on > as_of:
                continue
            st = self.state(inv.invoice_id, as_of)
            if st.settled_on is not None and st.settled_on < as_of:
                settled.append((
                    st.settled_on,
                    (st.settled_on - inv.due_on).days,
                    inv.amount,
                    len([p for p in self.payments.get(inv.invoice_id, ())
                         if p.paid_on <= as_of]),
                ))
        settled.sort(key=lambda t: t[0])

        n = len(settled)
        has_history = n >= int(b["min_history_for_baseline"])
        lates = [t[1] for t in settled]
        amounts = [t[2] for t in settled]

        if not has_history:
            prof = BehaviourProfile(
                customer_id, as_of, n, int(b["default_baseline_days"]),
                float(lates and statistics.median(lates) or 0.0),
                float(lates and statistics.median(lates) or 0.0),
                0.0, False, False,
                float(amounts and statistics.median(amounts) or 0.0),
                n, False, False,
            )
            self._profile_cache[key] = prof
            return prof

        recent = lates[-window:]
        prior = lates[-2 * window:-window]
        raw_median = float(statistics.median(recent))
        lifetime_median = float(statistics.median(lates))
        trend = (raw_median - float(statistics.median(prior))) if prior else 0.0

        thresh = float(b["deterioration_threshold_days"])
        deteriorating = bool(prior) and trend >= thresh
        improving = bool(prior) and trend <= -thresh

        granted = raw_median
        if deteriorating:
            # Latitude is a courtesy extended to customers whose habits are
            # stable. A customer whose habits are sliding does not get it.
            granted = raw_median * float(b["deteriorating_baseline_multiplier"])
        baseline = int(round(max(float(b["baseline_min_days"]),
                                 min(float(b["baseline_max_days"]), granted))))

        recent_rows = settled[-window:]
        splits = sum(1 for t in recent_rows if t[3] > 1) >= max(2, len(recent_rows) // 3)

        prof = BehaviourProfile(
            customer_id, as_of, n, baseline, raw_median, lifetime_median,
            trend, deteriorating, improving,
            float(statistics.median(amounts)), len(recent), splits, True,
        )
        self._profile_cache[key] = prof
        return prof

    # --------------------------------------------------------- exceptions

    def ledger_exceptions(self, as_of: date) -> list[dict]:
        """Places the accounting export disagrees with the payment record.

        Reported, never silently corrected -- the agent's job is to stop
        chasing, and to tell a human the books are wrong."""
        out: list[dict] = []
        for iid, inv in self.invoices.items():
            st = self.state(iid, as_of)
            if st.is_settled and inv.reported_status == "open":
                out.append({
                    "invoice_id": iid, "customer_id": inv.customer_id,
                    "kind": "paid_but_marked_open",
                    "detail": (f"settled in full on {st.settled_on} "
                               f"(${st.paid:,.2f}) but exported as 'open'"),
                    "amount": inv.amount,
                })
            elif not st.is_settled and inv.reported_status == "paid":
                out.append({
                    "invoice_id": iid, "customer_id": inv.customer_id,
                    "kind": "open_but_marked_paid",
                    "detail": (f"exported as 'paid' but only ${st.paid:,.2f} of "
                               f"${inv.amount:,.2f} is receipted"),
                    "amount": inv.amount,
                })
        for iid in self.payments:
            if iid not in self.invoices:
                out.append({
                    "invoice_id": iid, "customer_id": "?",
                    "kind": "payment_without_invoice",
                    "detail": "payment received against an invoice not in the ledger",
                    "amount": sum(p.amount for p in self.payments[iid]),
                })
        return sorted(out, key=lambda d: d["invoice_id"])
