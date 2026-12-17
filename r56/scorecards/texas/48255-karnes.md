# Karnes County, Texas: R56 scorecard

FIPS 48255 · RUCC 2023 code 8 · peer cohort `RUCC8-South` · population 15,018 (Census PEP vintage 2025 (July 1, 2025); +1.7% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 272.6 | 40 | +29.7 | +261.3 |
| Upload speed, measured | 176.2 | 42 | +25.1 | +173.3 |
| Latency, measured | 28.8 | 23 | -10.5 | -47.5 |
| Tests at 100/20 Mbps or better | 61% | 25 | -6 pts | +61 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 98% | 79 | +57 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 2% | 80 | -34 pts |
| Fiber to the home | 55% | 39 | +55 pts |
| Gigabit available (1,000/100) | 55% | 36 | +55 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| Guadalupe Valley Electric Cooperative, Inc. | 92% |
| Valley Telephone Cooperative, Inc. (TX) | 71% |
| T-Mobile USA, Inc. | 56% |
| Gtek Communications | 53% |
| Charter Communications | 43% |
| JAB Wireless, Inc. | 31% |
| AT&T Inc. | 28% |
| Verizon Communications Inc. | 7% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AEP Texas Central Company | Investor Owned | 154.9 | 24 | +5.3 | 1.55 | 21 | IEEE 1366 |
| Guadalupe Valley Elec Coop Inc | Cooperative | 119.6 | 44 | -12.4 | 1.70 | 31 | IEEE 1366 |
| Karnes Electric Coop Inc | Cooperative | 175.7 | 43 | +7.3 | 1.76 | 43 | other |
| City of Floresville | Municipal | 99.5 | 10 | +35.1 | 1.23 | 12 | IEEE 1366 |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

| Hospital | Type | Emergency | Stars | Percentile in type | Measures worse than national | Stars by year, 2019 to now |
| --- | --- | --- | --- | --- | --- | --- |
| Otto Kaiser Memorial Hospital (Kenedy) | Critical Access Hospitals | Yes | not rated | — | 0 | 3 → 4 → — → — → — → — → — → — |

## Commitments

Dated, sourced promises from public documents, scored when due. Status is computed from the ledger rules in `r56/commitments/schema.yaml`.

| Vendor | Kind | Promise | Due | Delivered | Status | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Edwards Lime Gathering, LLC | Chapter 313 | 10 qualified jobs committed in the application | 2015-01-01 | 12 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=231) |
| Edwards Lime Gathering, LLC | Chapter 313 | $73,600,000 qualified investment proposed in the application | 2015-01-01 | $103,472,145 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=231) |
| ETC Texas Pipeline LTD | Chapter 313 | 15 qualified jobs committed in the application | 2015-01-01 | 15 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=234) |
| ETC Texas Pipeline LTD | Chapter 313 | $176,400,000 qualified investment proposed in the application | 2015-01-01 | $180,000,000 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=234) |

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
