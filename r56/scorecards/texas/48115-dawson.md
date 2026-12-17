# Dawson County, Texas: R56 scorecard

FIPS 48115 · RUCC 2023 code 6 · peer cohort `RUCC6-South` · population 11,776 (Census PEP vintage 2025 (July 1, 2025); -5.5% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 296.2 | 32 | +25.3 | +248.7 |
| Upload speed, measured | 242.0 | 72 | -5.9 | +218.7 |
| Latency, measured | 12.5 | 88 | -2.0 | -17.3 |
| Tests at 100/20 Mbps or better | 86% | 76 | +4 pts | +86 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 100% | 97 | +2 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 0% | 97 | -2 pts |
| Fiber to the home | 98% | 98 | +6 pts |
| Gigabit available (1,000/100) | 98% | 98 | +6 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| Poka Lambro Telephone Cooperative, Inc. | 98% |
| Uniti Group Inc. | 77% |
| Verizon Communications Inc. | 71% |
| AT&T Inc. | 20% |
| T-Mobile USA, Inc. | 16% |
| Metronet Holdings, LLC | 2% |
| Wes-Tex Telephone Cooperative, Inc. | 2% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Oncor Electric Delivery Company LLC | Investor Owned | 66.6 | 79 | -0.7 | 0.72 | 71 | other |
| Southwestern Public Service Co | Investor Owned | 151.2 | 26 | +35.0 | 1.31 | 23 | IEEE 1366 |
| Lyntegar Electric Coop, Inc | Cooperative | 266.9 | 21 | +82.4 | — | — | IEEE 1366 |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

| Hospital | Type | Emergency | Stars | Percentile in type | Measures worse than national | Stars by year, 2019 to now |
| --- | --- | --- | --- | --- | --- | --- |
| Medical Arts Hospital (Lamesa) | Acute Care Hospitals | Yes | not rated | — | 0 | not rated |

## Commitments

Dated, sourced promises from public documents, scored when due. Status is computed from the ledger rules in `r56/commitments/schema.yaml`.

| Vendor | Kind | Promise | Due | Delivered | Status | Source |
| --- | --- | --- | --- | --- | --- | --- |
| MESQUITE CREEK WIND, LLC | Chapter 313 | 6 qualified jobs committed in the application | 2016-01-01 | 10 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=316) |
| MESQUITE CREEK WIND, LLC | Chapter 313 | $299,200,000 qualified investment proposed in the application | 2016-01-01 | $250,841,789 | partial | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=316) |
| BNB Lamesa Solar, LLC | Chapter 313 | 2 qualified jobs committed in the application | 2017-01-01 | 3 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1033) |
| BNB Lamesa Solar, LLC | Chapter 313 | $162,846,000 qualified investment proposed in the application | 2017-01-01 | $144,621,000 | partial | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1033) |
| TREX US GREEN HOLLY LLC | Chapter 313 | 2 qualified jobs committed in the application | 2025-01-01 | 0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1708) |
| TREX US GREEN HOLLY LLC | Chapter 313 | $25,000,000 qualified investment proposed in the application | 2025-01-01 | $170,000,000 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1708) |
| TREX US RED HOLLY, LLC | Chapter 313 | $25,000,000 qualified investment proposed in the application | 2025-01-01 | $120,000,000 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1709) |

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
