# Dallam County, Texas: R56 scorecard

FIPS 48111 · RUCC 2023 code 7 · peer cohort `RUCC7-South` · population 7,508 (Census PEP vintage 2025 (July 1, 2025); +5.2% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 207.4 | 7 | -32.8 | +173.5 |
| Upload speed, measured | 167.9 | 43 | -7.9 | +160.9 |
| Latency, measured | 24.0 | 38 | +2.1 | -20.1 |
| Tests at 100/20 Mbps or better | 76% | 44 | -12 pts | +76 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 97% | 76 | +3 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 3% | 72 | -3 pts |
| Fiber to the home | 97% | 93 | +3 pts |
| Gigabit available (1,000/100) | 97% | 92 | +3 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| XIT Rural Telephone Cooperative, Inc. | 97% |
| Mega Broadband Investments Holdings, LLC | 67% |
| T-Mobile USA, Inc. | 64% |
| Verizon Communications Inc. | 63% |
| Uniti Group Inc. | 60% |
| AT&T Inc. | 9% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Southwestern Public Service Co | Investor Owned | 151.2 | 26 | +35.0 | 1.31 | 23 | IEEE 1366 |
| Rita Blanca Electric Coop, Inc | Cooperative | 159.1 | 30 | +77.4 | 0.69 | 70 | other |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

| Hospital | Type | Emergency | Stars | Percentile in type | Measures worse than national | Stars by year, 2019 to now |
| --- | --- | --- | --- | --- | --- | --- |
| Coon Memorial Hospital (Dalhart) | Critical Access Hospitals | No | not rated | — | 0 | — → — → 4 → — → — → — → — → — |

## Commitments

No vendor commitments recorded for this county yet. The ledger format is in `r56/commitments/`.

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
