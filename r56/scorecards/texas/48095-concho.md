# Concho County, Texas: R56 scorecard

FIPS 48095 · RUCC 2023 code 8 · peer cohort `RUCC8-South` · population 3,607 (Census PEP vintage 2025 (July 1, 2025); +9.2% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 192.6 | 13 | +28.3 | +171.0 |
| Upload speed, measured | 125.2 | 25 | +10.3 | +120.6 |
| Latency, measured | 28.2 | 24 | +2.4 | -29.7 |
| Tests at 100/20 Mbps or better | 68% | 37 | +28 pts | +68 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 60% | 11 | +21 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 29% | 9 | -24 pts |
| Fiber to the home | 49% | 32 | +21 pts |
| Gigabit available (1,000/100) | 49% | 32 | +21 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| AMG Technology Investment Group LLC | 72% |
| AT&T Inc. | 25% |
| Central Texas Telephone Cooperative, Inc. | 24% |
| Frontier Communications Corporation | 23% |
| Verizon Communications Inc. | 20% |
| VGI Technology, Inc. | 13% |
| Coleman County Telephone Cooperative, Inc. | 5% |
| JAB Wireless, Inc. | 5% |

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
| Concho County Hospital (Eden) | Critical Access Hospitals | Yes | not rated | — | 0 | not rated |

## Commitments

Dated, sourced promises from public documents, scored when due. Status is computed from the ledger rules in `r56/commitments/schema.yaml`.

| Vendor | Kind | Promise | Due | Delivered | Status | Source |
| --- | --- | --- | --- | --- | --- | --- |
| SP CACTUS FLATS WIND ENERGY LLC | Chapter 313 | 5 qualified jobs committed in the application | 2019-01-01 | 5 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1136) |
| SP CACTUS FLATS WIND ENERGY LLC | Chapter 313 | $190,000,000 qualified investment proposed in the application | 2019-01-01 | $157,939,595 | partial | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1136) |
| MAVERICK CREEK WIND, LLC | Chapter 313 | 9 qualified jobs committed in the application | 2021-01-01 | 11 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1277) |
| MAVERICK CREEK WIND, LLC | Chapter 313 | $498,000,000 qualified investment proposed in the application | 2021-01-01 | $528,686,260 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1277) |
| 225DD 8me, LLC | Chapter 313 | 2 qualified jobs committed in the application | 2022-01-01 | 3 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1344) |
| 225DD 8me, LLC | Chapter 313 | $230,500,000 qualified investment proposed in the application | 2022-01-01 | $272,766,780 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1344) |
| 224WB 8me, LLC | Chapter 313 | 2 qualified jobs committed in the application | 2024-01-01 | 2 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1431) |
| 224WB 8me, LLC | Chapter 313 | $100,500,000 qualified investment proposed in the application | 2024-01-01 | $111,700,000 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1431) |

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
