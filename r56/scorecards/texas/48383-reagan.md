# Reagan County, Texas: R56 scorecard

FIPS 48383 · RUCC 2023 code 8 · peer cohort `RUCC8-South` · population 3,166 (Census PEP vintage 2025 (July 1, 2025); -7.6% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 199.8 | 15 | +33.8 | +189.9 |
| Upload speed, measured | 102.4 | 20 | +60.1 | +98.6 |
| Latency, measured | 33.8 | 13 | +2.3 | -45.5 |
| Tests at 100/20 Mbps or better | 44% | 8 | +7 pts | +44 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 74% | 23 | +68 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 26% | 12 | -62 pts |
| Fiber to the home | 63% | 49 | +58 pts |
| Gigabit available (1,000/100) | 68% | 49 | +63 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| VGI Technology, Inc. | 89% |
| JAB Wireless, Inc. | 87% |
| AMG Technology Investment Group LLC | 82% |
| T-Mobile USA, Inc. | 66% |
| Frontier Communications Corporation | 62% |
| Hill Country Telephone Cooperative, Inc. | 44% |
| Optimum Communications | 39% |
| Verizon Communications Inc. | 16% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Oncor Electric Delivery Company LLC | Investor Owned | 66.6 | 79 | -0.7 | 0.72 | 71 | other |
| AEP Texas North Company | Investor Owned | 105.9 | 51 | +3.3 | 1.23 | 31 | IEEE 1366 |
| Concho Valley Elec Coop Inc | Cooperative | 363.9 | 12 | -25.9 | 3.73 | 6 | IEEE 1366 |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

| Hospital | Type | Emergency | Stars | Percentile in type | Measures worse than national | Stars by year, 2019 to now |
| --- | --- | --- | --- | --- | --- | --- |
| Reagan Memorial Hospital (Big Lake) | Critical Access Hospitals | Yes | not rated | — | 0 | not rated |

## Commitments

Dated, sourced promises from public documents, scored when due. Status is computed from the ledger rules in `r56/commitments/schema.yaml`.

| Vendor | Kind | Promise | Due | Delivered | Status | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Santa Rita Wind Energy LLC | Chapter 313 | 8 qualified jobs committed in the application | 2018-01-01 | 5 | missed | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1103) |
| Santa Rita Wind Energy LLC | Chapter 313 | $226,200,000 qualified investment proposed in the application | 2018-01-01 | $344,899,765 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1103) |
| Targa Pipeline Mid-Continent Westtex, LLC | Chapter 313 | 10 qualified jobs committed in the application | 2021-01-01 | 10 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1314) |
| Targa Pipeline Mid-Continent Westtex, LLC | Chapter 313 | $110,000,000 qualified investment proposed in the application | 2021-01-01 | $110,000,000 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1314) |
| CI III KONTIKI WIND ENERGY, LLC | Chapter 313 | 3 qualified jobs committed in the application | 2027-01-01 | 0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1874) |
| CI III KONTIKI WIND ENERGY, LLC | Chapter 313 | $30,000,000 qualified investment proposed in the application | 2027-01-01 | $0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1874) |

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
