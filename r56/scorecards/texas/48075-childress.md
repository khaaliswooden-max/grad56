# Childress County, Texas: R56 scorecard

FIPS 48075 · RUCC 2023 code 9 · peer cohort `RUCC9-South` · population 6,643 (Census PEP vintage 2025 (July 1, 2025); -0.4% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 147.4 | 8 | -78.7 | +99.0 |
| Upload speed, measured | 59.2 | 16 | -65.1 | +25.3 |
| Latency, measured | 21.7 | 52 | -2.1 | +9.1 |
| Tests at 100/20 Mbps or better | 42% | 11 | -26 pts | +34 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 98% | 76 | +16 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 2% | 73 | -15 pts |
| Fiber to the home | 86% | 70 | +4 pts |
| Gigabit available (1,000/100) | 86% | 70 | +4 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| Santa Rosa Telephone Cooperative, Inc. | 97% |
| T-Mobile USA, Inc. | 58% |
| Optimum Communications | 26% |
| AT&T Inc. | 15% |
| Verizon Communications Inc. | 4% |
| AMG Technology Investment Group LLC | 2% |
| Dialog Telecom, LLC | 1% |
| Hilliary Communications, LLC | 1% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AEP Texas North Company | Investor Owned | 105.9 | 51 | +3.3 | 1.23 | 31 | IEEE 1366 |
| Southwestern Electric Power Co | Investor Owned | 311.7 | 8 | +76.9 | 2.63 | 2 | IEEE 1366 |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

| Hospital | Type | Emergency | Stars | Percentile in type | Measures worse than national | Stars by year, 2019 to now |
| --- | --- | --- | --- | --- | --- | --- |
| Childress Regional Medical Center (Childress) | Acute Care Hospitals | Yes | not rated | — | 0 | 4 → 4 → 3 → — → — → — → — → — |

## Commitments

Dated, sourced promises from public documents, scored when due. Status is computed from the ledger rules in `r56/commitments/schema.yaml`.

| Vendor | Kind | Promise | Due | Delivered | Status | Source |
| --- | --- | --- | --- | --- | --- | --- |
| CHILDRESS SOLAR PARK, LLC | Chapter 313 | 3 qualified jobs committed in the application | 2020-01-01 | 3 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1197) |
| CHILDRESS SOLAR PARK, LLC | Chapter 313 | $167,792,000 qualified investment proposed in the application | 2020-01-01 | $256,446,700 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1197) |
| Excel Advantages Services, LLC | Chapter 313 | 1 qualified jobs committed in the application | 2025-01-01 | 1 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1613) |
| Excel Advantages Services, LLC | Chapter 313 | $395,300,000 qualified investment proposed in the application | 2025-01-01 | $395,300,000 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1613) |

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
