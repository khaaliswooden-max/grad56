# Fannin County, Texas: R56 scorecard

FIPS 48147 · RUCC 2023 code 6 · peer cohort `RUCC6-South` · population 39,265 (Census PEP vintage 2025 (July 1, 2025); +9.6% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 203.2 | 5 | +69.5 | +177.9 |
| Upload speed, measured | 110.7 | 13 | +31.6 | +105.0 |
| Latency, measured | 23.8 | 28 | -7.1 | -24.1 |
| Tests at 100/20 Mbps or better | 39% | 2 | +1 pts | +36 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 74% | 6 | +31 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 20% | 4 | -27 pts |
| Fiber to the home | 29% | 12 | +11 pts |
| Gigabit available (1,000/100) | 29% | 9 | +11 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| T-Mobile USA, Inc. | 54% |
| AMG Technology Investment Group LLC | 43% |
| 360 Communications, Inc. (OK, AR & TX) | 38% |
| JAB Wireless, Inc. | 37% |
| Cable One, Inc. | 30% |
| Verizon Communications Inc. | 27% |
| Frontier Communications Corporation | 27% |
| Zulu Internet Inc. | 16% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Oncor Electric Delivery Company LLC | Investor Owned | 66.6 | 79 | -0.7 | 0.72 | 71 | other |
| Texas-New Mexico Power Co | Investor Owned | 118.9 | 39 | +0.6 | 1.33 | 22 | other |
| Grayson-Collin Elec Coop, Inc | Cooperative | 143.9 | 34 | +7.5 | — | — | other |
| Farmers Electric Coop, Inc - (TX) | Cooperative | 66.3 | 85 | +1.4 | 1.15 | 71 | IEEE 1366 |
| Lamar County Elec Coop Assn | Cooperative | 259.9 | 22 | -3.6 | 2.20 | 20 | other |
| Fannin County Electric Coop | Cooperative | 1,002.1 | 3 | +708.4 | 4.24 | 4 | other |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

| Hospital | Type | Emergency | Stars | Percentile in type | Measures worse than national | Stars by year, 2019 to now |
| --- | --- | --- | --- | --- | --- | --- |
| Tmc- Bonham Hospital (Bonham) | Critical Access Hospitals | Yes | not rated | — | 2 | — → 3 → 3 → 2 → — → — → — → — |

## Commitments

Dated, sourced promises from public documents, scored when due. Status is computed from the ledger rules in `r56/commitments/schema.yaml`.

| Vendor | Kind | Promise | Due | Delivered | Status | Source |
| --- | --- | --- | --- | --- | --- | --- |
| BT Coniglio Solar, LLC | Chapter 313 | 1 qualified jobs committed in the application | 2021-01-01 | 1 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1363) |
| BT Coniglio Solar, LLC | Chapter 313 | $103,950 qualified investment proposed in the application | 2021-01-01 | $186,739,861 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1363) |

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
