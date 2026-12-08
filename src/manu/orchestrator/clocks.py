"""Statutory clocks that run between entities, counted from a dated event.

`verified` says whether the period was checked against a primary source. Periods taken
from the research report only are flagged and shown as such until someone reads the
section. Manu shows the working, never a conclusion that someone is in breach.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, timedelta
from typing import Literal


@dataclass(frozen=True)
class ClockSpec:
    code: str
    label: str
    section: str
    days: int
    starts_from: str
    verified: bool
    note: str = ""


CLOCKS: dict[str, ClockSpec] = {
    c.code: c
    for c in [
        ClockSpec("DOCS_14", "Supply police report and documents to accused", "BNSS s.230", 14, "accused's production or appearance", True,
                  "'in no case beyond fourteen days' (research.lawsathi.in text of s.230)."),
        ClockSpec("COMMIT_90", "Commit to Court of Session", "BNSS s.232", 90, "cognizance", False,
                  "90 days, extendable to 180, per the research report. Read the section before relying on it."),
        ClockSpec("CHARGE_60", "Frame charge", "BNSS s.251", 60, "document supply / committal", False,
                  "60 days per the research report. Start point not settled. Read the section first."),
        ClockSpec("SANCTION_120", "Deemed sanction if no decision", "BNSS deemed-sanction rule", 120, "sanction request", False,
                  "Per the research report only."),
        ClockSpec("JUDGMENT_30", "Pronounce judgment after arguments", "BNSS s.392", 30, "end of arguments", False,
                  "30 days, 45 with written reasons, per the research report. Upload within 7 days (also unverified)."),
    ]
}

ClockState = Literal["running", "due_soon", "overdue", "met"]


def run(code: str, start: date, today: date, met_on: date | None = None, warn_days: int = 7) -> dict:
    spec = CLOCKS[code]
    due = start + timedelta(days=spec.days)
    if met_on is not None:
        state: ClockState = "met"
    elif today > due:
        state = "overdue"
    elif (due - today).days <= warn_days:
        state = "due_soon"
    else:
        state = "running"
    return {
        "code": code,
        "label": spec.label,
        "section": spec.section,
        "starts_from": spec.starts_from,
        "start": start.isoformat(),
        "due": due.isoformat(),
        "days_left": (due - today).days,
        "state": state,
        "verified": spec.verified,
        "working": f"{start.isoformat()} + {spec.days} days = {due.isoformat()}",
        "note": spec.note,
    }
