# Palo Pinto County, Texas: R56 scorecard

FIPS 48363 · RUCC 2023 code 6 · peer cohort `RUCC6-South` · population 30,791 (Census PEP vintage 2025 (July 1, 2025); +8.4% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 297.1 | 34 | +85.6 | +236.7 |
| Upload speed, measured | 142.3 | 27 | +45.3 | +129.7 |
| Latency, measured | 27.0 | 18 | +0.0 | -31.6 |
| Tests at 100/20 Mbps or better | 68% | 19 | +10 pts | +48 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 89% | 36 | +23 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 5% | 46 | -23 pts |
| Fiber to the home | 46% | 30 | +43 pts |
| Gigabit available (1,000/100) | 46% | 24 | +44 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| AMG Technology Investment Group LLC | 78% |
| Verizon Communications Inc. | 59% |
| T-Mobile USA, Inc. | 48% |
| JAB Wireless, Inc. | 38% |
| Optimum Communications | 36% |
| Generate-Ubiquity Holdings, LLC | 31% |
| Element8 Technology Investment Group Inc. | 30% |
| AT&T Inc. | 27% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Oncor Electric Delivery Company LLC | Investor Owned | 66.6 | 79 | -0.7 | 0.72 | 71 | other |
| Texas-New Mexico Power Co | Investor Owned | 118.9 | 39 | +0.6 | 1.33 | 22 | other |
| Tri-County Electric Coop, Inc (TX) | Cooperative | 132.0 | 39 | +21.2 | 1.40 | 41 | IEEE 1366 |
| United Electric Coop Service Inc - (TX) | Cooperative | 72.0 | 73 | -39.8 | 0.86 | 79 | IEEE 1366 |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

| Hospital | Type | Emergency | Stars | Percentile in type | Measures worse than national | Stars by year, 2019 to now |
| --- | --- | --- | --- | --- | --- | --- |
| Palo Pinto General Hospital (Mineral Wells) | Acute Care Hospitals | Yes | 3 | 44 | 0 | 2 → 2 → 2 → 2 → 1 → 2 → 3 → 3 |

## Commitments

Dated, sourced promises from public documents, scored when due. Status is computed from the ledger rules in `r56/commitments/schema.yaml`.

| Vendor | Kind | Promise | Due | Delivered | Status | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Hecate Energy Longhorn Solar LLC | Chapter 313 | 1 qualified jobs committed in the application | 2028-01-01 | 0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1727) |
| Hecate Energy Longhorn Solar LLC | Chapter 313 | $20,000,000 qualified investment proposed in the application | 2028-01-01 | $0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1727) |
| Novis Renewables LLC | Chapter 313 | 1 qualified jobs committed in the application | 2028-01-01 | 0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1728) |
| Novis Renewables LLC | Chapter 313 | $23,000,000 qualified investment proposed in the application | 2028-01-01 | $0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1728) |

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
