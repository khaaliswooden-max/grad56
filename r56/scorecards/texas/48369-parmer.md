# Parmer County, Texas: R56 scorecard

FIPS 48369 · RUCC 2023 code 9 · peer cohort `RUCC9-South` · population 9,678 (Census PEP vintage 2025 (July 1, 2025); -2.0% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 336.9 | 75 | +59.6 | +260.6 |
| Upload speed, measured | 214.2 | 64 | +60.7 | +190.8 |
| Latency, measured | 24.0 | 43 | +5.9 | -9.2 |
| Tests at 100/20 Mbps or better | 80% | 68 | -5 pts | +40 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 100% | 88 | +16 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 0% | 90 | -2 pts |
| Fiber to the home | 100% | 93 | +23 pts |
| Gigabit available (1,000/100) | 100% | 93 | +31 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| West Texas Rural Telephone Cooperative Inc. | 75% |
| T-Mobile USA, Inc. | 63% |
| Verizon Communications Inc. | 54% |
| ENMR Telephone Cooperative, Inc. | 54% |
| Optimum Communications | 42% |
| Uniti Group Inc. | 42% |
| Innovative Financial Technologies LLC | 38% |
| AT&T Inc. | 21% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Southwestern Public Service Co | Investor Owned | 151.2 | 26 | +35.0 | 1.31 | 23 | IEEE 1366 |
| Deaf Smith Electric Coop, Inc | Cooperative | 338.0 | 9 | +114.3 | 2.09 | 25 | IEEE 1366 |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

| Hospital | Type | Emergency | Stars | Percentile in type | Measures worse than national | Stars by year, 2019 to now |
| --- | --- | --- | --- | --- | --- | --- |
| Parmer County Community Hospital (Friona) | Critical Access Hospitals | Yes | not rated | — | 0 | not rated |

## Commitments

Dated, sourced promises from public documents, scored when due. Status is computed from the ledger rules in `r56/commitments/schema.yaml`.

| Vendor | Kind | Promise | Due | Delivered | Status | Source |
| --- | --- | --- | --- | --- | --- | --- |
| CARGILL, INC | Chapter 313 | 20 qualified jobs committed in the application | 2016-01-01 | 43 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=249) |
| CARGILL, INC | Chapter 313 | $42,601,500 qualified investment proposed in the application | 2016-01-01 | $61,200,000 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=249) |
| Mariah Del Norte LLC | Chapter 313 | 7 qualified jobs committed in the application | 2017-01-01 | 3 | missed | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=381) |
| Mariah Del Norte LLC | Chapter 313 | $310,500,000 qualified investment proposed in the application | 2017-01-01 | $277,237,893 | partial | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=381) |
| LAZBUDDIE WIND ENERGY LLC | Chapter 313 | 5 qualified jobs committed in the application | 2026-01-01 | 0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1601) |
| LAZBUDDIE WIND ENERGY LLC | Chapter 313 | $373,226,043 qualified investment proposed in the application | 2026-01-01 | $0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1601) |

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
