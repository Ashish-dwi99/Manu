from datetime import date, datetime, timedelta

from fastapi.testclient import TestClient

from manu.api import create_app
from manu.case_state.store import CaseStore
from manu.connectors import ConnectorLadder
from manu.orchestrator import clocks, mock
from manu.orchestrator.model import EntityEvent, Hearing, Need
from manu.orchestrator.readiness import evaluate

TODAY = date(2026, 9, 24)


def _hearing(hours: float, now: datetime, needs):
    return Hearing(id="h", case_id="c", cnr="X", title="t", court="c", at=now + timedelta(hours=hours), purpose="p", needs=needs)


def _ev(typ, entity, now, subject="", hours=-5, basis="clerk"):
    return EntityEvent(id=typ, case_id="c", entity=entity, type=typ, subject=subject, at=now + timedelta(hours=hours), basis=basis, summary=typ)


def test_no_news_inside_72h_is_unknown_never_ready():
    now = datetime(2026, 9, 24, 10)
    r = evaluate(_hearing(48, now, [Need(code="PROSECUTOR")]), [], now)
    assert r.checks[0].state == "unknown" and r.overall == "unknown" and r.window == "t72"
    assert r.flags and "72 hours" in r.flags[0]


def test_no_news_outside_72h_is_just_waiting():
    now = datetime(2026, 9, 24, 10)
    r = evaluate(_hearing(120, now, [Need(code="PROSECUTOR")]), [], now)
    assert r.checks[0].state == "waiting" and r.window == "open" and not r.flags


def test_latest_event_wins_and_negative_blocks():
    now = datetime(2026, 9, 24, 10)
    events = [_ev("SUMMONS_SERVED", "process_service", now, "w", hours=-100), _ev("SUMMONS_UNSERVED", "process_service", now, "w", hours=-10)]
    r = evaluate(_hearing(30, now, [Need(code="SERVICE", subject="w")]), events, now)
    assert r.checks[0].state == "blocked" and r.blockers == 1


def test_issued_only_is_at_risk_inside_window():
    now = datetime(2026, 9, 24, 10)
    events = [_ev("SUMMONS_ISSUED", "process_service", now, "w", hours=-100)]
    assert evaluate(_hearing(30, now, [Need(code="SERVICE", subject="w")]), events, now).checks[0].state == "at_risk"
    assert evaluate(_hearing(200, now, [Need(code="SERVICE", subject="w")]), events, now).checks[0].state == "waiting"


def test_events_for_other_subjects_or_cases_do_not_count():
    now = datetime(2026, 9, 24, 10)
    events = [_ev("SUMMONS_SERVED", "process_service", now, "someone else")]
    assert evaluate(_hearing(30, now, [Need(code="SERVICE", subject="w")]), events, now).checks[0].state == "unknown"


def test_events_after_the_hearing_are_ignored():
    now = datetime(2026, 9, 24, 10)
    events = [_ev("PROSECUTOR_READY", "prosecution", now, hours=40)]
    assert evaluate(_hearing(30, now, [Need(code="PROSECUTOR")]), events, now).checks[0].state == "unknown"


def test_all_confirmed_is_ready():
    now = datetime(2026, 9, 24, 10)
    events = [_ev("PROSECUTOR_READY", "prosecution", now), _ev("COUNSEL_CONFIRMED", "defence", now)]
    r = evaluate(_hearing(30, now, [Need(code="PROSECUTOR"), Need(code="COUNSEL")]), events, now)
    assert r.overall == "ready" and r.blockers == 0


def test_clock_working_and_verified_flag():
    c = clocks.run("DOCS_14", date(2026, 9, 1), date(2026, 9, 12))
    assert c["due"] == "2026-09-15" and c["state"] == "due_soon" and c["verified"] is True
    assert clocks.run("COMMIT_90", date(2026, 1, 1), date(2026, 9, 1))["state"] == "overdue"
    assert clocks.run("COMMIT_90", date(2026, 1, 1), date(2026, 9, 1))["verified"] is False


def test_mock_court_endpoint_is_labelled_demo_and_every_status_has_a_basis():
    client = TestClient(create_app(CaseStore(), ConnectorLadder([])))
    body = client.get("/api/court/overview", params={"on": TODAY.isoformat()}).json()
    assert body["mock"] is True and "Demo" in body["note"]
    assert len(body["hearings"]) == 5
    states = {h["hearing"]["title"]: h["readiness"]["overall"] for h in body["hearings"]}
    assert states["State v. Ritu Sharma"] == "blocked"
    assert states["State v. Aamir Khan"] == "at_risk"  # MLR requested, hearing today, nothing back
    for h in body["hearings"]:
        for c in h["readiness"]["checks"]:
            assert c["basis"] in body["basis_labels"]
    assert all(e["source"]["connector"] == "mock" for h in body["hearings"] for e in h["events"])


def test_mock_builds_for_any_date():
    now, hearings, events = mock.build(date(2027, 1, 1))
    assert hearings and events and now.tzinfo is not None
