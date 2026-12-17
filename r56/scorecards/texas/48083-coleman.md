# Coleman County, Texas: R56 scorecard

FIPS 48083 · RUCC 2023 code 8 · peer cohort `RUCC8-South` · population 7,915 (Census PEP vintage 2025 (July 1, 2025); +3.0% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 277.6 | 43 | +31.9 | +256.6 |
| Upload speed, measured | 195.9 | 49 | -3.6 | +183.0 |
| Latency, measured | 17.1 | 63 | -3.3 | -19.7 |
| Tests at 100/20 Mbps or better | 72% | 41 | +18 pts | +71 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 93% | 62 | +45 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 4% | 67 | -7 pts |
| Fiber to the home | 76% | 60 | +28 pts |
| Gigabit available (1,000/100) | 82% | 72 | +35 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| Coleman County Telephone Cooperative, Inc. | 96% |
| AMG Technology Investment Group LLC | 68% |
| T-Mobile USA, Inc. | 52% |
| Frontier Communications Corporation | 29% |
| Verizon Communications Inc. | 25% |
| AT&T Inc. | 9% |
| Craion, Inc. | 5% |
| Taylor Telephone Cooperative, Inc. | 3% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Oncor Electric Delivery Company LLC | Investor Owned | 66.6 | 79 | -0.7 | 0.72 | 71 | other |
| AEP Texas North Company | Investor Owned | 105.9 | 51 | +3.3 | 1.23 | 31 | IEEE 1366 |
| Taylor Electric Coop Inc - (TX) | Cooperative | 309.1 | 17 | +24.4 | 3.25 | 10 | IEEE 1366 |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

| Hospital | Type | Emergency | Stars | Percentile in type | Measures worse than national | Stars by year, 2019 to now |
| --- | --- | --- | --- | --- | --- | --- |
| Coleman County Medical Center Company (Coleman) | Critical Access Hospitals | Yes | not rated | — | 0 | — → 1 → 1 → — → 1 → — → — → — |

## Commitments

Dated, sourced promises from public documents, scored when due. Status is computed from the ledger rules in `r56/commitments/schema.yaml`.

| Vendor | Kind | Promise | Due | Delivered | Status | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Hanson Solar, LLC | Chapter 313 | 2 qualified jobs committed in the application | 2028-01-01 | 0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1698) |
| Hanson Solar, LLC | Chapter 313 | $356,800,000 qualified investment proposed in the application | 2028-01-01 | $0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1698) |

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
