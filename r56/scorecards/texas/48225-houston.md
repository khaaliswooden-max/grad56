# Houston County, Texas: R56 scorecard

FIPS 48225 · RUCC 2023 code 7 · peer cohort `RUCC7-South` · population 22,316 (Census PEP vintage 2025 (July 1, 2025); +1.1% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 359.3 | 67 | +104.4 | +344.9 |
| Upload speed, measured | 280.0 | 84 | +109.1 | +275.7 |
| Latency, measured | 31.4 | 11 | -3.7 | -131.8 |
| Tests at 100/20 Mbps or better | 68% | 30 | +14 pts | +68 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 73% | 3 | +35 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 22% | 5 | -31 pts |
| Fiber to the home | 61% | 43 | +46 pts |
| Gigabit available (1,000/100) | 61% | 35 | +46 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| Uniti Group Inc. | 72% |
| T-Mobile USA, Inc. | 46% |
| Charter Communications | 39% |
| AT&T Inc. | 29% |
| Mega Broadband Investments Holdings, LLC | 29% |
| Benton Ridge Telephone Company | 24% |
| Verizon Communications Inc. | 19% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Oncor Electric Delivery Company LLC | Investor Owned | 66.6 | 79 | -0.7 | 0.72 | 71 | other |
| Entergy Texas Inc. | Investor Owned | 304.5 | 9 | -0.3 | 2.22 | 7 | IEEE 1366 |
| Houston County Elec Coop Inc | Cooperative | 194.8 | 38 | -34.2 | 2.45 | 23 | other |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

| Hospital | Type | Emergency | Stars | Percentile in type | Measures worse than national | Stars by year, 2019 to now |
| --- | --- | --- | --- | --- | --- | --- |
| Crockett Medical Center (Crockett) | Critical Access Hospitals | Yes | not rated | — | 0 | not rated |

## Commitments

Dated, sourced promises from public documents, scored when due. Status is computed from the ledger rules in `r56/commitments/schema.yaml`.

| Vendor | Kind | Promise | Due | Delivered | Status | Source |
| --- | --- | --- | --- | --- | --- | --- |
| ETC Texas Pipeline, LTD | Chapter 313 | 10 qualified jobs committed in the application | 2016-01-01 | 10 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1044) |
| ETC Texas Pipeline, LTD | Chapter 313 | $105,000,000 qualified investment proposed in the application | 2016-01-01 | $95,000,000 | partial | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1044) |

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
