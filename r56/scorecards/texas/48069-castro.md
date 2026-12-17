# Castro County, Texas: R56 scorecard

FIPS 48069 · RUCC 2023 code 9 · peer cohort `RUCC9-South` · population 7,295 (Census PEP vintage 2025 (July 1, 2025); -0.9% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 269.0 | 49 | -4.0 | +242.5 |
| Upload speed, measured | 213.5 | 63 | +11.9 | +199.7 |
| Latency, measured | 15.2 | 75 | -20.1 | -31.9 |
| Tests at 100/20 Mbps or better | 68% | 46 | +9 pts | +68 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 84% | 46 | +12 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 2% | 74 | -8 pts |
| Fiber to the home | 78% | 61 | +11 pts |
| Gigabit available (1,000/100) | 78% | 62 | +21 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| Dialog Telecom, LLC | 83% |
| Uniti Group Inc. | 76% |
| Innovative Financial Technologies LLC | 57% |
| T-Mobile USA, Inc. | 52% |
| Verizon Communications Inc. | 45% |
| Plains Internet, LLC | 44% |
| AT&T Inc. | 15% |
| ENMR Telephone Cooperative, Inc. | 12% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Southwestern Public Service Co | Investor Owned | 151.2 | 26 | +35.0 | 1.31 | 23 | IEEE 1366 |
| Lamb County Electric Coop, Inc | Cooperative | 42.7 | 93 | +3.5 | — | — | other |
| Deaf Smith Electric Coop, Inc | Cooperative | 338.0 | 9 | +114.3 | 2.09 | 25 | IEEE 1366 |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

| Hospital | Type | Emergency | Stars | Percentile in type | Measures worse than national | Stars by year, 2019 to now |
| --- | --- | --- | --- | --- | --- | --- |
| Plains Memorial Hospital (Dimmitt) | Critical Access Hospitals | No | not rated | — | 0 | not rated |

## Commitments

Dated, sourced promises from public documents, scored when due. Status is computed from the ledger rules in `r56/commitments/schema.yaml`.

| Vendor | Kind | Promise | Due | Delivered | Status | Source |
| --- | --- | --- | --- | --- | --- | --- |
| TX JUMBO ROAD WIND, LLC | Chapter 313 | 3 qualified jobs committed in the application | 2016-01-01 | 7 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=315) |
| TX JUMBO ROAD WIND, LLC | Chapter 313 | $242,000,000 qualified investment proposed in the application | 2016-01-01 | $400,029,612 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=315) |
| Bethel Wind Farm, LLC | Chapter 313 | 10 qualified jobs committed in the application | 2017-01-01 | 12 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1085) |
| Bethel Wind Farm, LLC | Chapter 313 | $370,000,000 qualified investment proposed in the application | 2017-01-01 | $338,100,000 | partial | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1085) |
| CASTRO SOLAR ONE LLC | Chapter 313 | 5 qualified jobs committed in the application | 2025-01-01 | 0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1784) |
| CASTRO SOLAR ONE LLC | Chapter 313 | $268,000,000 qualified investment proposed in the application | 2025-01-01 | $0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1784) |
| NEW HART SOLAR, LLC | Chapter 313 | 1 qualified jobs committed in the application | 2028-01-01 | 0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1833) |
| NEW HART SOLAR, LLC | Chapter 313 | $241,829,112 qualified investment proposed in the application | 2028-01-01 | $0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1833) |

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
