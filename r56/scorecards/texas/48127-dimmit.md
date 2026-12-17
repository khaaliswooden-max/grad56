# Dimmit County, Texas: R56 scorecard

FIPS 48127 · RUCC 2023 code 7 · peer cohort `RUCC7-South` · population 8,024 (Census PEP vintage 2025 (July 1, 2025); -6.9% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 283.6 | 28 | -44.2 | +148.4 |
| Upload speed, measured | 30.4 | 1 | +8.6 | +19.7 |
| Latency, measured | 30.2 | 14 | -21.2 | -16.0 |
| Tests at 100/20 Mbps or better | 67% | 24 | +9 pts | +64 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 74% | 8 | +11 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 19% | 7 | -15 pts |
| Fiber to the home | 1% | 1 | +1 pts |
| Gigabit available (1,000/100) | 1% | 1 | +1 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| Charter Communications | 65% |
| Verizon Communications Inc. | 54% |
| T-Mobile USA, Inc. | 54% |
| AT&T Inc. | 20% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AEP Texas Central Company | Investor Owned | 154.9 | 24 | +5.3 | 1.55 | 21 | IEEE 1366 |
| Medina Electric Coop, Inc | Cooperative | 259.0 | 23 | +23.7 | 2.49 | 22 | IEEE 1366 |
| Rio Grande Electric Coop, Inc | Cooperative | 134.4 | 48 | -98.9 | — | — | IEEE 1366 |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

| Hospital | Type | Emergency | Stars | Percentile in type | Measures worse than national | Stars by year, 2019 to now |
| --- | --- | --- | --- | --- | --- | --- |
| Dimmit Regional Hospital (Carrizo Springs) | Critical Access Hospitals | Yes | not rated | — | 0 | not rated |

## Commitments

Dated, sourced promises from public documents, scored when due. Status is computed from the ledger rules in `r56/commitments/schema.yaml`.

| Vendor | Kind | Promise | Due | Delivered | Status | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Shakes Solar, LLC | Chapter 313 | 3 qualified jobs committed in the application | 2021-01-01 | 3 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1297) |
| Shakes Solar, LLC | Chapter 313 | $182,000,000 qualified investment proposed in the application | 2021-01-01 | $231,136,332 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1297) |

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
