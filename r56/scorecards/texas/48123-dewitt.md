# DeWitt County, Texas: R56 scorecard

FIPS 48123 · RUCC 2023 code 6 · peer cohort `RUCC6-South` · population 20,309 (Census PEP vintage 2025 (July 1, 2025); +2.4% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 250.4 | 15 | -6.1 | +184.1 |
| Upload speed, measured | 116.4 | 15 | +10.3 | +108.1 |
| Latency, measured | 29.8 | 11 | -24.9 | -23.9 |
| Tests at 100/20 Mbps or better | 57% | 8 | -1 pts | +55 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 100% | 93 | +63 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 0% | 94 | -7 pts |
| Fiber to the home | 53% | 38 | +52 pts |
| Gigabit available (1,000/100) | 56% | 38 | +55 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| Guadalupe Valley Electric Cooperative, Inc. | 99% |
| TISD, Inc. | 73% |
| T-Mobile USA, Inc. | 58% |
| JAB Wireless, Inc. | 50% |
| AT&T Inc. | 41% |
| Charter Communications | 40% |
| Verizon Communications Inc. | 11% |
| Valley Telephone Cooperative, Inc. (TX) | 8% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AEP Texas Central Company | Investor Owned | 154.9 | 24 | +5.3 | 1.55 | 21 | IEEE 1366 |
| Guadalupe Valley Elec Coop Inc | Cooperative | 119.6 | 44 | -12.4 | 1.70 | 31 | IEEE 1366 |
| Victoria Electric Coop, Inc | Cooperative | 171.4 | 44 | -23.2 | 1.82 | 41 | IEEE 1366 |
| Karnes Electric Coop Inc | Cooperative | 175.7 | 43 | +7.3 | 1.76 | 43 | other |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

| Hospital | Type | Emergency | Stars | Percentile in type | Measures worse than national | Stars by year, 2019 to now |
| --- | --- | --- | --- | --- | --- | --- |
| Cuero Regional Hospital (Cuero) | Acute Care Hospitals | Yes | 4 | 74 | 0 | 3 → 4 → 4 → 5 → — → — → — → 4 |

## Commitments

No vendor commitments recorded for this county yet. The ledger format is in `r56/commitments/`.

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
