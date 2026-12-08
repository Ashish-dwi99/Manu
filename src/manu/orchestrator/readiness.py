"""The pre-hearing readiness gate.

For each hearing, look at what it needs (summons served, accused produced, report in,
counsel and prosecutor present, certificates filed) and judge each need from the latest
event on file. Rules:

* no event means `unknown` once the hearing is inside 72 hours, never `ready`;
* a positive event means `ready`, however old (a staleness rule needs real data first);
* a negative event means `blocked`;
* an issued-but-unconfirmed event is `waiting`, and `at_risk` inside 72 hours.

The gate states facts and who a person could ask. It never decides listing, adjourns,
or contacts anyone.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from manu.orchestrator.model import (
    ENTITY_LABELS,
    SEVERITY,
    Check,
    EntityEvent,
    EntityKind,
    Hearing,
    Need,
    Readiness,
    State,
)


@dataclass(frozen=True)
class NeedSpec:
    code: str
    entity: EntityKind
    label: str
    positive: tuple[str, ...]
    negative: tuple[str, ...]
    pending: tuple[str, ...]
    ask: str


SPECS: dict[str, NeedSpec] = {
    s.code: s
    for s in [
        NeedSpec("SERVICE", "process_service", "Summons or notice served", ("SUMMONS_SERVED",), ("SUMMONS_UNSERVED",), ("SUMMONS_ISSUED",), "SHO summons cell / bailiff"),
        NeedSpec("PRODUCTION", "prison", "Accused produced (escort or VC slot)", ("PRODUCTION_CONFIRMED",), ("PRODUCTION_FAILED",), ("PRODUCTION_REQUESTED",), "Jail Superintendent"),
        NeedSpec("FSL_REPORT", "forensic", "Forensic report on file", ("FSL_REPORT_RECEIVED",), ("FSL_REPORT_DELAYED",), ("FSL_REPORT_REQUISITIONED",), "FSL nodal officer / IO"),
        NeedSpec("WITNESS", "witness", "Witness present", ("WITNESS_CONFIRMED",), ("WITNESS_UNAVAILABLE",), ("WITNESS_SUMMONED",), "IO / prosecutor"),
        NeedSpec("COUNSEL", "defence", "Defence counsel present", ("COUNSEL_CONFIRMED",), ("COUNSEL_UNAVAILABLE",), (), "Counsel on record / DLSA"),
        NeedSpec("PROSECUTOR", "prosecution", "Prosecutor ready", ("PROSECUTOR_READY",), ("PROSECUTOR_NOT_READY",), (), "Public Prosecutor"),
        NeedSpec("EVIDENCE_CERT", "custodian", "BSA s.63 certificate filed", ("S63_CERT_FILED",), ("S63_CERT_MISSING",), ("S63_CERT_REQUESTED",), "IO / device custodian"),
        NeedSpec("DOCS", "registry", "Documents supplied to accused", ("DOCS_SUPPLIED",), (), (), "Court copying branch"),
        NeedSpec("MLR", "medical", "Medico-legal report on file", ("MLR_RECEIVED",), ("MLR_MISSING",), ("MLR_REQUESTED",), "Hospital medical officer"),
    ]
}

T72 = 72.0
T24 = 24.0


def _window(hours: float) -> str:
    if hours < 0:
        return "past"
    if hours <= T24:
        return "t24"
    if hours <= T72:
        return "t72"
    return "open"


def _check(need: Need, hearing: Hearing, events: list[EntityEvent], hours: float) -> Check:
    spec = SPECS[need.code]
    mine = [
        e
        for e in events
        if e.case_id == hearing.case_id
        and e.entity == spec.entity
        and e.subject == need.subject
        and e.type in (*spec.positive, *spec.negative, *spec.pending)
        and e.at <= hearing.at
    ]
    mine.sort(key=lambda e: e.at)
    base = dict(code=need.code, subject=need.subject, entity=spec.entity, label=spec.label, ask=spec.ask)
    inside = hours <= T72
    if not mine:
        state: State = "unknown" if inside else "waiting"
        detail = "Nobody has reported on this yet." if inside else "Not yet due."
        return Check(**base, state=state, basis="none", detail=detail)
    last = mine[-1]
    if last.type in spec.positive:
        state = "ready"
    elif last.type in spec.negative:
        state = "blocked"
    else:
        state = "at_risk" if inside else "waiting"
    return Check(**base, state=state, basis=last.basis, detail=last.summary, as_of=last.at, event_id=last.id)


def evaluate(hearing: Hearing, events: list[EntityEvent], now: datetime) -> Readiness:
    hours = (hearing.at - now).total_seconds() / 3600
    checks = [_check(n, hearing, events, hours) for n in hearing.needs]
    checks.sort(key=lambda c: -SEVERITY[c.state])
    overall: State = max((c.state for c in checks), key=lambda s: SEVERITY[s], default="ready")
    blockers = sum(c.state == "blocked" for c in checks)
    unknown = sum(c.state in ("unknown", "at_risk") for c in checks)
    window = _window(hours)
    flags: list[str] = []
    open_n = blockers + unknown
    if window == "t72" and open_n:
        flags.append(f"Inside 72 hours with {open_n} need(s) not confirmed.")
    if window == "t24" and open_n:
        flags.append(f"Inside 24 hours with {open_n} need(s) still open.")
    if hearing.adjournments_so_far >= 2:
        flags.append(f"{hearing.adjournments_so_far} adjournments already recorded on this matter.")
    return Readiness(
        hearing_id=hearing.id,
        hours_to_hearing=round(hours, 1),
        window=window,  # type: ignore[arg-type]
        overall=overall,
        checks=checks,
        blockers=blockers,
        unknown=unknown,
        flags=flags,
    )


def by_entity(checks: list[Check]) -> dict[str, State]:
    """The worst state per entity, for the entity strip on a hearing row."""
    out: dict[str, State] = {}
    for c in checks:
        cur = out.get(c.entity)
        if cur is None or SEVERITY[c.state] > SEVERITY[cur]:
            out[c.entity] = c.state
    return out


def entity_name(kind: str) -> str:
    return ENTITY_LABELS.get(kind, kind)
