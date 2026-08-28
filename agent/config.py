"""Loading and validation of policy.toml.

The policy file is the contract with the business. If it is malformed we fail
loudly at startup rather than silently chasing customers on default settings.
"""
from __future__ import annotations

import tomllib
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Any

CUSTOMER_ROLES = ("ap_contact", "controller", "ceo", "owner")
INTERNAL_ROLES = ("sales_owner", "collections")
VALID_ROLES = CUSTOMER_ROLES + INTERNAL_ROLES


class PolicyError(ValueError):
    """policy.toml is malformed. Raised at startup, never mid-run."""


@dataclass(frozen=True)
class LadderStep:
    name: str
    offset_days: int
    recipient: str
    behavioural: bool
    auto_send: bool
    min_amount: float
    requires_baseline_over: float
    tone: str

    @property
    def is_internal(self) -> bool:
        return self.recipient in INTERNAL_ROLES


class Policy:
    """Typed, validated view over policy.toml."""

    def __init__(self, raw: dict[str, Any], source: Path):
        self.raw = raw
        self.source = source
        self.meta = raw["meta"]
        self.economics = raw["economics"]
        self.behaviour = raw["behaviour"]
        self.cadence = raw["cadence"]
        self.guardrails = raw["guardrails"]
        self.replies = raw["replies"]
        self.risk = raw["risk"]
        self.ladder = [LadderStep(**s) for s in raw["ladder"]]
        self.as_of: date = date.fromisoformat(self.meta["as_of_date"])
        self.replay_start: date = date.fromisoformat(self.meta["replay_start"])
        self._validate()

    def _validate(self) -> None:
        if not self.ladder:
            raise PolicyError("policy.toml defines no [[ladder]] steps.")
        if self.replay_start > self.as_of:
            raise PolicyError("meta.replay_start is after meta.as_of_date.")

        seen: set[str] = set()
        last_offset = None
        for step in self.ladder:
            if step.name in seen:
                raise PolicyError(f"duplicate ladder step name {step.name!r}.")
            seen.add(step.name)
            if step.recipient not in VALID_ROLES:
                raise PolicyError(
                    f"ladder step {step.name!r} targets unknown role "
                    f"{step.recipient!r}; valid roles are {', '.join(VALID_ROLES)}."
                )
            if last_offset is not None and step.offset_days <= last_offset:
                raise PolicyError(
                    f"ladder step {step.name!r} has offset_days="
                    f"{step.offset_days}, which does not come after the "
                    f"previous step ({last_offset}). Steps must be ordered."
                )
            last_offset = step.offset_days

        for k in ("band_high", "band_medium"):
            if k not in self.risk:
                raise PolicyError(f"[risk] is missing {k}.")
        if self.risk["band_high"] <= self.risk["band_medium"]:
            raise PolicyError("[risk] band_high must exceed band_medium.")

        for start, end in self.cadence.get("blackout_ranges", []):
            for token in (start, end):
                try:
                    date.fromisoformat(f"2000-{token}")
                except ValueError as exc:
                    raise PolicyError(
                        f"blackout_ranges entry {token!r} is not MM-DD."
                    ) from exc

    def step_by_name(self, name: str) -> LadderStep | None:
        return next((s for s in self.ladder if s.name == name), None)

    def step_index(self, name: str) -> int:
        for i, s in enumerate(self.ladder):
            if s.name == name:
                return i
        return -1


def load_policy(path: Path) -> Policy:
    if not path.exists():
        raise PolicyError(f"policy file not found: {path}")
    with path.open("rb") as fh:
        raw = tomllib.load(fh)
    return Policy(raw, path)
