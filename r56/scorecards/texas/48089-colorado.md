# Colorado County, Texas: R56 scorecard

FIPS 48089 · RUCC 2023 code 8 · peer cohort `RUCC8-South` · population 21,439 (Census PEP vintage 2025 (July 1, 2025); +3.9% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 163.1 | 6 | +22.6 | +113.2 |
| Upload speed, measured | 71.3 | 14 | +23.4 | +62.6 |
| Latency, measured | 30.1 | 18 | -8.5 | -88.9 |
| Tests at 100/20 Mbps or better | 43% | 7 | +16 pts | +38 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 60% | 10 | +15 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 27% | 11 | -7 pts |
| Fiber to the home | 36% | 21 | +32 pts |
| Gigabit available (1,000/100) | 36% | 20 | +34 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| Colorado Valley Telephone Cooperative, Inc. | 62% |
| T-Mobile USA, Inc. | 55% |
| JAB Wireless, Inc. | 33% |
| Charter Communications | 29% |
| AT&T Inc. | 27% |
| AMG Technology Investment Group LLC | 22% |
| Stratosnet Technologies, Inc. | 16% |
| Verizon Communications Inc. | 14% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CenterPoint Energy | Investor Owned | 151.1 | 24 | +1.0 | 1.77 | 5 | IEEE 1366 |
| AEP Texas Central Company | Investor Owned | 154.9 | 24 | +5.3 | 1.55 | 21 | IEEE 1366 |
| Bluebonnet Electric Coop, Inc | Cooperative | 88.3 | 61 | -28.8 | 1.18 | 54 | IEEE 1366 |
| San Bernard Electric Coop, Inc | Cooperative | 110.0 | 69 | -52.5 | 1.18 | 70 | IEEE 1366 |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

| Hospital | Type | Emergency | Stars | Percentile in type | Measures worse than national | Stars by year, 2019 to now |
| --- | --- | --- | --- | --- | --- | --- |
| Columbus Community Hospital (Columbus) | Acute Care Hospitals | Yes | 2 | 17 | 0 | 4 → 4 → 4 → 4 → — → — → — → 2 |
| Rice Medical Center (Eagle Lake) | Critical Access Hospitals | Yes | not rated | — | 0 | not rated |

## Commitments

No vendor commitments recorded for this county yet. The ledger format is in `r56/commitments/`.

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
