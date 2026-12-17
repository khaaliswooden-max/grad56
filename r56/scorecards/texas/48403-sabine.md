# Sabine County, Texas: R56 scorecard

FIPS 48403 · RUCC 2023 code 9 · peer cohort `RUCC9-South` · population 10,012 (Census PEP vintage 2025 (July 1, 2025); +1.1% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 388.8 | 85 | +120.1 | +371.8 |
| Upload speed, measured | 380.7 | 97 | +145.1 | +376.8 |
| Latency, measured | 20.6 | 57 | +1.3 | -58.9 |
| Tests at 100/20 Mbps or better | 90% | 91 | +10 pts | +90 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 67% | 24 | +45 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 20% | 27 | -47 pts |
| Fiber to the home | 55% | 36 | +51 pts |
| Gigabit available (1,000/100) | 55% | 36 | +53 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| Uniti Group Inc. | 86% |
| T-Mobile USA, Inc. | 43% |
| Texas Rural Internet, LLC | 21% |
| AT&T Inc. | 13% |
| Charter Communications | 12% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Deep East Texas Elec Coop Inc | Cooperative | 1,119.0 | 1 | -77.4 | — | — | IEEE 1366 |
| Jasper-Newton Elec Coop, Inc | Cooperative | 697.3 | 2 | -814.5 | 5.90 | 1 | IEEE 1366 |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

| Hospital | Type | Emergency | Stars | Percentile in type | Measures worse than national | Stars by year, 2019 to now |
| --- | --- | --- | --- | --- | --- | --- |
| Sabine County Hospital (Hemphill) | Critical Access Hospitals | Yes | not rated | — | 0 | not rated |

## Commitments

No vendor commitments recorded for this county yet. The ledger format is in `r56/commitments/`.

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
