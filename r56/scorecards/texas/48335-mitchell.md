# Mitchell County, Texas: R56 scorecard

FIPS 48335 · RUCC 2023 code 7 · peer cohort `RUCC7-South` · population 8,947 (Census PEP vintage 2025 (July 1, 2025); -0.5% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 222.7 | 14 | +38.2 | +207.8 |
| Upload speed, measured | 99.6 | 19 | +3.6 | +95.0 |
| Latency, measured | 25.7 | 27 | +2.2 | -22.3 |
| Tests at 100/20 Mbps or better | 59% | 10 | +6 pts | +59 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 85% | 30 | +37 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 11% | 24 | -33 pts |
| Fiber to the home | 59% | 41 | +15 pts |
| Gigabit available (1,000/100) | 62% | 39 | +18 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| AMG Technology Investment Group LLC | 76% |
| T-Mobile USA, Inc. | 65% |
| Metronet Holdings, LLC | 53% |
| Verizon Communications Inc. | 52% |
| JAB Wireless, Inc. | 40% |
| Optimum Communications | 36% |
| AT&T Inc. | 14% |
| Dialog Telecom, LLC | 12% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Oncor Electric Delivery Company LLC | Investor Owned | 66.6 | 79 | -0.7 | 0.72 | 71 | other |
| Taylor Electric Coop Inc - (TX) | Cooperative | 309.1 | 17 | +24.4 | 3.25 | 10 | IEEE 1366 |
| Concho Valley Elec Coop Inc | Cooperative | 363.9 | 12 | -25.9 | 3.73 | 6 | IEEE 1366 |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

| Hospital | Type | Emergency | Stars | Percentile in type | Measures worse than national | Stars by year, 2019 to now |
| --- | --- | --- | --- | --- | --- | --- |
| Mitchell County Hospital District (Colorado City) | Critical Access Hospitals | Yes | not rated | — | 0 | — → 3 → — → — → — → — → — → — |

## Commitments

Dated, sourced promises from public documents, scored when due. Status is computed from the ledger rules in `r56/commitments/schema.yaml`.

| Vendor | Kind | Promise | Due | Delivered | Status | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Mitchell Solar III LLC | Chapter 313 | 1 qualified jobs committed in the application | 2026-01-01 | 0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1880) |
| Mitchell Solar III LLC | Chapter 313 | $131,050,000 qualified investment proposed in the application | 2026-01-01 | $0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1880) |
| Mitchell Solar II LLC | Chapter 313 | 2 qualified jobs committed in the application | 2026-01-01 | 0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1881) |
| Mitchell Solar II LLC | Chapter 313 | $266,050,000 qualified investment proposed in the application | 2026-01-01 | $0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1881) |
| Mitchell Solar I LLC | Chapter 313 | 4 qualified jobs committed in the application | 2026-01-01 | 0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1882) |
| Mitchell Solar I LLC | Chapter 313 | $446,050,000 qualified investment proposed in the application | 2026-01-01 | $0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1882) |

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
