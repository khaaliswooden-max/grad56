# Van Zandt County, Texas: R56 scorecard

FIPS 48467 · RUCC 2023 code 8 · peer cohort `RUCC8-South` · population 66,130 (Census PEP vintage 2025 (July 1, 2025); +11.1% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 392.4 | 85 | +155.9 | +369.3 |
| Upload speed, measured | 294.5 | 87 | +149.6 | +287.5 |
| Latency, measured | 16.5 | 65 | -5.5 | -96.8 |
| Tests at 100/20 Mbps or better | 80% | 60 | +22 pts | +78 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 95% | 70 | +27 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 4% | 67 | -24 pts |
| Fiber to the home | 78% | 65 | +57 pts |
| Gigabit available (1,000/100) | 79% | 62 | +57 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| Peoples Telephone Cooperative | 71% |
| Point Broadband Fiber Holding, LLC | 65% |
| AMG Technology Investment Group LLC | 62% |
| Charter Communications | 58% |
| T-Mobile USA, Inc. | 49% |
| 3 Rooms Communications LLC | 42% |
| Verizon Communications Inc. | 24% |
| AT&T Inc. | 18% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Oncor Electric Delivery Company LLC | Investor Owned | 66.6 | 79 | -0.7 | 0.72 | 71 | other |
| Texas-New Mexico Power Co | Investor Owned | 118.9 | 39 | +0.6 | 1.33 | 22 | other |
| Southwestern Electric Power Co | Investor Owned | 311.7 | 8 | +76.9 | 2.63 | 2 | IEEE 1366 |
| Farmers Electric Coop, Inc - (TX) | Cooperative | 66.3 | 85 | +1.4 | 1.15 | 71 | IEEE 1366 |
| Trinity Valley Elec Coop Inc | Cooperative | 142.0 | 54 | -125.3 | 1.98 | 35 | IEEE 1366 |
| Wood County Electric Coop, Inc | Cooperative | 575.9 | 4 | -476.0 | 1.30 | 64 | IEEE 1366 |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

No Medicare-certified hospital in this county.

## Commitments

No vendor commitments recorded for this county yet. The ledger format is in `r56/commitments/`.

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
