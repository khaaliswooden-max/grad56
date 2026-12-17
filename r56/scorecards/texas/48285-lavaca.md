# Lavaca County, Texas: R56 scorecard

FIPS 48285 · RUCC 2023 code 8 · peer cohort `RUCC8-South` · population 20,651 (Census PEP vintage 2025 (July 1, 2025); +1.5% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 243.1 | 28 | +58.4 | +192.5 |
| Upload speed, measured | 157.1 | 33 | +57.9 | +142.2 |
| Latency, measured | 28.2 | 24 | -5.6 | -41.9 |
| Tests at 100/20 Mbps or better | 65% | 31 | -0 pts | +62 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 92% | 61 | +48 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 6% | 56 | -8 pts |
| Fiber to the home | 46% | 29 | +30 pts |
| Gigabit available (1,000/100) | 46% | 29 | +30 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| Guadalupe Valley Electric Cooperative, Inc. | 91% |
| T-Mobile USA, Inc. | 55% |
| Verizon Communications Inc. | 39% |
| AT&T Inc. | 37% |
| TISD, Inc. | 34% |
| Cable One, Inc. | 14% |
| Charter Communications | 14% |
| AMG Technology Investment Group LLC | 14% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Guadalupe Valley Elec Coop Inc | Cooperative | 119.6 | 44 | -12.4 | 1.70 | 31 | IEEE 1366 |
| San Bernard Electric Coop, Inc | Cooperative | 110.0 | 69 | -52.5 | 1.18 | 70 | IEEE 1366 |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

| Hospital | Type | Emergency | Stars | Percentile in type | Measures worse than national | Stars by year, 2019 to now |
| --- | --- | --- | --- | --- | --- | --- |
| Lavaca Medical Center (Hallettsville) | Critical Access Hospitals | Yes | 4 | 72 | 0 | — → 5 → 5 → — → — → — → — → 4 |
| Yoakum Community Hospital (Yoakum) | Critical Access Hospitals | Yes | 3 | 41 | 0 | 3 → 3 → 3 → 3 → — → — → — → 3 |

## Commitments

Dated, sourced promises from public documents, scored when due. Status is computed from the ledger rules in `r56/commitments/schema.yaml`.

| Vendor | Kind | Promise | Due | Delivered | Status | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Enterprise Hydrocarbons LP | Chapter 313 | 20 qualified jobs committed in the application | 2014-01-01 | 28 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=187) |
| Enterprise Hydrocarbons LP | Chapter 313 | $550,000,000 qualified investment proposed in the application | 2014-01-01 | $550,000,000 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=187) |

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
