# Montague County, Texas: R56 scorecard

FIPS 48337 · RUCC 2023 code 6 · peer cohort `RUCC6-South` · population 21,966 (Census PEP vintage 2025 (July 1, 2025); +9.8% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 175.3 | 2 | -2.3 | +152.0 |
| Upload speed, measured | 117.6 | 15 | +10.1 | +111.2 |
| Latency, measured | 23.5 | 29 | -5.9 | -63.2 |
| Tests at 100/20 Mbps or better | 44% | 3 | -10 pts | +44 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 89% | 33 | +16 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 7% | 32 | -6 pts |
| Fiber to the home | 55% | 39 | +8 pts |
| Gigabit available (1,000/100) | 58% | 40 | +11 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| AMG Technology Investment Group LLC | 75% |
| Community Telephone Co., Inc. | 73% |
| T-Mobile USA, Inc. | 57% |
| Uniti Group Inc. | 26% |
| Mega Broadband Investments Holdings, LLC | 26% |
| AT&T Inc. | 26% |
| Nortex Communications | 26% |
| JAB Wireless, Inc. | 23% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Oncor Electric Delivery Company LLC | Investor Owned | 66.6 | 79 | -0.7 | 0.72 | 71 | other |
| Texas-New Mexico Power Co | Investor Owned | 118.9 | 39 | +0.6 | 1.33 | 22 | other |
| Wise Electric Coop Inc | Cooperative | 234.1 | 31 | +31.1 | 2.39 | 26 | other |
| Cooke County Elec Coop Assn | Cooperative | 315.1 | 17 | +135.2 | 2.08 | 24 | IEEE 1366 |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

| Hospital | Type | Emergency | Stars | Percentile in type | Measures worse than national | Stars by year, 2019 to now |
| --- | --- | --- | --- | --- | --- | --- |
| Nocona General Hospital (Nocona) | Acute Care Hospitals | Yes | 1 | 3 | 1 | 2 → 3 → — → — → — → — → — → 1 |

## Commitments

No vendor commitments recorded for this county yet. The ledger format is in `r56/commitments/`.

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
