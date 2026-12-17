# Winkler County, Texas: R56 scorecard

FIPS 48495 · RUCC 2023 code 6 · peer cohort `RUCC6-South` · population 7,540 (Census PEP vintage 2025 (July 1, 2025); -3.2% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 193.3 | 4 | -43.7 | +184.7 |
| Upload speed, measured | 28.1 | 2 | +6.8 | +26.7 |
| Latency, measured | 38.7 | 3 | +7.8 | -111.0 |
| Tests at 100/20 Mbps or better | 46% | 3 | +18 pts | +46 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 80% | 8 | +21 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 15% | 6 | -24 pts |
| Fiber to the home | 2% | 2 | +0 pts |
| Gigabit available (1,000/100) | 2% | 2 | +2 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| Dell Telephone Cooperative, Inc. | 99% |
| Verizon Communications Inc. | 67% |
| T-Mobile USA, Inc. | 65% |
| Optimum Communications | 64% |
| AT&T Inc. | 27% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Oncor Electric Delivery Company LLC | Investor Owned | 66.6 | 79 | -0.7 | 0.72 | 71 | other |
| Texas-New Mexico Power Co | Investor Owned | 118.9 | 39 | +0.6 | 1.33 | 22 | other |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

| Hospital | Type | Emergency | Stars | Percentile in type | Measures worse than national | Stars by year, 2019 to now |
| --- | --- | --- | --- | --- | --- | --- |
| Winkler County Memorial Hospital (Kermit) | Critical Access Hospitals | Yes | not rated | — | 0 | not rated |

## Commitments

Dated, sourced promises from public documents, scored when due. Status is computed from the ledger rules in `r56/commitments/schema.yaml`.

| Vendor | Kind | Promise | Due | Delivered | Status | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Phoebe Energy Project, LLC | Chapter 313 | 1 qualified jobs committed in the application | 2020-01-01 | 2 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1217) |
| Phoebe Energy Project, LLC | Chapter 313 | $225,760,000 qualified investment proposed in the application | 2020-01-01 | $267,116,883 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1217) |
| ETC Texas Pipeline, LTD | Chapter 313 | 10 qualified jobs committed in the application | 2023-01-01 | 10 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1710) |
| ETC Texas Pipeline, LTD | Chapter 313 | $110,000,000 qualified investment proposed in the application | 2023-01-01 | $110,000,000 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1710) |

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
