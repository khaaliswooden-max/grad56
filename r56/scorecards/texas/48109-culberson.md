# Culberson County, Texas: R56 scorecard

FIPS 48109 · RUCC 2023 code 9 · peer cohort `RUCC9-South` · population 2,267 (Census PEP vintage 2025 (July 1, 2025); +3.7% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 260.7 | 46 | +43.4 | +247.4 |
| Upload speed, measured | 153.3 | 43 | +35.6 | +149.9 |
| Latency, measured | 36.8 | 17 | -1.0 | -131.3 |
| Tests at 100/20 Mbps or better | 76% | 60 | +19 pts | +76 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 65% | 18 | +10 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 11% | 45 | -14 pts |
| Fiber to the home | 64% | 46 | +10 pts |
| Gigabit available (1,000/100) | 64% | 46 | +11 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| Dell Telephone Cooperative, Inc. | 88% |
| Dialog Telecom, LLC | 86% |
| Uniti Group Inc. | 82% |
| T-Mobile USA, Inc. | 65% |
| AT&T Inc. | 58% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Oncor Electric Delivery Company LLC | Investor Owned | 66.6 | 79 | -0.7 | 0.72 | 71 | other |
| El Paso Electric Co | Investor Owned | 55.2 | 93 | -1.1 | 0.86 | 68 | IEEE 1366 |
| Rio Grande Electric Coop, Inc | Cooperative | 134.4 | 48 | -98.9 | — | — | IEEE 1366 |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

| Hospital | Type | Emergency | Stars | Percentile in type | Measures worse than national | Stars by year, 2019 to now |
| --- | --- | --- | --- | --- | --- | --- |
| Culberson Hospital (Van Horn) | Critical Access Hospitals | Yes | not rated | — | 0 | not rated |

## Commitments

Dated, sourced promises from public documents, scored when due. Status is computed from the ledger rules in `r56/commitments/schema.yaml`.

| Vendor | Kind | Promise | Due | Delivered | Status | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Targa Delaware, LLC | Chapter 313 | 10 qualified jobs committed in the application | 2020-01-01 | 10 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1261) |
| Targa Delaware, LLC | Chapter 313 | $110,000,000 qualified investment proposed in the application | 2020-01-01 | $110,000,000 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1261) |
| Targa Delaware, LLC | Chapter 313 | 10 qualified jobs committed in the application | 2020-01-01 | 10 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1262) |
| Targa Delaware, LLC | Chapter 313 | $110,000,000 qualified investment proposed in the application | 2020-01-01 | $110,000,000 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1262) |
| SE Aragorn, LLC | Chapter 313 | 2 qualified jobs committed in the application | 2022-01-01 | 2 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1266) |
| SE Aragorn, LLC | Chapter 313 | $194,400,000 qualified investment proposed in the application | 2022-01-01 | $170,925,693 | partial | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1266) |
| SE Titan, LLC | Chapter 313 | 2 qualified jobs committed in the application | 2022-01-01 | 2 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1267) |
| SE Titan, LLC | Chapter 313 | $20,000,000 qualified investment proposed in the application | 2022-01-01 | $268,516,231 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1267) |

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
