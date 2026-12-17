# Zavala County, Texas: R56 scorecard

FIPS 48507 · RUCC 2023 code 7 · peer cohort `RUCC7-South` · population 9,037 (Census PEP vintage 2025 (July 1, 2025); -6.6% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 474.3 | 99 | +109.8 | +356.0 |
| Upload speed, measured | 86.3 | 12 | +5.5 | +77.1 |
| Latency, measured | 29.1 | 15 | -7.4 | -32.7 |
| Tests at 100/20 Mbps or better | 88% | 82 | +44 pts | +88 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 81% | 19 | +17 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 17% | 11 | -14 pts |
| Fiber to the home | 29% | 18 | +29 pts |
| Gigabit available (1,000/100) | 29% | 10 | +29 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| Charter Communications | 80% |
| T-Mobile USA, Inc. | 65% |
| AT&T Inc. | 23% |
| rNetworks, LLC | 14% |
| VFN Holdings, Inc. | 6% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AEP Texas Central Company | Investor Owned | 154.9 | 24 | +5.3 | 1.55 | 21 | IEEE 1366 |
| Medina Electric Coop, Inc | Cooperative | 259.0 | 23 | +23.7 | 2.49 | 22 | IEEE 1366 |
| Rio Grande Electric Coop, Inc | Cooperative | 134.4 | 48 | -98.9 | — | — | IEEE 1366 |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

No Medicare-certified hospital in this county.

## Commitments

No vendor commitments recorded for this county yet. The ledger format is in `r56/commitments/`.

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
