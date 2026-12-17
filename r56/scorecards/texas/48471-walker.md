# Walker County, Texas: R56 scorecard

FIPS 48471 · RUCC 2023 code 4 · peer cohort `RUCC4-South` · population 83,842 (Census PEP vintage 2025 (July 1, 2025); +9.7% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 370.8 | 47 | +46.0 | +262.5 |
| Upload speed, measured | 239.6 | 72 | +33.6 | +205.6 |
| Latency, measured | 16.6 | 61 | -3.6 | -30.4 |
| Tests at 100/20 Mbps or better | 82% | 34 | +0 pts | +38 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 83% | 7 | +19 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 13% | 6 | -11 pts |
| Fiber to the home | 50% | 38 | +21 pts |
| Gigabit available (1,000/100) | 50% | 32 | +21 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| T-Mobile USA, Inc. | 54% |
| AT&T Inc. | 53% |
| Optimum Communications | 52% |
| Verizon Communications Inc. | 27% |
| MSEC Communications, LLC | 21% |
| AMG Technology Investment Group LLC | 20% |
| Comcast Corporation | 13% |
| Uniti Group Inc. | 4% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Entergy Texas Inc. | Investor Owned | 304.5 | 9 | -0.3 | 2.22 | 7 | IEEE 1366 |
| Sam Houston Electric Coop Inc | Cooperative | 347.0 | 13 | -31.0 | — | — | IEEE 1366 |
| Mid-South Electric Coop Assn | Cooperative | 118.0 | 66 | +17.0 | 1.21 | 69 | other |
| Houston County Elec Coop Inc | Cooperative | 194.8 | 38 | -34.2 | 2.45 | 23 | other |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

| Hospital | Type | Emergency | Stars | Percentile in type | Measures worse than national | Stars by year, 2019 to now |
| --- | --- | --- | --- | --- | --- | --- |
| Huntsville Memorial Hospital (Huntsville) | Acute Care Hospitals | Yes | 2 | 17 | 0 | 1 → 1 → 1 → 1 → 1 → 3 → 3 → 2 |

## Commitments

No vendor commitments recorded for this county yet. The ledger format is in `r56/commitments/`.

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
