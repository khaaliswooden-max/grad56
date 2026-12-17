# R56 benchmark: method v0

R56 is GRAD's open benchmark of how vendors perform in the rural communities they serve: broadband providers, electric utilities, hospitals and their vendors, and large-project developers. The method, code and public scores are open. Anyone can recompute a public score from the public files listed in `sources.yaml`.

Version 0, December 2026. Draft until method v1 is published with Rural Ontology schema v1 (target 2027-03-31).

## Three layers, one time axis

| Layer | Question | Scored? |
| --- | --- | --- |
| Context | Who is served? | No. It sets each county's peer cohort |
| Performance | What was delivered? | Percentile in cohort, plus trend |
| Commitment | What was promised, and was it kept? | Share of due promises kept on time |

Time: past values are backfilled to the earliest comparable public release; present values update annually, or quarterly where the source allows; the future is scored through the Commitment Ledger, and through recorded forecasts, once their dates arrive.

## Peer cohorts

A county is compared only with counties like it. Cohort = USDA ERS Rural-Urban Continuum Code 2023 (codes 1-9) x Census region. R56 treats RUCC 4-9 (nonmetro) as rural. Metro cohorts are computed as a reference.

Utilities are compared with peer utilities: same ownership type (cooperative, municipal, investor-owned, and so on) and the same customer-count band.

## Metric admission tests

A metric enters R56 only if all six hold:

1. The vendor controls it.
2. It comes from a public file, or from a vendor submission that can be audited.
3. It resolves to a county.
4. It is comparable year over year.
5. It is hard to game.
6. A resident would feel it.

## Evidence tiers

Every value carries its source id, retrieval date and a tier, following the Rural Ontology provenance rule:

- **verified**: computed directly from a public file;
- **reported**: submitted by a vendor, with documentation;
- **estimated**: modeled, for example a utility value allocated to a county.

## Scores

- **Percentile in cohort** (0-100, 100 = best): rank among non-suppressed counties in the same cohort and period, direction set per metric (lower latency and fewer outage minutes are better). A county in a region cohort of fewer than 15 counties (Puerto Rico, the Island Areas, some Northeast codes) is ranked against every county nationwide with the same RUCC code; its cohort label ends in `-US`.
- **1-year change**: against the same quarter or year one year earlier.
- **Change since base**: against the same quarter or year of the first year on record.
- **No composite score** in v0. A composite hides trade-offs and invites method disputes before the benchmark has a track record. A grade may come after two full cycles.

## Small numbers

A county-period below the minimum sample (100 speed tests for broadband) is published as suppressed, with no values and no rank.

## v0 metrics

| Sector | Metric | Source | Tier | Status |
| --- | --- | --- | --- | --- |
| Broadband | Measured mean download, upload, latency; share of tests at 100/20 Mbps or better (all providers combined) | Ookla open data, fixed tiles, quarterly since 2019 Q1 | verified | Built |
| Electric | SAIDI and SAIFI with and without major event days, by utility, ranked against peer utilities | EIA-861, 2019-2025 | verified (utility), listed by county | Built |
| Broadband | Locations served at 100/20 by provider | FCC Broadband Data Collection | verified | Built (phase 2) |
| Health | Hospital star rating, percentile within type, star history since 2019 | CMS Care Compare and its archive | verified | Built (phases 2-3) |
| Health | Service lines kept vs closed; operating margin trend | CMS Provider of Services; CMS cost reports | verified | Not started |
| Large projects | Jobs and taxable value promised vs delivered | Texas Comptroller JETI and Chapter 313 reports | reported | Built (Chapter 313 phase 2, JETI phase 3) |

## Independence rules

1. Open, versioned method. Changes are logged in this file with a version number.
2. No one buys a score. Vendors may pay for private analytics, never for a rating, badge or placement.
3. Scores are computed by code. A score changes only when a source file or a submission changes.
4. Right of reply: a vendor sees its public score 14 days before release and may file a correction with evidence. Corrections and rejections are logged.
5. A buyer council (county, hospital, cooperative and state-program members) reviews the method once a year. Vendors comment; buyers decide.
6. RuralSim and TrueCounty data enters public scores only as aggregates, and only under the Rural Ontology's county-consent rule.

## Known limits of v0

- County boundaries are Census TIGER/Line 2023, matching RUCC 2023 (Connecticut is counted by its nine planning regions).
- EIA-861 lists utilities by county name. 218 of 59,279 utility-county rows (0.4%) do not match a 2023 county, mostly Connecticut's old counties and Alaska's old census areas; those rows are left unmatched rather than guessed.
- EIA-861 2019-2020 files carry two header rows instead of three, and 2019 adds a leading column; both are read by position. Values are as filed (for example Oncor reported 241.8 outage minutes in 2020).
- Rural Texas under RUCC 2023 is 168 counties. GRAD adopted 168 as its working number on 2026-12-17, replacing the Texas Comptroller's 174 (Fiscal Notes, Aug 2023), which used the earlier metro delineation.
- Ookla data comes from people who choose to run a speed test. It measures delivered speed well and coverage poorly; coverage comes from the FCC data in phase 2.
- Ookla tile values are means, not medians, and are weighted by test count.
- Hospitals (phase 2) score the current CMS release. Star history (phase 3) takes the first archived release on or after July 1 of each year from 2019; CMS published 2019-2025 ratings under several file and column names (Provider ID vs Facility ID), all read. A dash in the history means the hospital was not in that release or was not rated. CMS gives no star rating to most critical access hospitals (too few measures); R56 shows "not rated" and never fills the gap. Ten CMS county spellings are mapped by hand (`ALIASES` in `health_cms.py`); Connecticut hospitals are placed in the planning region holding most of their old county (approximate).
- Commitment Ledger (phase 2): Chapter 313 rows are company-reported to the Comptroller (tier "reported"). Both promises are due on January 1 of the first value-limitation year. The investment promise is the estimate in the application, which is not the legal minimum; a "missed" investment row means the company invested less than it told the school district, not that it broke the agreement. The Comptroller table stores some amounts as 2,147,483,647 (a 32-bit integer ceiling); R56 treats those as unknown. 13 reports with no usable limitation year are left out. A project spanning several counties is listed in each.
- FCC coverage (phase 2) is what providers report they can serve, not what was measured; Ookla is the measured side, and the two are shown side by side, never blended. "Served" follows the BEAD definition: wired or licensed fixed wireless at 100/20 Mbps; "unserved" means nothing wired or licensed fixed wireless at 25/3. The first release (June 2022) has no county summary file, so FCC change is measured from December 2022. Satellite providers report service everywhere in their footprint; the county provider list leaves out EchoStar/Hughes, Viasat and SpaceX/Starlink and shares under 0.5%.
- Commitment Ledger, JETI (phase 3): one row per promise for each of the 26 agreements on the Comptroller's current-agreements list. Required jobs come from that list (electric generation is exempt from the jobs test, Gov't Code 403.604(a)); proposed investment from the same list; required investment, actual jobs and actual investment from the 2026 biennial report where one is posted (8 agreements). Both legal promises are due by the end of the first tax year of the incentive period (403.604(b)), so R56 sets due_on to December 31 of the first incentive year printed in the report. Agreements without a report have no due date yet (the year sits in a scanned agreement), so due_on is blank and status open. County comes from the school district's TEA number; the open table lists Southwest ISD as 1, corrected to 015912. Values are as reported; for example one report lists $20 million required investment for a Harris County project where the statute's tier implies $200 million. The reports name company contacts; R56 reads only the numeric fields.
- JETI due dates by OCR (extras): agreements are scanned images. `jeti_ocr.py` renders pages and runs Tesseract until it finds Exhibit A's "Incentive Period Beginning Date"; the newest posted amendment that restates it wins over the original. 24 of 26 agreements were read, the other two have biennial reports, so every JETI row now has a due date. Check: the required jobs read by OCR matched the Comptroller's list for all 19 agreements that state jobs. Where a report and the agreement disagree (one case, J0001: report 2027, agreement 2028), the report wins and the ledger note gives both. OCR text stays in the working folder; only dates, jobs, investment, file and page are kept.
- National scorecards (extras): every county with RUCC 2023 code 4-9, 1,981 in 53 state-level areas including Puerto Rico and the Island Areas. Same metrics and cohorts as Texas. The Commitment Ledger and the Markdown vendor views remain Texas only. Island Areas have no Census population estimate and show "not published".
- Vendor replies (extras): a vendor that R56 scores can claim its profile at /r56/claim. GRAD staff verify each claim (email domain or a call to the vendor's published number) and publish or decline each reply. A reply is shown beside the data with the vendor name, topic and date; it never changes a number. Data errors with a source go through the corrections log.
