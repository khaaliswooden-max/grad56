# Panola County, Texas: R56 scorecard

FIPS 48365 · RUCC 2023 code 6 · peer cohort `RUCC6-South` · population 23,018 (Census PEP vintage 2025 (July 1, 2025); +2.3% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 440.7 | 89 | +307.4 | +389.7 |
| Upload speed, measured | 321.1 | 92 | +292.7 | +314.7 |
| Latency, measured | 21.9 | 35 | -20.1 | -43.9 |
| Tests at 100/20 Mbps or better | 74% | 33 | +41 pts | +74 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 85% | 19 | +46 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 11% | 12 | -44 pts |
| Fiber to the home | 48% | 34 | +45 pts |
| Gigabit available (1,000/100) | 48% | 27 | +45 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| T-Mobile USA, Inc. | 51% |
| AT&T Inc. | 45% |
| Charter Communications | 37% |
| Cable One, Inc. | 35% |
| Verizon Communications Inc. | 34% |
| Uniti Group Inc. | 12% |
| Eastex Telephone Cooperative, Inc. | 12% |
| Comcast Corporation | 2% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Southwestern Electric Power Co | Investor Owned | 311.7 | 8 | +76.9 | 2.63 | 2 | IEEE 1366 |
| Deep East Texas Elec Coop Inc | Cooperative | 1,119.0 | 1 | -77.4 | — | — | IEEE 1366 |
| Rusk County Electric Coop, Inc | Cooperative | 357.2 | 11 | -74.5 | — | — | IEEE 1366 |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

| Hospital | Type | Emergency | Stars | Percentile in type | Measures worse than national | Stars by year, 2019 to now |
| --- | --- | --- | --- | --- | --- | --- |
| Ut Health East Texas Carthage Hospital (Carthage) | Acute Care Hospitals | Yes | 5 | 94 | 0 | 3 → 2 → 2 → 2 → — → — → — → 5 |

## Commitments

Dated, sourced promises from public documents, scored when due. Status is computed from the ledger rules in `r56/commitments/schema.yaml`.

| Vendor | Kind | Promise | Due | Delivered | Status | Source |
| --- | --- | --- | --- | --- | --- | --- |
| TECO Gas Processing, LLC | Chapter 313 | 3 qualified jobs committed in the application | 2021-01-01 | 3 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1270) |
| TECO Gas Processing, LLC | Chapter 313 | $125,000,000 qualified investment proposed in the application | 2021-01-01 | $113,000,000 | partial | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1270) |

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
