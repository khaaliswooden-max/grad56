# Jasper County, Texas: R56 scorecard

FIPS 48241 · RUCC 2023 code 6 · peer cohort `RUCC6-South` · population 33,075 (Census PEP vintage 2025 (July 1, 2025); +0.3% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 449.9 | 92 | +97.8 | +395.3 |
| Upload speed, measured | 324.8 | 94 | +102.0 | +318.6 |
| Latency, measured | 21.3 | 37 | -4.2 | -82.2 |
| Tests at 100/20 Mbps or better | 82% | 59 | +12 pts | +78 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 89% | 37 | +56 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 9% | 25 | -47 pts |
| Fiber to the home | 66% | 51 | +65 pts |
| Gigabit available (1,000/100) | 66% | 46 | +66 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| Charter Communications | 66% |
| T-Mobile USA, Inc. | 44% |
| AT&T Inc. | 39% |
| Cable One, Inc. | 29% |
| Verizon Communications Inc. | 24% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Entergy Texas Inc. | Investor Owned | 304.5 | 9 | -0.3 | 2.22 | 7 | IEEE 1366 |
| Sam Houston Electric Coop Inc | Cooperative | 347.0 | 13 | -31.0 | — | — | IEEE 1366 |
| Deep East Texas Elec Coop Inc | Cooperative | 1,119.0 | 1 | -77.4 | — | — | IEEE 1366 |
| Jasper-Newton Elec Coop, Inc | Cooperative | 697.3 | 2 | -814.5 | 5.90 | 1 | IEEE 1366 |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

| Hospital | Type | Emergency | Stars | Percentile in type | Measures worse than national | Stars by year, 2019 to now |
| --- | --- | --- | --- | --- | --- | --- |
| Christus Jasper Memorial Hospital (Jasper) | Acute Care Hospitals | Yes | 4 | 74 | 0 | 2 → 4 → 4 → — → 4 → — → 5 → 4 |

## Commitments

No vendor commitments recorded for this county yet. The ledger format is in `r56/commitments/`.

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
