# Brewster County, Texas: R56 scorecard

FIPS 48043 · RUCC 2023 code 7 · peer cohort `RUCC7-South` · population 9,458 (Census PEP vintage 2025 (July 1, 2025); -0.9% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 180.2 | 3 | +22.8 | +148.6 |
| Upload speed, measured | 90.2 | 17 | -4.0 | +84.2 |
| Latency, measured | 38.3 | 5 | +1.2 | -7.1 |
| Tests at 100/20 Mbps or better | 49% | 3 | +0 pts | +49 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 96% | 68 | +23 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 4% | 55 | -19 pts |
| Fiber to the home | 77% | 69 | +40 pts |
| Gigabit available (1,000/100) | 77% | 60 | +40 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| Nevill Holdings, Inc. | 100% |
| Neu Ventures, Inc. | 63% |
| Verizon Communications Inc. | 54% |
| T-Mobile USA, Inc. | 54% |
| AT&T Inc. | 18% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AEP Texas North Company | Investor Owned | 105.9 | 51 | +3.3 | 1.23 | 31 | IEEE 1366 |
| Rio Grande Electric Coop, Inc | Cooperative | 134.4 | 48 | -98.9 | — | — | IEEE 1366 |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

| Hospital | Type | Emergency | Stars | Percentile in type | Measures worse than national | Stars by year, 2019 to now |
| --- | --- | --- | --- | --- | --- | --- |
| Big Bend Regional Medical Center (Alpine) | Critical Access Hospitals | Yes | not rated | — | 0 | 4 → 4 → 3 → — → — → — → — → — |

## Commitments

Dated, sourced promises from public documents, scored when due. Status is computed from the ledger rules in `r56/commitments/schema.yaml`.

| Vendor | Kind | Promise | Due | Delivered | Status | Source |
| --- | --- | --- | --- | --- | --- | --- |
| SolaireHolman 1 LLC | Chapter 313 | 1 qualified jobs committed in the application | 2017-01-01 | 1 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1025) |
| SolaireHolman 1 LLC | Chapter 313 | $160,000,000 qualified investment proposed in the application | 2017-01-01 | $89,917,282 | missed | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1025) |

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
