"""What the court dashboard shows: hearings in the next few days, each with its gate."""

from __future__ import annotations

from datetime import date, datetime

from manu.orchestrator import clocks, mock
from manu.orchestrator.model import BASIS_LABELS, ENTITY_LABELS, SEVERITY, Hearing
from manu.orchestrator.readiness import by_entity, evaluate


def _hearing_view(h: Hearing, events, now: datetime) -> dict:
    r = evaluate(h, events, now)
    return {
        "hearing": h.model_dump(mode="json"),
        "readiness": r.model_dump(mode="json"),
        "entities": by_entity(r.checks),
        "events": [e.model_dump(mode="json") for e in sorted((e for e in events if e.case_id == h.case_id), key=lambda e: e.at, reverse=True)],
    }


def court_overview(today: date) -> dict:
    now, hearings, events = mock.build(today)
    rows = [_hearing_view(h, events, now) for h in hearings]
    rows.sort(key=lambda r: r["hearing"]["at"])
    worst = {s: sum(r["readiness"]["overall"] == s for r in rows) for s in SEVERITY}
    sample_clocks = [
        clocks.run("DOCS_14", date.fromordinal(today.toordinal() - 18), today, met_on=date.fromordinal(today.toordinal() - 18)),
        clocks.run("COMMIT_90", date.fromordinal(today.toordinal() - 84), today),
        clocks.run("CHARGE_60", date.fromordinal(today.toordinal() - 70), today),
    ]
    return {
        "mock": True,
        "note": "Demo data. Fictional cases, no live feed. Every status shows its basis.",
        "as_of": now.isoformat(),
        "court": mock.COURT,
        "summary": worst,
        "hearings": rows,
        "entity_labels": ENTITY_LABELS,
        "basis_labels": BASIS_LABELS,
        "clocks": sample_clocks,
    }
