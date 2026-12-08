"""Fictional court data for the court dashboard. Nothing here is a real case or a real feed.

Every event is tagged `connector="mock"`. Replace this module with real adapters (see
docs/court-orchestrator/DESIGN.md) without changing `readiness` or the API shape.
"""

from __future__ import annotations

from datetime import date, datetime, time, timedelta
from zoneinfo import ZoneInfo

from manu.case_state.models import SourceRef
from manu.orchestrator.model import EntityEvent, Hearing, Need

IST = ZoneInfo("Asia/Kolkata")
COURT = "Court of ASJ-03, South District, Saket (demo)"


def _ref(note: str) -> SourceRef:
    return SourceRef(kind="human", connector="mock", quote=note, verification="unverified")


def build(today: date) -> tuple[datetime, list[Hearing], list[EntityEvent]]:
    now = datetime.combine(today, time(10, 0), IST)

    def at(days: int, hh: int, mm: int = 0) -> datetime:
        return datetime.combine(today + timedelta(days=days), time(hh, mm), IST)

    hearings = [
        Hearing(id="h1", case_id="mock-1", cnr="DLSE010001232024", title="State v. Aamir Khan", court=COURT, hall="Hall 3", item_no=4,
                at=at(0, 14, 30), purpose="Arguments on bail", stage="bail", in_custody=True,
                needs=[Need(code="PRODUCTION", subject="accused"), Need(code="PROSECUTOR"), Need(code="COUNSEL"), Need(code="MLR", subject="MLC 4411")]),
        Hearing(id="h2", case_id="mock-2", cnr="DLSE010003212025", title="State v. Ritu Sharma", court=COURT, hall="Hall 3", item_no=7,
                at=at(1, 11, 0), purpose="Prosecution evidence, PW-3", stage="trial", in_custody=False, adjournments_so_far=2,
                needs=[Need(code="WITNESS", subject="PW-3 Dr. Mehta"), Need(code="SERVICE", subject="PW-3 Dr. Mehta"), Need(code="EVIDENCE_CERT", subject="CCTV extract"), Need(code="PROSECUTOR"), Need(code="COUNSEL")]),
        Hearing(id="h3", case_id="mock-3", cnr="DLSE010004562023", title="State v. Imran & Anr.", court=COURT, hall="Hall 3", item_no=2,
                at=at(2, 10, 30), purpose="Report of FSL awaited", stage="investigation", in_custody=True,
                needs=[Need(code="FSL_REPORT", subject="ballistics"), Need(code="PRODUCTION", subject="Imran"), Need(code="PRODUCTION", subject="co-accused"), Need(code="PROSECUTOR")]),
        Hearing(id="h4", case_id="mock-4", cnr="DLSE010007892026", title="State v. Deepak", court=COURT, hall="Hall 3", item_no=9,
                at=at(2, 15, 0), purpose="Charge", stage="pre-trial", in_custody=False,
                needs=[Need(code="DOCS", subject="accused"), Need(code="SERVICE", subject="accused"), Need(code="COUNSEL"), Need(code="PROSECUTOR")]),
        Hearing(id="h5", case_id="mock-5", cnr="DLSE030005552023", title="State v. Farah Ali", court=COURT, hall="Hall 3", item_no=12,
                at=at(4, 11, 30), purpose="Defence evidence", stage="trial", in_custody=False,
                needs=[Need(code="WITNESS", subject="DW-1"), Need(code="COUNSEL"), Need(code="PROSECUTOR")]),
    ]

    def ev(i: str, case: str, entity: str, typ: str, subj: str, when: datetime, basis: str, summary: str) -> EntityEvent:
        return EntityEvent(id=i, case_id=case, entity=entity, type=typ, subject=subj, at=when, basis=basis,  # type: ignore[arg-type]
                           summary=summary, source=_ref(summary))

    events = [
        # h1: today 14:30. Production confirmed, MLR missing, prosecutor not yet heard from.
        ev("e1", "mock-1", "prison", "PRODUCTION_CONFIRMED", "accused", now - timedelta(hours=3), "feed", "VC bay 2 booked at 14:30; jail confirmed."),
        ev("e2", "mock-1", "defence", "COUNSEL_CONFIRMED", "", now - timedelta(days=1), "advocate", "Counsel on record confirmed appearance."),
        ev("e3", "mock-1", "medical", "MLR_REQUESTED", "MLC 4411", now - timedelta(days=9), "order", "Court directed hospital to send MLR (order of earlier date)."),
        # h2: tomorrow. Witness summons returned unserved twice.
        ev("e4", "mock-2", "process_service", "SUMMONS_ISSUED", "PW-3 Dr. Mehta", now - timedelta(days=12), "clerk", "Summons issued to PW-3 through hospital."),
        ev("e5", "mock-2", "process_service", "SUMMONS_UNSERVED", "PW-3 Dr. Mehta", now - timedelta(days=2), "entity_user", "Returned unserved: doctor transferred out of district."),
        ev("e6", "mock-2", "custodian", "S63_CERT_REQUESTED", "CCTV extract", now - timedelta(days=20), "order", "Prosecution to file s.63 certificate for CCTV extract."),
        ev("e7", "mock-2", "defence", "COUNSEL_CONFIRMED", "", now - timedelta(hours=20), "advocate", "Counsel confirmed."),
        # h3: day after tomorrow. FSL report delayed. One accused's production not booked.
        ev("e8", "mock-3", "forensic", "FSL_REPORT_REQUISITIONED", "ballistics", now - timedelta(days=60), "order", "Report requisitioned from RFSL by order."),
        ev("e9", "mock-3", "forensic", "FSL_REPORT_DELAYED", "ballistics", now - timedelta(days=1), "entity_user", "RFSL: examination pending, no date given."),
        ev("e10", "mock-3", "prison", "PRODUCTION_CONFIRMED", "Imran", now - timedelta(hours=6), "feed", "Escort roster confirmed."),
        ev("e11", "mock-3", "prosecution", "PROSECUTOR_READY", "", now - timedelta(hours=30), "entity_user", "APP confirms readiness."),
        # h4: day after tomorrow. Docs supplied, summons issued not confirmed.
        ev("e12", "mock-4", "registry", "DOCS_SUPPLIED", "accused", now - timedelta(days=18), "clerk", "Copy of chargesheet supplied to accused."),
        ev("e13", "mock-4", "process_service", "SUMMONS_ISSUED", "accused", now - timedelta(days=5), "clerk", "Summons issued by email and bailiff."),
        # h5: four days out, nothing due yet.
        ev("e14", "mock-5", "witness", "WITNESS_SUMMONED", "DW-1", now - timedelta(days=3), "advocate", "Defence says DW-1 will attend voluntarily."),
    ]
    return now, hearings, events
