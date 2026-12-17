# Uvalde County, Texas: R56 scorecard

FIPS 48463 · RUCC 2023 code 6 · peer cohort `RUCC6-South` · population 24,963 (Census PEP vintage 2025 (July 1, 2025); +1.6% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 329.5 | 49 | +78.0 | +241.9 |
| Upload speed, measured | 162.1 | 34 | +63.2 | +147.8 |
| Latency, measured | 20.7 | 40 | -4.4 | -19.9 |
| Tests at 100/20 Mbps or better | 76% | 39 | +15 pts | +72 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 84% | 15 | +11 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 12% | 11 | -11 pts |
| Fiber to the home | 47% | 31 | +30 pts |
| Gigabit available (1,000/100) | 47% | 26 | +34 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| rNetworks, LLC | 91% |
| Charter Communications | 63% |
| T-Mobile USA, Inc. | 58% |
| AT&T Inc. | 49% |
| Lyte Fiber, LLC | 18% |
| VFN Holdings, Inc. | 18% |
| Valley Telephone Cooperative, Inc. (TX) | 13% |
| Hill Country Telephone Cooperative, Inc. | 9% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AEP Texas Central Company | Investor Owned | 154.9 | 24 | +5.3 | 1.55 | 21 | IEEE 1366 |
| Bandera Electric Coop, Inc | Cooperative | 55.1 | 89 | -6.6 | 0.59 | 92 | IEEE 1366 |
| Medina Electric Coop, Inc | Cooperative | 259.0 | 23 | +23.7 | 2.49 | 22 | IEEE 1366 |
| Rio Grande Electric Coop, Inc | Cooperative | 134.4 | 48 | -98.9 | — | — | IEEE 1366 |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

| Hospital | Type | Emergency | Stars | Percentile in type | Measures worse than national | Stars by year, 2019 to now |
| --- | --- | --- | --- | --- | --- | --- |
| Uvalde Memorial Hospital (Uvalde) | Critical Access Hospitals | Yes | 3 | 41 | 1 | 4 → 4 → 3 → 3 → 3 → — → 3 → 3 |

## Commitments

Dated, sourced promises from public documents, scored when due. Status is computed from the ledger rules in `r56/commitments/schema.yaml`.

| Vendor | Kind | Promise | Due | Delivered | Status | Source |
| --- | --- | --- | --- | --- | --- | --- |
| OCI Solar Power, LLC;CED Alamo 5, LLC | Chapter 313 | 2 qualified jobs committed in the application | 2017-01-01 | 9 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=350) |
| OCI Solar Power, LLC;CED Alamo 5, LLC | Chapter 313 | $51,000,000 qualified investment proposed in the application | 2017-01-01 | $179,479,530 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=350) |
| OCI Solar Power, LLC;CED Alamo 5, LLC | Chapter 313 | 2 qualified jobs committed in the application | 2017-01-01 | 9 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=351) |
| OCI Solar Power, LLC;CED Alamo 5, LLC | Chapter 313 | $51,000,000 qualified investment proposed in the application | 2017-01-01 | $75,520,471 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=351) |

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
