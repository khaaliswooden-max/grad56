# Red River County, Texas: R56 scorecard

FIPS 48387 · RUCC 2023 code 8 · peer cohort `RUCC8-South` · population 11,816 (Census PEP vintage 2025 (July 1, 2025); +2.0% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 344.7 | 72 | +84.9 | +304.6 |
| Upload speed, measured | 266.8 | 79 | +122.7 | +253.6 |
| Latency, measured | 20.0 | 49 | -28.7 | -140.7 |
| Tests at 100/20 Mbps or better | 71% | 40 | +11 pts | +71 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 81% | 31 | +38 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 14% | 29 | -35 pts |
| Fiber to the home | 64% | 50 | +39 pts |
| Gigabit available (1,000/100) | 66% | 48 | +41 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| Uniti Group Inc. | 70% |
| T-Mobile USA, Inc. | 50% |
| Verizon Communications Inc. | 48% |
| AT&T Inc. | 44% |
| Optimum Communications | 39% |
| Charter Communications | 34% |
| AMG Technology Investment Group LLC | 19% |
| WiFires Communications, LLC | 17% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Oncor Electric Delivery Company LLC | Investor Owned | 66.6 | 79 | -0.7 | 0.72 | 71 | other |
| Texas-New Mexico Power Co | Investor Owned | 118.9 | 39 | +0.6 | 1.33 | 22 | other |
| Southwestern Electric Power Co | Investor Owned | 311.7 | 8 | +76.9 | 2.63 | 2 | IEEE 1366 |
| Bowie-Cass Electric Coop, Inc | Cooperative | 1,021.8 | 1 | +649.0 | 2.99 | 14 | other |
| Lamar County Elec Coop Assn | Cooperative | 259.9 | 22 | -3.6 | 2.20 | 20 | other |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

No Medicare-certified hospital in this county.

## Commitments

Dated, sourced promises from public documents, scored when due. Status is computed from the ledger rules in `r56/commitments/schema.yaml`.

| Vendor | Kind | Promise | Due | Delivered | Status | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Delilah Solar Energy LLC | chapter 313 | 1 qualified jobs committed in the application | 2024-01-01 | 0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1385) |
| Delilah Solar Energy LLC | chapter 313 | $57,435,374 qualified investment proposed in the application | 2024-01-01 | $34,736,000 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1385) |
| Delilah Solar Energy, LLC | chapter 313 | 1 qualified jobs committed in the application | 2024-01-01 | 0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1453) |
| Delilah Solar Energy, LLC | chapter 313 | $190,325,064 qualified investment proposed in the application | 2024-01-01 | $199,980,481 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1453) |
| Delilah Solar Energy II LLC | chapter 313 | 1 qualified jobs committed in the application | 2026-01-01 | 0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1386) |
| Delilah Solar Energy II LLC | chapter 313 | $308,468,609 qualified investment proposed in the application | 2026-01-01 | $47,000,000 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1386) |

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
