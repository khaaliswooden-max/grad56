# Briscoe County, Texas: R56 scorecard

FIPS 48045 · RUCC 2023 code 8 · peer cohort `RUCC8-South` · population 1,474 (Census PEP vintage 2025 (July 1, 2025); +2.6% since 2020) · generated 2026-12-17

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
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 97% | 77 | +4 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 3% | 72 | -4 pts |
| Fiber to the home | 97% | 89 | +4 pts |
| Gigabit available (1,000/100) | 97% | 89 | +97 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| Mid-Plains Rural Telephone Cooperative, Inc. | 61% |
| T-Mobile USA, Inc. | 48% |
| Cap Rock Telephone Cooperative, Inc. | 36% |
| Verizon Communications Inc. | 26% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Southwestern Public Service Co | Investor Owned | 151.2 | 26 | +35.0 | 1.31 | 23 | IEEE 1366 |
| AEP Texas North Company | Investor Owned | 105.9 | 51 | +3.3 | 1.23 | 31 | IEEE 1366 |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

No Medicare-certified hospital in this county.

## Commitments

Dated, sourced promises from public documents, scored when due. Status is computed from the ledger rules in `r56/commitments/schema.yaml`.

| Vendor | Kind | Promise | Due | Delivered | Status | Source |
| --- | --- | --- | --- | --- | --- | --- |
| LONGHORN WIND PROJECT, LLC | chapter 313 | 2 qualified jobs committed in the application | 2016-01-01 | 2 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=292) |
| LONGHORN WIND PROJECT, LLC | chapter 313 | $112,500,000 qualified investment proposed in the application | 2016-01-01 | $119,048,724 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=292) |
| Senate Wind, LLC | chapter 313 | 7 qualified jobs committed in the application | 2017-01-01 | 2 | missed | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=353) |
| Senate Wind, LLC | chapter 313 | $10,000,000 qualified investment proposed in the application | 2017-01-01 | $176,084,687 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=353) |

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
