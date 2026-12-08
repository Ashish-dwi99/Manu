"""The court-side model: entities around a case, the events they emit, and what a hearing needs.

Manu's case record (`case_state`) is what the court itself says. This layer adds what the
*other* entities around the case are doing, as dated events with a stated basis. Nothing
here contacts anyone. A status is only as good as its basis, and no news is never green.
"""

from __future__ import annotations

from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field

from manu.case_state.models import SourceRef

EntityKind = Literal[
    "registry",  # the court's own registry, CIS, cause list, copying
    "process_service",  # summons and warrants: bailiff, NSTEP, police process cell
    "police",  # IO, SHO, escort guard, chargesheet
    "forensic",  # FSL, eForensics
    "prison",  # jail production, Nyaya Shruti VC bay, release
    "prosecution",  # public prosecutor
    "medical",  # hospital, medico-legal reports
    "defence",  # counsel, legal aid
    "custodian",  # sanctioning authority, surety verifier, telecom or bank nodal officer
    "witness",
]

ENTITY_LABELS: dict[str, str] = {
    "registry": "Court registry",
    "process_service": "Process serving",
    "police": "Police",
    "forensic": "Forensic lab",
    "prison": "Prison",
    "prosecution": "Prosecution",
    "medical": "Hospital",
    "defence": "Defence",
    "custodian": "Sanction, surety, records",
    "witness": "Witnesses",
}

# Where a status came from. Ordered roughly from most to least direct.
Basis = Literal["feed", "entity_user", "clerk", "advocate", "order", "none"]

BASIS_LABELS: dict[str, str] = {
    "feed": "Live feed from the entity's system",
    "entity_user": "Entered by the entity's own officer",
    "clerk": "Entered by court staff",
    "advocate": "Reported by an advocate",
    "order": "Read from a court order",
    "none": "Nothing reported",
}

# Per state: ready (confirmed), waiting (not yet due), at_risk (due soon, not confirmed),
# blocked (reported failed), unknown (due, and nobody has said anything).
State = Literal["ready", "waiting", "at_risk", "blocked", "unknown"]
SEVERITY: dict[str, int] = {"ready": 0, "waiting": 1, "unknown": 2, "at_risk": 3, "blocked": 4}

EventType = Literal[
    "SUMMONS_ISSUED",
    "SUMMONS_SERVED",
    "SUMMONS_UNSERVED",
    "PRODUCTION_REQUESTED",
    "PRODUCTION_CONFIRMED",
    "PRODUCTION_FAILED",
    "FSL_REPORT_REQUISITIONED",
    "FSL_REPORT_RECEIVED",
    "FSL_REPORT_DELAYED",
    "WITNESS_SUMMONED",
    "WITNESS_CONFIRMED",
    "WITNESS_UNAVAILABLE",
    "COUNSEL_CONFIRMED",
    "COUNSEL_UNAVAILABLE",
    "PROSECUTOR_READY",
    "PROSECUTOR_NOT_READY",
    "S63_CERT_REQUESTED",
    "S63_CERT_FILED",
    "S63_CERT_MISSING",
    "DOCS_SUPPLIED",
    "MLR_REQUESTED",
    "MLR_RECEIVED",
    "MLR_MISSING",
]


class EntityEvent(BaseModel):
    """One dated thing an entity did (or failed to do) on a case."""

    id: str
    case_id: str
    entity: EntityKind
    type: EventType
    subject: str = ""
    """Who or what it is about: 'accused', 'PW-3 Dr. Mehta', 'FSL ballistics'."""
    at: datetime
    basis: Basis
    summary: str
    source: SourceRef | None = None


class Need(BaseModel):
    """Something a hearing cannot do without. `code` names a `NeedSpec` in `readiness`."""

    code: str
    subject: str = ""


class Hearing(BaseModel):
    id: str
    case_id: str
    cnr: str
    title: str
    court: str
    hall: str = ""
    item_no: int | None = None
    at: datetime
    purpose: str
    stage: str = ""
    in_custody: bool = False
    needs: list[Need] = Field(default_factory=list)
    adjournments_so_far: int = 0


class Check(BaseModel):
    """One need, judged against the events on file."""

    code: str
    subject: str
    entity: EntityKind
    label: str
    state: State
    basis: Basis
    detail: str
    as_of: datetime | None = None
    ask: str = ""
    """Who a person could ask. Display only: Manu never contacts anyone."""
    event_id: str | None = None


class Readiness(BaseModel):
    hearing_id: str
    hours_to_hearing: float
    window: Literal["open", "t72", "t24", "past"]
    overall: State
    checks: list[Check]
    blockers: int
    unknown: int
    flags: list[str] = Field(default_factory=list)
    """Plain statements about the clock: 'T-72h passed with 2 checks open'. Never advice on outcome."""
