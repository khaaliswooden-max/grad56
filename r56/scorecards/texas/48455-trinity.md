# Trinity County, Texas: R56 scorecard

FIPS 48455 · RUCC 2023 code 8 · peer cohort `RUCC8-South` · population 14,384 (Census PEP vintage 2025 (July 1, 2025); +5.7% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 368.3 | 79 | +235.5 | +353.8 |
| Upload speed, measured | 305.3 | 89 | +262.7 | +301.2 |
| Latency, measured | 15.2 | 69 | -16.7 | -122.4 |
| Tests at 100/20 Mbps or better | 86% | 79 | +55 pts | +86 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 84% | 36 | +66 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 12% | 34 | -53 pts |
| Fiber to the home | 72% | 55 | +72 pts |
| Gigabit available (1,000/100) | 72% | 55 | +72 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| Uniti Group Inc. | 77% |
| ITC Broadband Operating, LLC | 68% |
| T-Mobile USA, Inc. | 39% |
| Optimum Communications | 30% |
| AT&T Inc. | 27% |
| Verizon Communications Inc. | 5% |
| Charter Communications | 5% |
| Fidium Holdings, LLC | 4% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Oncor Electric Delivery Company LLC | Investor Owned | 66.6 | 79 | -0.7 | 0.72 | 71 | other |
| Entergy Texas Inc. | Investor Owned | 304.5 | 9 | -0.3 | 2.22 | 7 | IEEE 1366 |
| Sam Houston Electric Coop Inc | Cooperative | 347.0 | 13 | -31.0 | — | — | IEEE 1366 |
| Houston County Elec Coop Inc | Cooperative | 194.8 | 38 | -34.2 | 2.45 | 23 | other |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

| Hospital | Type | Emergency | Stars | Percentile in type | Measures worse than national | Stars by year, 2019 to now |
| --- | --- | --- | --- | --- | --- | --- |
| Mid Coast Medical Center-Trinity (Trinity) | Acute Care Hospitals | Yes | not rated | — | 0 | not rated |

## Commitments

No vendor commitments recorded for this county yet. The ledger format is in `r56/commitments/`.

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
