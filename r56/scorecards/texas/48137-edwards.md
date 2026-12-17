# Edwards County, Texas: R56 scorecard

FIPS 48137 · RUCC 2023 code 9 · peer cohort `RUCC9-South` · population 1,370 (Census PEP vintage 2025 (July 1, 2025); -3.8% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 124.9 | 5 | -9.7 | +103.3 |
| Upload speed, measured | 78.8 | 19 | +25.6 | +72.4 |
| Latency, measured | 75.8 | 1 | +37.6 | +30.3 |
| Tests at 100/20 Mbps or better | 46% | 15 | +2 pts | +46 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 48% | 7 | +40 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 45% | 4 | -15 pts |
| Fiber to the home | 39% | 20 | +31 pts |
| Gigabit available (1,000/100) | 39% | 21 | +39 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| Southwest Texas Telcom, Inc. | 70% |
| T-Mobile USA, Inc. | 19% |
| AT&T Inc. | 17% |
| Verizon Communications Inc. | 17% |
| Hill Country Telephone Cooperative, Inc. | 3% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AEP Texas Central Company | Investor Owned | 154.9 | 24 | +5.3 | 1.55 | 21 | IEEE 1366 |
| Pedernales Electric Coop, Inc | Cooperative | 78.2 | 66 | +20.8 | 1.10 | 62 | IEEE 1366 |
| AEP Texas North Company | Investor Owned | 105.9 | 51 | +3.3 | 1.23 | 31 | IEEE 1366 |
| Medina Electric Coop, Inc | Cooperative | 259.0 | 23 | +23.7 | 2.49 | 22 | IEEE 1366 |
| Rio Grande Electric Coop, Inc | Cooperative | 134.4 | 48 | -98.9 | — | — | IEEE 1366 |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

No Medicare-certified hospital in this county.

## Commitments

No vendor commitments recorded for this county yet. The ledger format is in `r56/commitments/`.

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
