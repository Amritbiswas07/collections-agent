"""Core records. Plain dataclasses; no behaviour beyond derived properties."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date

CENT = 0.005  # settlement tolerance: floats from CSV, compare below half a cent


@dataclass(frozen=True)
class Customer:
    customer_id: str
    name: str
    payment_terms: str


@dataclass(frozen=True)
class Contact:
    customer_id: str
    side: str          # "customer" | "provider"
    role: str          # ap_contact | controller | ceo | owner | sales_owner | collections
    name: str
    email: str
    title: str


@dataclass(frozen=True)
class Payment:
    invoice_id: str
    paid_on: date
    amount: float
    method: str


@dataclass(frozen=True)
class Invoice:
    invoice_id: str
    customer_id: str
    issued_on: date
    due_on: date
    amount: float
    terms: str
    reported_status: str   # the `status` column -- advisory only, never trusted


@dataclass(frozen=True)
class InvoiceState:
    """What an invoice looked like on one specific day, and nothing later."""
    invoice: Invoice
    as_of: date
    paid: float
    outstanding: float
    settled_on: date | None

    @property
    def invoice_id(self) -> str:
        return self.invoice.invoice_id

    @property
    def customer_id(self) -> str:
        return self.invoice.customer_id

    @property
    def is_settled(self) -> bool:
        return self.settled_on is not None

    @property
    def is_part_paid(self) -> bool:
        return not self.is_settled and self.paid > CENT

    @property
    def days_late(self) -> int:
        """Positive = days past due. Negative = days until due."""
        return (self.as_of - self.invoice.due_on).days

    @property
    def is_overdue(self) -> bool:
        return not self.is_settled and self.days_late > 0


@dataclass(frozen=True)
class Reply:
    """An inbound customer email, exactly as received."""
    ref: str           # source filename, e.g. "07_reply.txt"
    received_on: date
    sender: str
    subject: str
    body: str

    @property
    def raw(self) -> str:
        return (
            f"From: {self.sender}\nDate: {self.received_on.isoformat()}\n"
            f"Subject: {self.subject}\n\n{self.body}"
        )


@dataclass
class BehaviourProfile:
    """A customer's payment habits, computed only from what was settled by
    `as_of`. Never looks forward -- this is what makes the replay honest."""
    customer_id: str
    as_of: date
    settled_count: int
    baseline_days: int          # granted latitude, already clamped
    raw_median_days: float      # observed median lateness, unclamped
    lifetime_median_days: float
    trend_days: float           # recent window minus prior window
    deteriorating: bool
    improving: bool
    median_amount: float
    window_used: int
    splits_payments: bool       # habitually pays in instalments
    has_history: bool

    def describe(self) -> str:
        if not self.has_history:
            return "no settled history yet; treated as an on-time payer"
        parts = [
            f"last {self.window_used} of {self.settled_count} settled: median "
            f"{self.raw_median_days:+.0f}d vs due"
        ]
        if self.deteriorating:
            parts.append(f"deteriorating ({self.trend_days:+.0f}d vs prior window)")
        elif self.improving:
            parts.append(f"improving ({self.trend_days:+.0f}d vs prior window)")
        if self.splits_payments:
            parts.append("habitually pays in instalments")
        parts.append(f"latitude granted {self.baseline_days}d")
        return "; ".join(parts)


@dataclass
class Action:
    """One thing the agent decided to do on one day."""
    on: date
    kind: str                   # email | internal_email | task | suppression | ledger_exception
    customer_id: str
    invoice_ids: list[str]
    step: str
    tier: str                   # recipient role
    recipient_name: str
    recipient_email: str
    subject: str
    body: str
    disposition: str            # AUTO_SEND | HELD_FOR_SIGNOFF | SUPPRESSED | NO_SEND
    reason: str
    amount: float = 0.0
    triggered_by: str = ""      # "ladder" | "reply:07_reply.txt" | "guardrail"
    tags: list[str] = field(default_factory=list)
