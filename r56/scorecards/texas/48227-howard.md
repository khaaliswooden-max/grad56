# Howard County, Texas: R56 scorecard

FIPS 48227 · RUCC 2023 code 4 · peer cohort `RUCC4-South` · population 30,504 (Census PEP vintage 2025 (July 1, 2025); -12.5% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 295.9 | 8 | -7.0 | +178.3 |
| Upload speed, measured | 165.7 | 33 | -0.6 | +143.4 |
| Latency, measured | 24.1 | 19 | +3.5 | -19.8 |
| Tests at 100/20 Mbps or better | 81% | 26 | -6 pts | +34 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 93% | 34 | +15 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 5% | 32 | -14 pts |
| Fiber to the home | 73% | 75 | +57 pts |
| Gigabit available (1,000/100) | 73% | 68 | +57 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| Wes-Tex Telephone Cooperative, Inc. | 100% |
| AMG Technology Investment Group LLC | 80% |
| AT&T Inc. | 74% |
| Optimum Communications | 73% |
| Verizon Communications Inc. | 72% |
| VFN Holdings, Inc. | 59% |
| T-Mobile USA, Inc. | 55% |
| Dialog Telecom, LLC | 3% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Oncor Electric Delivery Company LLC | Investor Owned | 66.6 | 79 | -0.7 | 0.72 | 71 | other |
| Lyntegar Electric Coop, Inc | Cooperative | 266.9 | 21 | +82.4 | — | — | IEEE 1366 |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

| Hospital | Type | Emergency | Stars | Percentile in type | Measures worse than national | Stars by year, 2019 to now |
| --- | --- | --- | --- | --- | --- | --- |
| Big Spring State Hospital (Big Spring) | Psychiatric | No | not rated | — | 0 | not rated |
| Shannon Medical Center (Big Spring) | Acute Care Hospitals | Yes | not rated | — | 1 | 2 → 2 → 2 → 2 → 1 → — → — → — |

## Commitments

Dated, sourced promises from public documents, scored when due. Status is computed from the ledger rules in `r56/commitments/schema.yaml`.

| Vendor | Kind | Promise | Due | Delivered | Status | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Gunsight Mountain Wind Energy | Chapter 313 | 6 qualified jobs committed in the application | 2017-01-01 | 7 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1017) |
| Gunsight Mountain Wind Energy | Chapter 313 | $169,200,000 qualified investment proposed in the application | 2017-01-01 | $151,277,960 | partial | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1017) |
| HYFUELS BIG SPRING LLC | Chapter 313 | 5 qualified jobs committed in the application | 2028-01-01 | 0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1920) |
| HYFUELS BIG SPRING LLC | Chapter 313 | $30,000,000 qualified investment proposed in the application | 2028-01-01 | $0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1920) |

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
