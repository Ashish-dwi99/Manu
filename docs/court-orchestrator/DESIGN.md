# Manu as the court-side orchestrator

Status: draft design plus a mock. Fictional data only. Nothing here contacts a real entity.
Direction from Ashish (8 Dec 2026): Manu should see every entity involved in a case and what is happening in each, so a court can see what will block the next hearing and keep proceedings moving.

## What changes

Until now Manu was the advocate's case diary. The court-side seat is a second view over the same record, not a second product:

| | Advocate view (today) | Court view (this draft) |
|---|---|---|
| Question | Which of my cases need action? | Can each listed date go ahead, and if not, who is holding it up? |
| Unit | A case | A hearing, and the entities it depends on |
| Source of truth | The court record plus what the advocate adds | The court record plus what each entity reports |
| Output | Next steps with owners | Readiness per hearing, blockers by entity, statutory clocks |

The advocate view stays. In the court model the defence is one entity among ten, and "counsel unavailable" is one kind of event.

## Entities

Ten kinds, from the research report's ecosystem map (section 3): court registry, process serving, police, forensic lab, prison, prosecution, hospital, defence and legal aid, custodians (sanction, surety, bank and telecom records), witnesses. Each has: what it owes a hearing, who a person could ask, and how its status reaches Manu.

## Event model

An entity does not "have a status". It emits dated events, and a status is judged from the latest event on a need.

```
EntityEvent { id, case_id, entity, type, subject, at, basis, summary, source }
Need        { code, subject }                 e.g. SERVICE for "PW-3 Dr. Mehta"
Hearing     { id, case_id, cnr, at, purpose, in_custody, needs[] }
Check       { need, entity, state, basis, detail, as_of, ask }
Readiness   { overall, checks[], window, flags[] }
```

Event types (draft): SUMMONS_ISSUED / SERVED / UNSERVED, PRODUCTION_REQUESTED / CONFIRMED / FAILED, FSL_REPORT_REQUISITIONED / RECEIVED / DELAYED, WITNESS_SUMMONED / CONFIRMED / UNAVAILABLE, COUNSEL_CONFIRMED / UNAVAILABLE, PROSECUTOR_READY / NOT_READY, S63_CERT_REQUESTED / FILED / MISSING, DOCS_SUPPLIED, MLR_REQUESTED / RECEIVED / MISSING. The research report names a similar list (FIR_REGISTERED, ARREST_LOGGED, CHARGESHEET_FILED, BAIL_GRANTED); those are case-stage events and stay in the existing `case_state`.

**Basis** says how the event reached Manu: `feed` (the entity's system), `entity_user` (the entity's own officer typed it), `clerk` (court staff), `advocate`, `order` (read from a court order), `none`. The UI shows the basis on every row. A live feed and an advocate's message are not the same strength.

## Readiness gate (the T-72h rule)

For each hearing, judge each need from the latest event on or before the hearing:

| Latest event | Inside 72h | Outside 72h |
|---|---|---|
| Positive (served, confirmed, filed) | ready | ready |
| Negative (unserved, failed, delayed) | blocked | blocked |
| Issued or requested, not confirmed | at risk | waiting |
| Nothing | **no word** (never ready) | waiting |

Overall state is the worst need. Flags are plain statements ("inside 24 hours with 2 needs still open", "2 adjournments already recorded"). They carry no advice on outcome, and Manu never lists, adjourns, or contacts anyone (`FORBIDDEN_ACTIONS` in the runtime still applies).

Code: `src/manu/orchestrator/readiness.py`. Tests: `tests/test_orchestrator.py`.

## Statutory clocks

`clocks.py` computes a due date from a start event and shows the working. Each period carries `verified`. Only BNSS s.230 (14 days) was checked against section text in this pass. The others (s.232 90 days, s.251 60 days, deemed sanction 120 days, s.392 30 days) come from the research report and are shown with "period not yet checked against the section". Do not rely on them until someone reads the sections.

## Data access: how entities get in

See `DATA-ACCESS.md`. In short: no private onboarding route exists for police, forensic, prison, prosecution or medico-legal systems. The adapter ladder, in order of how soon each is possible:

1. **Manual and imported (now).** Court clerk, advocate or entity officer enters or imports an event. Basis says which.
2. **Court-held data (needs a court sponsor).** CIS case history, NSTEP process status, Nyaya Shruti VC schedule, ePrisons look-up through the court's own login. A High Court or District Judge agrees a pilot; Manu reads what the court already sees.
3. **Entity feeds (needs a government agreement).** ICJS / NAPIX APIs for police, forensic and prison data. Only through the Home Department / NCRB, and only after a court asks for it.

Each adapter returns `EntityEvent`s with a `SourceRef`. `readiness` and the UI do not change as adapters are added. The mock (`mock.py`) is the first adapter and every event it emits is marked `connector="mock"`.

## Trust rules carried over from Manu

- Every fact has a source. Mock events say so.
- No guessed value feeds a calculation. Unknown stays unknown.
- No recommendation on outcome. Manu shows facts, clocks and who a person could ask.
- Privacy: sexual-offence, POCSO and protected-witness identities are masked outside the judge, prosecutor and defence. The mock has none of these. A real build needs masking at ingestion before any shared view (see the report's Layer 4).
- DPDP Act: take advice before holding accused names in bulk. Store what the court or an advocate hands over, do not harvest.

## What is in this draft PR

- `src/manu/orchestrator/` model, gate, clocks, mock, overview
- `GET /api/court/overview` (demo data, labelled)
- `apps/web` Court view at `#/court`
- `tests/test_orchestrator.py` (11 tests; full suite passes)
- These docs and a screenshot

![Court view](court-view.png)

## Open decisions for Ashish

1. Pilot sponsor: which court or High Court to approach first (Delhi Saket is the existing demo court; Lucknow or Allahabad HC if Uttar Pradesh is the target).
2. Who enters events in the pilot: court clerk, each entity's officer, or advocates?
3. Whether district court staff should see advocate-reported events, or only entity and clerk events.
4. Read the BNSS sections behind the unverified clocks before they are shown to anyone.
