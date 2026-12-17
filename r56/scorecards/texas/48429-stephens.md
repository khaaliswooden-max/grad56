# Stephens County, Texas: R56 scorecard

FIPS 48429 · RUCC 2023 code 7 · peer cohort `RUCC7-South` · population 9,380 (Census PEP vintage 2025 (July 1, 2025); +3.1% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 267.3 | 23 | -24.8 | +225.2 |
| Upload speed, measured | 113.1 | 22 | +11.9 | +108.1 |
| Latency, measured | 22.5 | 44 | +6.1 | -23.0 |
| Tests at 100/20 Mbps or better | 66% | 22 | +14 pts | +66 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 85% | 32 | +3 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 10% | 26 | -5 pts |
| Fiber to the home | 22% | 16 | +22 pts |
| Gigabit available (1,000/100) | 39% | 15 | +39 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| New Source Broadband I LLC | 85% |
| Optimum Communications | 62% |
| T-Mobile USA, Inc. | 61% |
| AT&T Inc. | 56% |
| AMG Technology Investment Group LLC | 54% |
| VFN Holdings, Inc. | 22% |
| Brazos Telephone Cooperative, Inc. | 1% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Oncor Electric Delivery Company LLC | Investor Owned | 66.6 | 79 | -0.7 | 0.72 | 71 | other |
| Texas-New Mexico Power Co | Investor Owned | 118.9 | 39 | +0.6 | 1.33 | 22 | other |
| AEP Texas North Company | Investor Owned | 105.9 | 51 | +3.3 | 1.23 | 31 | IEEE 1366 |
| United Electric Coop Service Inc - (TX) | Cooperative | 72.0 | 73 | -39.8 | 0.86 | 79 | IEEE 1366 |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

| Hospital | Type | Emergency | Stars | Percentile in type | Measures worse than national | Stars by year, 2019 to now |
| --- | --- | --- | --- | --- | --- | --- |
| Stephens Memorial Hospital (Breckenridge) | Critical Access Hospitals | Yes | not rated | — | 0 | not rated |

## Commitments

No vendor commitments recorded for this county yet. The ledger format is in `r56/commitments/`.

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
