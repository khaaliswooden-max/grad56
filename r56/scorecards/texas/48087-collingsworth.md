# Collingsworth County, Texas: R56 scorecard

FIPS 48087 · RUCC 2023 code 9 · peer cohort `RUCC9-South` · population 2,487 (Census PEP vintage 2025 (July 1, 2025); -6.2% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 286.6 | 56 | -16.5 | +267.9 |
| Upload speed, measured | 218.0 | 65 | +43.9 | +209.9 |
| Latency, measured | 43.1 | 9 | +13.9 | -60.3 |
| Tests at 100/20 Mbps or better | 60% | 36 | -11 pts | +60 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 76% | 37 | +7 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 16% | 34 | -10 pts |
| Fiber to the home | 64% | 47 | +12 pts |
| Gigabit available (1,000/100) | 64% | 47 | +12 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| Dialog Telecom, LLC | 81% |
| Uniti Group Inc. | 77% |
| Verizon Communications Inc. | 60% |
| Optimum Communications | 24% |
| AT&T Inc. | 11% |
| Hilliary Communications, LLC | 5% |
| T-Mobile USA, Inc. | 1% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Southwestern Electric Power Co | Investor Owned | 311.7 | 8 | +76.9 | 2.63 | 2 | IEEE 1366 |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

| Hospital | Type | Emergency | Stars | Percentile in type | Measures worse than national | Stars by year, 2019 to now |
| --- | --- | --- | --- | --- | --- | --- |
| Collingsworth General Hospital (Wellington) | Critical Access Hospitals | Yes | not rated | — | 0 | not rated |

## Commitments

No vendor commitments recorded for this county yet. The ledger format is in `r56/commitments/`.

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
