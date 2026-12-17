# Schleicher County, Texas: R56 scorecard

FIPS 48413 · RUCC 2023 code 8 · peer cohort `RUCC8-South` · population 2,245 (Census PEP vintage 2025 (July 1, 2025); -8.3% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 199.0 | 15 | +5.3 | +183.0 |
| Upload speed, measured | 85.6 | 17 | +3.5 | +84.1 |
| Latency, measured | 32.0 | 14 | +5.4 | -45.2 |
| Tests at 100/20 Mbps or better | 57% | 18 | +6 pts | +57 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 81% | 32 | +80 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 18% | 21 | -78 pts |
| Fiber to the home | 44% | 27 | +44 pts |
| Gigabit available (1,000/100) | 71% | 53 | +71 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| AMG Technology Investment Group LLC | 80% |
| VGI Technology, Inc. | 79% |
| Hill Country Telephone Cooperative, Inc. | 65% |
| T-Mobile USA, Inc. | 53% |
| Frontier Communications Corporation | 49% |
| AT&T Inc. | 21% |
| PowerNet Wireless | 3% |
| Verizon Communications Inc. | 3% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Pedernales Electric Coop, Inc | Cooperative | 78.2 | 66 | +20.8 | 1.10 | 62 | IEEE 1366 |
| AEP Texas North Company | Investor Owned | 105.9 | 51 | +3.3 | 1.23 | 31 | IEEE 1366 |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

| Hospital | Type | Emergency | Stars | Percentile in type | Measures worse than national | Stars by year, 2019 to now |
| --- | --- | --- | --- | --- | --- | --- |
| Schleicher County Medical Center (Eldorado) | Critical Access Hospitals | No | not rated | — | 0 | not rated |

## Commitments

Dated, sourced promises from public documents, scored when due. Status is computed from the ledger rules in `r56/commitments/schema.yaml`.

| Vendor | Kind | Promise | Due | Delivered | Status | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Live Oak Wind Project LLC | Chapter 313 | 5 qualified jobs committed in the application | 2019-01-01 | 11 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1167) |
| Live Oak Wind Project LLC | Chapter 313 | $284,650,000 qualified investment proposed in the application | 2019-01-01 | $284,650,000 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1167) |
| Mittel Rockefeller Solar LLC | Chapter 313 | 2 qualified jobs committed in the application | 2026-01-01 | 0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1773) |
| Mittel Rockefeller Solar LLC | Chapter 313 | $327,060,000 qualified investment proposed in the application | 2026-01-01 | $0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1773) |
| Union Carbide Corporation | Chapter 313 | 10 qualified jobs committed in the application | 2026-01-01 | 0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1967) |
| Union Carbide Corporation | Chapter 313 | $235,000,000 qualified investment proposed in the application | 2026-01-01 | $0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1967) |
| Cold Creek Solar LLC | Chapter 313 | 1 qualified jobs committed in the application | 2029-01-01 | 0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1946) |
| Cold Creek Solar LLC | Chapter 313 | $527,000,000 qualified investment proposed in the application | 2029-01-01 | $0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1946) |

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
