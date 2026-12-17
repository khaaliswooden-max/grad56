# Hemphill County, Texas: R56 scorecard

FIPS 48211 · RUCC 2023 code 9 · peer cohort `RUCC9-South` · population 3,083 (Census PEP vintage 2025 (July 1, 2025); -8.9% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | — | — | — | — |
| Upload speed, measured | — | — | — | — |
| Latency, measured | — | — | — | — |
| Tests at 100/20 Mbps or better | — | — | — | — |

Fewer than 100 speed tests this quarter: values suppressed.

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 76% | 36 | +1 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 20% | 26 | +1 pts |
| Fiber to the home | 73% | 54 | -2 pts |
| Gigabit available (1,000/100) | 73% | 55 | -2 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| Panhandle Telephone Cooperative, Inc. | 73% |
| T-Mobile USA, Inc. | 33% |
| AT&T Inc. | 27% |
| Verizon Communications Inc. | 3% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Southwestern Public Service Co | Investor Owned | 151.2 | 26 | +35.0 | 1.31 | 23 | IEEE 1366 |
| North Plains Electric Coop Inc | Cooperative | 336.0 | 14 | -1,687.0 | — | — | other |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

| Hospital | Type | Emergency | Stars | Percentile in type | Measures worse than national | Stars by year, 2019 to now |
| --- | --- | --- | --- | --- | --- | --- |
| Hemphill County Hospital (Canadian) | Critical Access Hospitals | Yes | not rated | — | 0 | not rated |

## Commitments

Dated, sourced promises from public documents, scored when due. Status is computed from the ledger rules in `r56/commitments/schema.yaml`.

| Vendor | Kind | Promise | Due | Delivered | Status | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Miami Wind I LLC | Chapter 313 | 4 qualified jobs committed in the application | 2016-01-01 | 5 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=325) |
| Miami Wind I LLC | Chapter 313 | $120,561,136 qualified investment proposed in the application | 2016-01-01 | $101,120,397 | partial | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=325) |
| Miami Wind I LLC | Chapter 313 | 2 qualified jobs committed in the application | 2016-01-01 | 3 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=330) |
| Miami Wind I LLC | Chapter 313 | $51,712,236 qualified investment proposed in the application | 2016-01-01 | $27,270,996 | missed | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=330) |

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
