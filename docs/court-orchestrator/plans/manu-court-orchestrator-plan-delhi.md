# Manu court-side orchestrator: plan for Delhi (v2)

Plan only. Nothing built or committed. Replaces the Lucknow/Saket choice in the first plan. Ashish's reason: Delhi has the most data available to build on now. Research is from public sources on 8 Dec 2026, no one contacted. Anything marked UNVERIFIED is a single weak source or my inference.

## Is Delhi really the most reachable? Mostly yes, with one limit

Delhi is ahead on three things the other states are not: police publish FIRs publicly, the district courts publish extra lists beyond the standard eCourts pages, and the Delhi High Court is actively pushing the criminal-data systems to talk to each other. The limit is the same as everywhere: police, prison, forensic and prosecution systems have no private access route. Delhi makes the court-side pilot easier to sell, it does not remove the need for a court sponsor.

## What is reachable in Delhi today

| Entity | Delhi data that exists | Reachable without permission | Needs agreement | Evidence |
|---|---|---|---|---|
| District courts (7 complexes: Tis Hazari, Rouse Avenue, Patiala House, Saket, Rohini, Dwarka, Karkardooma; list from a non-official source, UNVERIFIED) | Case status searchable by case number, **FIR number**, party, advocate, act, case type; daily cause list; monthly list of cases where electronic service of process took place | Yes, captcha-gated, no official API. Monthly e-service list is a published document | Bulk or API access: Delhi High Court / e-Committee | delhidistrictcourts.nic.in/casestatus ; newdelhi.dcourts.gov.in/cause-list-%e2%81%84-daily-board/ ; delhidistrictcourts.nic.in/viewdocuments/RWUxTjEvVmN0TXJPNHhDamVuSmRvVWRsR3F2NWVIcHpqcnFGQU4vdDNNMWx6c1BLend5ajlZVmJtTi84dEwvK0ZaL1JMNnhhUDZtR0Y0bmVUQmtMakVibG5YckxtUTU0anp1eThzcU81V289 |
| Delhi Police (FIR) | FIRs for all stations except "sensitive" are uploaded within 24 hours under a 2010 Delhi High Court order; public FIR search by district, station, year, FIR number, date range, name | Yes, no account (UNVERIFIED how many FIRs per search or terms of reuse) | CCTNS/ICJS feed, IO status, chargesheet status | cctns.delhipolice.gov.in/citizen/firSearch.htm ; delhipolice.gov.in/RTImanualFiles/Manual-14.pdf |
| Delhi Police (evidence) | eSakshya Management Guidelines 2025 notified by Delhi Home Dept (20 May 2025); IOs record search and seizure video; Delhi district courts circulated registration on eSakshya (North Delhi circular 1 Aug 2025) | Guidelines are public. Records are not | Evidence records: Delhi Police + NIC | gazettetracker.com/g/SG-DL-E-22052025-263290 ; northdelhi.dcourts.gov.in/document/circular-regarding-registration-on-esakshya-platform-a-digital-evidence-management-system-pdf-5mb/ |
| Process serving | Delhi government notified rules (Aug 2025) for e-delivery of summons and warrants via email or WhatsApp, with electronic summons delivery centres at police stations; Delhi district courts publish monthly lists of e-service | Published monthly list (names of respondents, UNVERIFIED how redacted). Live status: no | NSTEP / CIS process status | thehindu.com/news/cities/Delhi/delhi-government-notifies-rules-for-edelivery-of-summons-warrants/article69970807.ece |
| Prisons (Tihar, Mandoli, Rohini) | Remand extension by video conferencing in all jails on working days, physical production on Sundays and holidays until the Delhi HC Chief Justice directed VC on holidays too (Dec 2025). Delhi says 840 VC units installed, planning 100% VC court appearances (Jan 2026) and 840 more cubicles (Aug 2026 report) | Jail FAQ and aggregate stats. No inmate-level data | Production schedule, VC booking, release status: Delhi Prisons (DG Prisons) | cdnbbsr.s3waas.gov.in/s3ec0277ee3bc58ce560b86c2b59363281/uploads/2025/12/2025120678.pdf ; newindianexpress.com/cities/delhi/2026/Jan/27/infra-ready-for-inmates-court-presence-online-dg-prisons ; indianexpress.com/article/delhi/delhi-jails-tihar-mandoli-rohini-virtual-video-conferencing-court-hearings-10838598/ |
| Forensics (FSL Rohini) | e-reporting via e-Forensic 2.0 (ICJS) started 10 Feb 2025. Critical pendency down from 27,585 (June 2025) to 7,178 (31 July 2026) per the lab; POCSO and NDPS reports within 15 working days; 25 VC facilities for deposition | Press figures only. No per-case status found | Per-case status: FSL Delhi / NAPIX via Delhi Police | tribuneindia.com/news/delhi/delhi-forensic-lab-cuts-critical-case-pendency-by-72-in-year/ |
| Hospitals / medico-legal | MedLEaPR live in Delhi hospitals since May 2025 (CM launch, Health Dept orders, legacy-data entry litigated in Delhi HC) | Nothing | Delhi Health Dept + police | nic.gov.in/nic-whats-new (CM Delhi launch item) ; vmmc-sjh.mohfw.gov.in/forensic-medicine-and-toxicology ; research.lawsathi.in/delhi-high-court/2025/10527-2025-dr-subhash-vijayran-govt-nct-delhi-DLHC010480802025/ |
| Prosecution | Directorate of Prosecution, GNCTD | Website only | eProsecution under ICJS | prosecution.delhi.gov.in |
| Defence / legal aid | DSLSA and DLSAs, panel lawyer lists published, LSMS portal in use with training | Panel lists | Case-level legal aid data | dslsa.org/legal-aid-wing/panel-lawyers-3/ ; delhi.nalsa.gov.in/gallery/training-on-lsms-portal-on-07-12-2024/ |
| Delhi High Court | Online e-Inspection of digitised files (Jan 2023); platform for sharing trial court records with the High Court (Aug 2023) | Advocate/litigant e-inspection by login | Court-side integration | livelaw.in/news-updates/delhi-high-court-introduces-online-inspection-of-digitized-judicial-files-live-streaming-of-hearings-on-anvil-219833 ; lawbeat.in/news-updates/delhi-high-court-launches-digital-platform-sharing-trial-court-record-more-boost-digital-legal-ecosystem |

### The reason Delhi is a good sponsor jurisdiction

The Delhi High Court has been pressing exactly this problem. In Praveen Taneja v. State (Feb 2026) a Division Bench (Pratibha M. Singh, Madhu Jain JJ.) noted that missing criminal antecedents cause repeated adjournments in bail and sentence-suspension hearings, and told NCRB and NIC to report on integrating complaint cases and inmates' other pending cases into the NCRB portal. An earlier 2024 Delhi HC order asked NIC and the State Crime Records Bureau to sync ICJS with the police criminal database. That is a court already asking for what Manu would show. Sources: verdictum.in/court-updates/high-courts/delhi-high-court/2026dhc987db-praveen-taneja-v-state-of-nct-of-delhi-1606841 ; livelaw.in/high-court/delhi-high-court/delhi-high-court-criminal-case-data-icjs-nic-265271.

e-Committee's May 2026 newsletter shows Delhi with ICJS implemented and VC use for a large share of listed cases, but I could not read the table cleanly (UNVERIFIED which columns are which). Source: cdnbbsr.s3waas.gov.in/s388ef51f0bf911e452e8dbb1d807a81ab/uploads/2026/08/202608171689027060.pdf.

## What could be built first from Delhi data (no permission needed)

Within the "plan only" limit, these are candidates for Phase 2, not a build order yet:

1. **Case-to-FIR link.** Delhi district court case status can be searched by FIR number, and the Delhi Police public FIR search takes the same number. Manu can join the court side (hearing history, orders) to the police side (FIR filed, sections) for non-sensitive FIRs. This is the first real "two entities in one case" view with public data. UNVERIFIED: how reliably the FIR number appears on both sides, and the terms of use of both sites.
2. **Listing and adjournment pattern per court hall.** From cause lists and order history Manu can show how often a date is lost and the stated reason. Facts are on the public record; no entity data needed.
3. **Process-service signal.** The monthly e-service lists and order text ("summons not served", "report awaited") give a thin process-serving feed. Live NSTEP status stays out of reach.
4. **Custody and remand clock from orders.** VC remand extension is now routine in Delhi. Order dates plus s.187 periods give a remand clock with working shown, once the section is verified.
5. **Entity event entry by court staff** for what the public data cannot give: FSL report received, jail production confirmed, witness available. This is the manual-first layer from the first plan.

What stays out of reach even in Delhi: inmate-level Tihar data, per-case FSL status, MedLEaPR report status, eProsecution and CCTNS case diary.

## Phase 0 for Delhi (2 to 3 weeks, no build, no outreach unless Ashish approves)

1. **Clock verification.** Read BNSS ss. 187, 230, 232, 251, 392 and the deemed-sanction rule from the Gazette text. Record each period with section text. Only s.230 (14 days) is verified so far.
2. **Public-data reliability test.** Pick 20 Delhi criminal cases already known from public orders and check, by hand, whether FIR search, case status, and cause list agree, and what gaps there are. This is a manual read of public pages, like any user. No automated scraping, no captcha-solving.
3. **Terms and legality.** Read the terms of use on the Delhi district courts site, eCourts services and the Delhi Police FIR page. Get a lawyer's view on DPDP Act use of accused names and on automated access (UNVERIFIED; this is the main legal risk).
4. **Court calendar.** Choose the pilot complex and hall. Saket is the existing demo court (and the JudgeDesk pilot context in the Manu docs). Pick by how many criminal courts sit there and how the cause list is published, not by assumption. UNVERIFIED which Delhi complex is best.
5. **Sponsor map.** Identify, from public sources only, the people who could sponsor a read-only pilot: Principal District and Sessions Judge of the chosen district, the Delhi District Courts IT cell / Delhi High Court computer committee. Draft nothing to send. Any contact goes to Ashish first for recipient and words.
6. **Interviews list.** Names (from Ashish's network) of 3 to 5 people who run a Delhi criminal court day: a court master or reader, a public prosecutor, a jail production officer, a process-serving clerk, a defence lawyer who practises at Saket or Patiala House. Ashish decides who to approach.
7. **Confirm Delhi Police jurisdiction.** My understanding is that Delhi Police reports to the Union Home Ministry while jails and prosecution are Delhi Government. UNVERIFIED here; it matters because police data then sits with MHA, not GNCTD.

Exit: a chosen hall, verified clocks, a written result of the 20-case reliability test, a sponsor list, and a go/no-go on the Phase 1 proposal.

## Revised phases (compact)

- **Phase 1** Pilot proposal to the Delhi sponsor: read-only, one hall, court staff enter events, written terms. Needs Ashish's approval of recipient and words.
- **Phase 2** Manual-first pilot, 6 to 8 weeks: case-to-FIR view from public data, listing and adjournment pattern, remand clock from orders, event entry by court staff, weekly review of flagged vs failed dates.
- **Phase 3** Connectors in order: court records, manual events, court-side NSTEP / Nyaya Shruti / CIS for the pilot court, then entity feeds (Delhi Police, Delhi Prisons, FSL, Health) only if the Delhi HC asks for them. The HC's own Praveen Taneja direction is the natural opening.
- **Phase 4** More halls and complexes.

## Delhi-specific risks

| Risk | Note |
|---|---|
| Public FIR data contains names of accused and victims | Do not store victim identities; sensitive FIRs are withheld by Delhi Police already; masking rule applies |
| Public sites block automated use | Treat as manual or sponsor-supplied until terms are read. No captcha bypass |
| Police sit under the Union government, jails and prosecution under Delhi Government (UNVERIFIED) | Two government counterparts for a full feed, which slows entity feeds |
| Delhi's own systems change fast (e-Forensic 2.0, MedLEaPR, e-delivery rules since 2025) | Re-check each source before design; some press figures are the lab's or ministry's own |
| Delhi High Court may prefer its own tools | Pilot must be framed as a read-only view for the court, not a competing system |

## Decisions for Ashish

1. OK to start Phase 0 for Delhi now (manual reading and verification, no outreach).
2. Which Delhi district to start in: Saket (existing demo) or another complex.
3. Who to approach for the interviews, and whether I may draft the first message to the sponsor for your approval later.
4. Whether I should read BNSS sections and the three sites' terms first. I recommend yes.
