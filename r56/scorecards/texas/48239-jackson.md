# Jackson County, Texas: R56 scorecard

FIPS 48239 · RUCC 2023 code 6 · peer cohort `RUCC6-South` · population 15,393 (Census PEP vintage 2025 (July 1, 2025); +2.7% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 241.1 | 12 | +61.2 | +213.0 |
| Upload speed, measured | 109.3 | 13 | +21.4 | +102.4 |
| Latency, measured | 20.3 | 43 | -8.5 | -54.3 |
| Tests at 100/20 Mbps or better | 61% | 12 | +3 pts | +60 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 96% | 69 | +36 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 3% | 59 | -35 pts |
| Fiber to the home | 75% | 64 | +50 pts |
| Gigabit available (1,000/100) | 75% | 58 | +50 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| TISD, Inc. | 94% |
| Ganado Telephone Company, Inc. | 61% |
| T-Mobile USA, Inc. | 53% |
| AMG Technology Investment Group LLC | 52% |
| Cable One, Inc. | 45% |
| Jackson Electric Cooperative | 41% |
| Verizon Communications Inc. | 29% |
| JAB Wireless, Inc. | 27% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AEP Texas Central Company | Investor Owned | 154.9 | 24 | +5.3 | 1.55 | 21 | IEEE 1366 |
| Guadalupe Valley Elec Coop Inc | Cooperative | 119.6 | 44 | -12.4 | 1.70 | 31 | IEEE 1366 |
| Victoria Electric Coop, Inc | Cooperative | 171.4 | 44 | -23.2 | 1.82 | 41 | IEEE 1366 |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

| Hospital | Type | Emergency | Stars | Percentile in type | Measures worse than national | Stars by year, 2019 to now |
| --- | --- | --- | --- | --- | --- | --- |
| Jackson Healthcare Center (Edna) | Critical Access Hospitals | Yes | not rated | — | 0 | not rated |

## Commitments

Dated, sourced promises from public documents, scored when due. Status is computed from the ledger rules in `r56/commitments/schema.yaml`.

| Vendor | Kind | Promise | Due | Delivered | Status | Source |
| --- | --- | --- | --- | --- | --- | --- |
| DCP South Central Texas LLC | Chapter 313 | 10 qualified jobs committed in the application | 2015-01-01 | 12 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=199) |
| DCP South Central Texas LLC | Chapter 313 | $80,000,000 qualified investment proposed in the application | 2015-01-01 | $192,524,731 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=199) |
| ETC Texas Pipeline, LTD | Chapter 313 | 19 qualified jobs committed in the application | 2015-01-01 | 19 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=225) |
| ETC Texas Pipeline, LTD | Chapter 313 | $299,000,000 qualified investment proposed in the application | 2015-01-01 | $359,000,000 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=225) |
| Formosa Utility Venture LTD;Formosa Plastics Corporation Texas;Formosa Industries Corporation | Chapter 313 | 10 qualified jobs committed in the application | 2020-01-01 | 150 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1191) |
| Formosa Utility Venture LTD;Formosa Plastics Corporation Texas;Formosa Industries Corporation | Chapter 313 | $600,000,000 qualified investment proposed in the application | 2020-01-01 | $683,000,000 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1191) |
| New Hickory Solar, LLC | Chapter 313 | 2 qualified jobs committed in the application | 2023-01-01 | 0 | missed | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1460) |
| New Hickory Solar, LLC | Chapter 313 | $20,000,000 qualified investment proposed in the application | 2023-01-01 | $175,100,000 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1460) |

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
