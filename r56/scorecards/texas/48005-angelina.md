# Angelina County, Texas: R56 scorecard

FIPS 48005 · RUCC 2023 code 5 · peer cohort `RUCC5-South` · population 88,154 (Census PEP vintage 2025 (July 1, 2025); +1.9% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 350.0 | 43 | +89.4 | +238.2 |
| Upload speed, measured | 195.1 | 52 | +62.3 | +175.8 |
| Latency, measured | 14.9 | 62 | -6.9 | -11.3 |
| Tests at 100/20 Mbps or better | 76% | 29 | +7 pts | +33 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 76% | 5 | +16 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 16% | 5 | -14 pts |
| Fiber to the home | 52% | 33 | +21 pts |
| Gigabit available (1,000/100) | 52% | 24 | +21 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| Fidium Holdings, LLC | 61% |
| Optimum Communications | 60% |
| T-Mobile USA, Inc. | 60% |
| AT&T Inc. | 34% |
| Verizon Communications Inc. | 16% |
| Charter Communications | 13% |
| Uniti Group Inc. | 12% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Oncor Electric Delivery Company LLC | Investor Owned | 66.6 | 79 | -0.7 | 0.72 | 71 | other |
| Sam Houston Electric Coop Inc | Cooperative | 347.0 | 13 | -31.0 | — | — | IEEE 1366 |
| Jasper-Newton Elec Coop, Inc | Cooperative | 697.3 | 2 | -814.5 | 5.90 | 1 | IEEE 1366 |
| Houston County Elec Coop Inc | Cooperative | 194.8 | 38 | -34.2 | 2.45 | 23 | other |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

| Hospital | Type | Emergency | Stars | Percentile in type | Measures worse than national | Stars by year, 2019 to now |
| --- | --- | --- | --- | --- | --- | --- |
| Chi St Lukes Health Memorial Lufkin (Lufkin) | Acute Care Hospitals | Yes | 2 | 17 | 2 | 1 → 3 → 3 → 2 → 2 → 3 → 3 → 2 |
| Oceans Behavioral Hospital Of Lufkin Llc (Lufkin) | Psychiatric | No | not rated | — | 0 | not rated |
| Woodland Heights Medical Center (Lufkin) | Acute Care Hospitals | Yes | 3 | 44 | 1 | 4 → 4 → 3 → 3 → 3 → 4 → 3 → 3 |

## Commitments

Dated, sourced promises from public documents, scored when due. Status is computed from the ledger rules in `r56/commitments/schema.yaml`.

| Vendor | Kind | Promise | Due | Delivered | Status | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Azalea Springs Solar Park LLC | Chapter 313 | 3 qualified jobs committed in the application | 2025-01-01 | 0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1582) |
| Azalea Springs Solar Park LLC | Chapter 313 | $199,421,053 qualified investment proposed in the application | 2025-01-01 | $2,000,000 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1582) |

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
