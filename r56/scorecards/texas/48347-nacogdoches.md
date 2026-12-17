# Nacogdoches County, Texas: R56 scorecard

FIPS 48347 · RUCC 2023 code 5 · peer cohort `RUCC5-South` · population 66,035 (Census PEP vintage 2025 (July 1, 2025); +2.1% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 446.0 | 90 | +190.4 | +326.0 |
| Upload speed, measured | 303.6 | 90 | +201.8 | +279.4 |
| Latency, measured | 14.3 | 74 | -19.4 | -44.2 |
| Tests at 100/20 Mbps or better | 88% | 67 | +36 pts | +35 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 85% | 24 | +28 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 10% | 19 | -30 pts |
| Fiber to the home | 53% | 38 | +51 pts |
| Gigabit available (1,000/100) | 53% | 29 | +51 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| T-Mobile USA, Inc. | 66% |
| Optimum Communications | 59% |
| AT&T Inc. | 56% |
| Charter Communications | 21% |
| Metronet Holdings, LLC | 21% |
| Verizon Communications Inc. | 20% |
| Uniti Group Inc. | 5% |
| Fidium Holdings, LLC | 2% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Oncor Electric Delivery Company LLC | Investor Owned | 66.6 | 79 | -0.7 | 0.72 | 71 | other |
| Deep East Texas Elec Coop Inc | Cooperative | 1,119.0 | 1 | -77.4 | — | — | IEEE 1366 |
| Cherokee County Elec Coop Assn - (TX) | Cooperative | 483.4 | 7 | -147.8 | 4.27 | 4 | IEEE 1366 |
| Rusk County Electric Coop, Inc | Cooperative | 357.2 | 11 | -74.5 | — | — | IEEE 1366 |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

| Hospital | Type | Emergency | Stars | Percentile in type | Measures worse than national | Stars by year, 2019 to now |
| --- | --- | --- | --- | --- | --- | --- |
| Nacogdoches Medical Center (Nacogdoches) | Acute Care Hospitals | Yes | 3 | 44 | 1 | 3 → 4 → 4 → 2 → 2 → 2 → 3 → 3 |
| Nacogdoches Memorial Hospital (Nacogdoches) | Acute Care Hospitals | Yes | 2 | 17 | 2 | 2 → 3 → 3 → 4 → 2 → 1 → 1 → 2 |

## Commitments

No vendor commitments recorded for this county yet. The ledger format is in `r56/commitments/`.

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
