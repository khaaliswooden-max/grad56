# Refugio County, Texas: R56 scorecard

FIPS 48391 · RUCC 2023 code 8 · peer cohort `RUCC8-South` · population 6,657 (Census PEP vintage 2025 (July 1, 2025); -1.2% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 256.0 | 32 | -190.6 | +173.7 |
| Upload speed, measured | 32.9 | 5 | +9.7 | +22.3 |
| Latency, measured | 29.5 | 21 | -6.3 | -20.7 |
| Tests at 100/20 Mbps or better | 48% | 10 | -14 pts | +42 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 92% | 60 | +13 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 6% | 55 | -15 pts |
| Fiber to the home | 2% | 1 | +2 pts |
| Gigabit available (1,000/100) | 2% | 2 | +2 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| Gtek Communications | 79% |
| Charter Communications | 59% |
| T-Mobile USA, Inc. | 58% |
| AT&T Inc. | 35% |
| TISD, Inc. | 13% |
| Verizon Communications Inc. | 2% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AEP Texas Central Company | Investor Owned | 154.9 | 24 | +5.3 | 1.55 | 21 | IEEE 1366 |
| Victoria Electric Coop, Inc | Cooperative | 171.4 | 44 | -23.2 | 1.82 | 41 | IEEE 1366 |
| San Patricio Electric Coop Inc | Cooperative | 240.2 | 27 | +40.5 | 2.20 | 20 | IEEE 1366 |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

| Hospital | Type | Emergency | Stars | Percentile in type | Measures worse than national | Stars by year, 2019 to now |
| --- | --- | --- | --- | --- | --- | --- |
| Refugio County Memorial Hospital (Refugio) | Critical Access Hospitals | No | not rated | — | 0 | not rated |

## Commitments

Dated, sourced promises from public documents, scored when due. Status is computed from the ledger rules in `r56/commitments/schema.yaml`.

| Vendor | Kind | Promise | Due | Delivered | Status | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Cranell Wind Farm, LLC | Chapter 313 | 5 qualified jobs committed in the application | 2020-01-01 | 5 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1326) |
| Cranell Wind Farm, LLC | Chapter 313 | $250,750,000 qualified investment proposed in the application | 2020-01-01 | $250,750,000 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1326) |
| AP Solar 4 LLC | Chapter 313 | 4 qualified jobs committed in the application | 2024-01-01 | 0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1558) |
| AP Solar 4 LLC | Chapter 313 | $10,000,000 qualified investment proposed in the application | 2024-01-01 | $0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1558) |
| Opuntia Solar, LLC | Chapter 313 | 1 qualified jobs committed in the application | 2028-01-01 | 0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1697) |
| Opuntia Solar, LLC | Chapter 313 | $10,000,000 qualified investment proposed in the application | 2028-01-01 | $0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1697) |

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
