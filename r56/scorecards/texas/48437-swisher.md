# Swisher County, Texas: R56 scorecard

FIPS 48437 · RUCC 2023 code 8 · peer cohort `RUCC8-South` · population 6,703 (Census PEP vintage 2025 (July 1, 2025); -3.9% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 229.7 | 23 | — | +129.1 |
| Upload speed, measured | 153.3 | 32 | — | +136.6 |
| Latency, measured | 13.8 | 79 | — | -4.1 |
| Tests at 100/20 Mbps or better | 71% | 40 | — | +65 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 100% | 90 | +6 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 0% | 90 | -0 pts |
| Fiber to the home | 99% | 94 | +10 pts |
| Gigabit available (1,000/100) | 99% | 94 | +99 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| Mid-Plains Rural Telephone Cooperative, Inc. | 99% |
| T-Mobile USA, Inc. | 61% |
| Verizon Communications Inc. | 57% |
| Optimum Communications | 48% |
| Uniti Group Inc. | 28% |
| Dialog Telecom, LLC | 11% |
| Innovative Financial Technologies LLC | 10% |
| Plains Internet, LLC | 8% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Southwestern Public Service Co | Investor Owned | 151.2 | 26 | +35.0 | 1.31 | 23 | IEEE 1366 |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

| Hospital | Type | Emergency | Stars | Percentile in type | Measures worse than national | Stars by year, 2019 to now |
| --- | --- | --- | --- | --- | --- | --- |
| Swisher Memorial Hospital (Tulia) | Critical Access Hospitals | No | not rated | — | 0 | — → 3 → — → — → — → — → — → — |

## Commitments

Dated, sourced promises from public documents, scored when due. Status is computed from the ledger rules in `r56/commitments/schema.yaml`.

| Vendor | Kind | Promise | Due | Delivered | Status | Source |
| --- | --- | --- | --- | --- | --- | --- |
| HECATE ENERGY FRYE SOLAR, LLC | Chapter 313 | $20,000,000 qualified investment proposed in the application | 2024-01-01 | $483,593,724 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1514) |
| HORNET SOLAR II, LLC | Chapter 313 | 1 qualified jobs committed in the application | 2025-01-01 | 0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1592) |
| HORNET SOLAR II, LLC | Chapter 313 | $252,533,750 qualified investment proposed in the application | 2025-01-01 | $0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1592) |
| HORNET SOLAR, LLC | Chapter 313 | 2 qualified jobs committed in the application | 2025-01-01 | 0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1593) |
| HORNET SOLAR, LLC | Chapter 313 | $252,533,750 qualified investment proposed in the application | 2025-01-01 | $24,869,184 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1593) |
| Swisher Solar Energy LLC | Chapter 313 | 1 qualified jobs committed in the application | 2026-01-01 | 0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1478) |
| Swisher Solar Energy LLC | Chapter 313 | $80,000,000 qualified investment proposed in the application | 2026-01-01 | $0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1478) |

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
