# Somervell County, Texas: R56 scorecard

FIPS 48425 · RUCC 2023 code 8 · peer cohort `RUCC8-South` · population 10,261 (Census PEP vintage 2025 (July 1, 2025); +11.5% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 271.1 | 39 | +38.5 | +227.9 |
| Upload speed, measured | 162.7 | 35 | +19.4 | +155.7 |
| Latency, measured | 18.0 | 58 | -4.2 | -14.5 |
| Tests at 100/20 Mbps or better | 67% | 35 | +2 pts | +67 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 82% | 34 | +44 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 10% | 40 | -48 pts |
| Fiber to the home | 61% | 46 | +53 pts |
| Gigabit available (1,000/100) | 68% | 50 | +59 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| Uniti Group Inc. | 76% |
| AMG Technology Investment Group LLC | 37% |
| United Electric Cooperative Services, Inc. | 36% |
| Verizon Communications Inc. | 36% |
| AT&T Inc. | 36% |
| T-Mobile USA, Inc. | 33% |
| Charter Communications | 28% |
| JAB Wireless, Inc. | 11% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Oncor Electric Delivery Company LLC | Investor Owned | 66.6 | 79 | -0.7 | 0.72 | 71 | other |
| Texas-New Mexico Power Co | Investor Owned | 118.9 | 39 | +0.6 | 1.33 | 22 | other |
| United Electric Coop Service Inc - (TX) | Cooperative | 72.0 | 73 | -39.8 | 0.86 | 79 | IEEE 1366 |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

| Hospital | Type | Emergency | Stars | Percentile in type | Measures worse than national | Stars by year, 2019 to now |
| --- | --- | --- | --- | --- | --- | --- |
| Glen Rose Medical Center (Glen Rose) | Acute Care Hospitals | Yes | not rated | — | 1 | 3 → 3 → — → — → — → — → — → — |

## Commitments

Dated, sourced promises from public documents, scored when due. Status is computed from the ledger rules in `r56/commitments/schema.yaml`.

| Vendor | Kind | Promise | Due | Delivered | Status | Source |
| --- | --- | --- | --- | --- | --- | --- |
| HIF USA LLC | Chapter 313 | 25 qualified jobs committed in the application | 2028-01-01 | 0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1851) |
| HIF USA LLC | Chapter 313 | $80,000,000 qualified investment proposed in the application | 2028-01-01 | $0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1851) |

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
