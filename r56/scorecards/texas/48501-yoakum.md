# Yoakum County, Texas: R56 scorecard

FIPS 48501 · RUCC 2023 code 9 · peer cohort `RUCC9-South` · population 7,438 (Census PEP vintage 2025 (July 1, 2025); -3.3% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 254.9 | 44 | -50.3 | +211.5 |
| Upload speed, measured | 170.1 | 46 | -88.7 | +162.7 |
| Latency, measured | 28.8 | 29 | +13.9 | -43.5 |
| Tests at 100/20 Mbps or better | 63% | 38 | -28 pts | +63 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 87% | 51 | +6 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 3% | 69 | -15 pts |
| Fiber to the home | 79% | 64 | +25 pts |
| Gigabit available (1,000/100) | 75% | 58 | +24 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| Triple Crown Internet, Inc. | 94% |
| Uniti Group Inc. | 83% |
| T-Mobile USA, Inc. | 66% |
| Verizon Communications Inc. | 66% |
| Poka Lambro Telephone Cooperative, Inc. | 65% |
| ENMR Telephone Cooperative, Inc. | 38% |
| Leaco Rural Telephone Cooperative, Inc. | 12% |
| AT&T Inc. | 4% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Southwestern Public Service Co | Investor Owned | 151.2 | 26 | +35.0 | 1.31 | 23 | IEEE 1366 |
| Lyntegar Electric Coop, Inc | Cooperative | 266.9 | 21 | +82.4 | — | — | IEEE 1366 |
| Lea County Electric Coop, Inc - (NM) | Cooperative | 380.2 | 11 | -18.2 | 4.03 | 5 | other |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

| Hospital | Type | Emergency | Stars | Percentile in type | Measures worse than national | Stars by year, 2019 to now |
| --- | --- | --- | --- | --- | --- | --- |
| Yoakum County Hospital (Denver City) | Critical Access Hospitals | Yes | not rated | — | 0 | not rated |

## Commitments

No vendor commitments recorded for this county yet. The ledger format is in `r56/commitments/`.

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
