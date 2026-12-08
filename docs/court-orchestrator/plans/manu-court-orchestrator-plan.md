# Manu court-side orchestrator: plan

Plan only. No code, no commits. Draft PR #6 stays as it is (draft, unmerged) as a reference mock. Basis: the 30-page court orchestration report, the data-reachability research (`manu-data-reachability.md`), and Manu's current code and rules.

## Goal

Manu becomes the court's view of a criminal case: every entity the case depends on, what each has reported, and what will stop the next hearing. The court uses it to keep proceedings moving. The advocate view stays as one entity view.

## What we know about access (short)

- The court is the only party above police, prison, prosecution, forensics and hospitals. Those answer to state Home, Health and Prison departments, not to the court.
- No private onboarding route was found for CCTNS, ePrisons inmate data, eProsecution, MedLEaPR, NSTEP or the forensic status API. MHA said in 2021 private firms cannot get CCTNS access, even if they pay.
- Public eCourts data is readable but captcha-gated, with no official API. Official NJDG APIs go to government bodies.
- Unverified: any High Court sandbox for third-party tools; whether NAPIX or ICJS accept non-government applicants; Uttar Pradesh specifics.

So the plan is built around getting a court sponsor first. Software comes after.

## Phase 0: decide and verify (2 to 3 weeks, no build)

1. Pick the pilot jurisdiction. Options: Delhi Saket (matches the demo court, closest to the existing JudgeDesk pilot idea) or Lucknow bench / a Lucknow district court (Ashish's home ground, UP has the worst prison occupancy per the report, but UP's ICJS and CCTNS state is unchecked). Recommendation: confirm UP's ICJS integration status first, then choose. This is Ashish's call.
2. Read the BNSS sections behind every clock (ss. 187, 230, 232, 251, 392, deemed sanction, adjournment rule) and record verified periods with section text. Only s.230 is verified today.
3. Find the sponsor and the route: the District and Sessions Judge, the High Court Technology Office / Digital Courts Technology Office, and the e-Committee nodal officer. Use public notices and contacts only. Send nothing without Ashish's approval of the recipient and the words.
4. Talk to 3 to 5 people who run a criminal court day (court master or reader, a judge, a public prosecutor, a jail production officer, a process-serving clerk). Goal: which dates collapse most often at that court, and what each person already looks at to find out. This decides what the first screen shows.
5. Legal check: DPDP Act, court-record use, sexual-offence and POCSO masking, what an advocate-founded product may hold about accused persons. Get a lawyer's view before any real data goes in.

Exit: a named pilot court, a named sponsor willing to meet, verified clocks, a ranked list of the real causes of lost dates at that court.

## Phase 1: pilot proposal (about 2 weeks)

- One-page ask to the sponsor: Manu shows the judge and the court master, for each listed date, what each entity has reported, in read-only mode, for one court hall. No filing, no contact with parties, no decisions.
- What the court gives: a way to see its own case data for that hall (read access through the court's own login or an export), or staff time to enter events.
- What we give: the view, a weekly note of what blocked dates and why, and the data stays under the court's control.
- Agree the privacy, hosting and retention terms in writing before any data moves.

Exit: written yes or no from the sponsor, with terms.

## Phase 2: manual-first pilot on one hall (6 to 8 weeks after a yes)

Build, in this order. Each step is small and has a pass test.

1. Real case set: one hall's cause list for the next 5 days, from what the court already publishes or exports. Not captcha scraping. Test: every hearing matches the court's own list.
2. Event entry: a very short form for court staff to log what an entity reported ("summons returned unserved", "VC slot booked", "FSL report delayed"), with who entered it and when. Test: a clerk logs five events in under two minutes.
3. Readiness view per hearing with the rule that no word is never ready, and the plain statement of who a person could ask. The mock in PR #6 is the starting shape; its demo data is thrown away.
4. Verified clocks only (s.230 now, others as Phase 0 clears them), each with the working shown.
5. Weekly review with the sponsor: list of dates that went ahead, dates that failed, and whether Manu had flagged it beforehand. Measure that, not the volume of screens.

Who enters events in the pilot (Ashish's decision): recommended default is court staff first. They already hear from entities by phone, letter and portal, they are inside the court's authority, and it avoids entities needing logins. Entity officers and advocates come later with the basis label already in the model (feed, entity officer, clerk, advocate, order).

Exit: after 6 to 8 weeks, a number: of dates Manu flagged at T-72h, how many really failed, and how many failures it missed.

## Phase 3: connectors, in order of how reachable they are

| Order | Source | Route | When |
|---|---|---|---|
| 1 | Court's own records: orders, listing history, adjournment reasons, directions to other entities | Court export or sponsor-approved access | Phase 2 |
| 2 | Manual and imported events | Clerk form, advocate upload, order reading (Manu already reads orders) | Phase 2 |
| 3 | Court-side systems: NSTEP process status, Nyaya Shruti VC schedule, CIS case history | High Court agreement for the pilot court | After the pilot shows value |
| 4 | Public pages: FIR search where a state publishes, NALSA application tracking, NPIP statistics | Public, per-site terms to check | As needed, low weight |
| 5 | Police, prison, forensic, prosecution, medico-legal feeds | Home / Prison / Health departments through NCRB and NIC, requested by the court, not by us | Only if a High Court asks for it |

We do not scrape captcha-gated portals for the pilot. Not building anything against a route we cannot defend.

## Phase 4: beyond one hall

Expand to the whole court, then a second court, only after Phase 2's number is good. Start the conversation with the High Court Technology Office about APIs, the report's Layer 1 and 2 ideas (canonical case key, signed events), and the data-sharing terms. This is a multi-month government process and is outside Manu's control. The product must not depend on it.

## Risks

| Risk | What it does | Mitigation |
|---|---|---|
| No sponsor says yes | No data, no pilot | Keep the advocate product useful on its own; Phase 0 interviews decide whether to keep going |
| A false "ready" | Court relies on it, date still fails | No word is never ready; show basis and age on every status; measure misses in the pilot |
| Privacy breach (accused, victim, POCSO identities) | Legal and trust damage | Masking before any shared view; court-controlled hosting; lawyer review in Phase 0 |
| Manu seen as watching or judging the police, prison or prosecution | Entities resist, court sponsor withdraws | Show facts and who to ask. No scores for entities. No outcome advice. Court owns the data |
| Wrong statutory period shown | Wrong urgency | Verify each section before showing; unchecked clocks hidden or flagged |
| Staff will not type events | Stale data | Keep entry to a few taps; start with one hall; measure entry time |
| State differences (police, prisons are State subjects) | Works in one state, not another | Pilot in one state; do not promise national |
| Over-scoping (ten entities, five layers from the report) | Never ships | The report's design is for government infrastructure. Take only readiness, clocks and the case key |
| Seen as selling to government | Procurement cycles, conflicts of interest | Pilot is free and read-only; check any rule about an advocate's product inside a court's workflow |

## Decisions needed from Ashish

1. Pilot jurisdiction: Saket or Lucknow/UP, after the UP ICJS check.
2. Who enters events in the pilot: court staff (recommended), entity officers, or advocates.
3. Approval before any outreach to a court or High Court office: the recipient and the words.
4. Whether to keep PR #6 as a reference, close it, or hold it until Phase 2.
5. Whether to start Phase 0 now: clock verification and the interview list can start without contacting anyone.
