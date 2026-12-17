# McMullen County, Texas: R56 scorecard

FIPS 48311 · RUCC 2023 code 8 · peer cohort `RUCC8-South` · population 544 (Census PEP vintage 2025 (July 1, 2025); -9.5% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 155.5 | 5 | +20.8 | +123.4 |
| Upload speed, measured | 56.5 | 11 | +12.0 | +30.1 |
| Latency, measured | 26.3 | 28 | -11.7 | -39.5 |
| Tests at 100/20 Mbps or better | 58% | 19 | -2 pts | +58 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 88% | 48 | +31 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 10% | 40 | -20 pts |
| Fiber to the home | 63% | 50 | +14 pts |
| Gigabit available (1,000/100) | 63% | 45 | +14 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| Valley Telephone Cooperative, Inc. (TX) | 93% |
| T-Mobile USA, Inc. | 12% |
| AT&T Inc. | 1% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AEP Texas Central Company | Investor Owned | 154.9 | 24 | +5.3 | 1.55 | 21 | IEEE 1366 |
| Medina Electric Coop, Inc | Cooperative | 259.0 | 23 | +23.7 | 2.49 | 22 | IEEE 1366 |
| Karnes Electric Coop Inc | Cooperative | 175.7 | 43 | +7.3 | 1.76 | 43 | other |
| Nueces Electric Cooperative | Cooperative | 113.5 | 68 | -57.4 | 1.06 | 74 | IEEE 1366 |
| San Patricio Electric Coop Inc | Cooperative | 240.2 | 27 | +40.5 | 2.20 | 20 | IEEE 1366 |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

No Medicare-certified hospital in this county.

## Commitments

No vendor commitments recorded for this county yet. The ledger format is in `r56/commitments/`.

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
