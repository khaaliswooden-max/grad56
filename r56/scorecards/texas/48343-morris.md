# Morris County, Texas: R56 scorecard

FIPS 48343 · RUCC 2023 code 8 · peer cohort `RUCC8-South` · population 12,133 (Census PEP vintage 2025 (July 1, 2025); +1.3% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 667.5 | 100 | +258.7 | +614.3 |
| Upload speed, measured | 612.3 | 100 | +321.4 | +605.8 |
| Latency, measured | 13.7 | 80 | -9.5 | -26.9 |
| Tests at 100/20 Mbps or better | 88% | 84 | +12 pts | +88 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 91% | 57 | +44 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 4% | 62 | -41 pts |
| Fiber to the home | 80% | 67 | +46 pts |
| Gigabit available (1,000/100) | 80% | 66 | +46 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| Verizon Communications Inc. | 63% |
| T-Mobile USA, Inc. | 55% |
| Uniti Group Inc. | 53% |
| AT&T Inc. | 46% |
| AMG Technology Investment Group LLC | 38% |
| Optimum Communications | 37% |
| Charter Communications | 31% |
| Peoples Telephone Cooperative | 5% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Southwestern Electric Power Co | Investor Owned | 311.7 | 8 | +76.9 | 2.63 | 2 | IEEE 1366 |
| Upshur Rural Elec Coop Corp | Cooperative | 714.4 | 2 | -534.2 | 4.74 | 2 | IEEE 1366 |
| Bowie-Cass Electric Coop, Inc | Cooperative | 1,021.8 | 1 | +649.0 | 2.99 | 14 | other |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

No Medicare-certified hospital in this county.

## Commitments

No vendor commitments recorded for this county yet. The ledger format is in `r56/commitments/`.

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
