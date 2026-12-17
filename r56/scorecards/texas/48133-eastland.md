# Eastland County, Texas: R56 scorecard

FIPS 48133 · RUCC 2023 code 8 · peer cohort `RUCC8-South` · population 18,143 (Census PEP vintage 2025 (July 1, 2025); +2.2% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 233.6 | 25 | +59.3 | +219.1 |
| Upload speed, measured | 108.6 | 21 | +52.9 | +104.1 |
| Latency, measured | 22.2 | 40 | +1.1 | -34.2 |
| Tests at 100/20 Mbps or better | 50% | 11 | -3 pts | +50 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 88% | 48 | +25 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 5% | 58 | -18 pts |
| Fiber to the home | 23% | 11 | +18 pts |
| Gigabit available (1,000/100) | 24% | 11 | +19 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| New Source Broadband I LLC | 87% |
| T-Mobile USA, Inc. | 59% |
| AMG Technology Investment Group LLC | 56% |
| Optimum Communications | 41% |
| AT&T Inc. | 32% |
| TOTE Holdings LLC | 26% |
| Verizon Communications Inc. | 20% |
| Dialog Telecom, LLC | 9% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Oncor Electric Delivery Company LLC | Investor Owned | 66.6 | 79 | -0.7 | 0.72 | 71 | other |
| Texas-New Mexico Power Co | Investor Owned | 118.9 | 39 | +0.6 | 1.33 | 22 | other |
| AEP Texas North Company | Investor Owned | 105.9 | 51 | +3.3 | 1.23 | 31 | IEEE 1366 |
| United Electric Coop Service Inc - (TX) | Cooperative | 72.0 | 73 | -39.8 | 0.86 | 79 | IEEE 1366 |
| Taylor Electric Coop Inc - (TX) | Cooperative | 309.1 | 17 | +24.4 | 3.25 | 10 | IEEE 1366 |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

| Hospital | Type | Emergency | Stars | Percentile in type | Measures worse than national | Stars by year, 2019 to now |
| --- | --- | --- | --- | --- | --- | --- |
| Eastland Memorial Hospital (Eastland) | Critical Access Hospitals | Yes | not rated | — | 0 | not rated |

## Commitments

No vendor commitments recorded for this county yet. The ledger format is in `r56/commitments/`.

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
