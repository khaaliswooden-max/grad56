# Sterling County, Texas: R56 scorecard

FIPS 48431 · RUCC 2023 code 8 · peer cohort `RUCC8-South` · population 1,349 (Census PEP vintage 2025 (July 1, 2025); -1.6% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 180.7 | 9 | +97.9 | +159.4 |
| Upload speed, measured | 129.1 | 27 | +98.3 | +126.7 |
| Latency, measured | 23.5 | 37 | +5.0 | -51.3 |
| Tests at 100/20 Mbps or better | 53% | 13 | +35 pts | +53 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 62% | 12 | +62 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 21% | 17 | -78 pts |
| Fiber to the home | 53% | 36 | +53 pts |
| Gigabit available (1,000/100) | 71% | 52 | +71 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| VGI Technology, Inc. | 89% |
| PowerNet Wireless | 77% |
| AT&T Inc. | 55% |
| T-Mobile USA, Inc. | 54% |
| AMG Technology Investment Group LLC | 54% |
| Frontier Communications Corporation | 53% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Oncor Electric Delivery Company LLC | Investor Owned | 66.6 | 79 | -0.7 | 0.72 | 71 | other |
| AEP Texas North Company | Investor Owned | 105.9 | 51 | +3.3 | 1.23 | 31 | IEEE 1366 |
| Concho Valley Elec Coop Inc | Cooperative | 363.9 | 12 | -25.9 | 3.73 | 6 | IEEE 1366 |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

No Medicare-certified hospital in this county.

## Commitments

Dated, sourced promises from public documents, scored when due. Status is computed from the ledger rules in `r56/commitments/schema.yaml`.

| Vendor | Kind | Promise | Due | Delivered | Status | Source |
| --- | --- | --- | --- | --- | --- | --- |
| NextEra Energy Marketing, LLC;Bluebell Solar, LLC | Chapter 313 | 1 qualified jobs committed in the application | 2019-01-01 | 0 | missed | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1115) |
| NextEra Energy Marketing, LLC;Bluebell Solar, LLC | Chapter 313 | $30,000,000 qualified investment proposed in the application | 2019-01-01 | $43,958,637 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1115) |
| Bluebell Solar II, LLC | Chapter 313 | 1 qualified jobs committed in the application | 2021-01-01 | 1 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1345) |
| Bluebell Solar II, LLC | Chapter 313 | $110,000,000 qualified investment proposed in the application | 2021-01-01 | $132,334,083 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1345) |
| Lacy Creek Wind, LLC | Chapter 313 | 2 qualified jobs committed in the application | 2023-01-01 | 2 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1578) |
| Lacy Creek Wind, LLC | Chapter 313 | $94,771,600 qualified investment proposed in the application | 2023-01-01 | $123,543,078 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1578) |

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
