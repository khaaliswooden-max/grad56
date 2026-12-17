# Hardeman County, Texas: R56 scorecard

FIPS 48197 · RUCC 2023 code 9 · peer cohort `RUCC9-South` · population 3,292 (Census PEP vintage 2025 (July 1, 2025); -7.2% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 148.5 | 8 | — | +129.5 |
| Upload speed, measured | 46.6 | 12 | — | +40.5 |
| Latency, measured | 29.0 | 29 | — | -14.0 |
| Tests at 100/20 Mbps or better | 38% | 9 | — | +38 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 99% | 82 | +56 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 1% | 81 | -52 pts |
| Fiber to the home | 35% | 18 | +5 pts |
| Gigabit available (1,000/100) | 35% | 19 | +5 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| Santa Rosa Telephone Cooperative, Inc. | 99% |
| AMG Technology Investment Group LLC | 96% |
| Verizon Communications Inc. | 69% |
| Hilliary Communications, LLC | 66% |
| T-Mobile USA, Inc. | 63% |
| AT&T Inc. | 24% |
| Optimum Communications | 20% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AEP Texas North Company | Investor Owned | 105.9 | 51 | +3.3 | 1.23 | 31 | IEEE 1366 |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

| Hospital | Type | Emergency | Stars | Percentile in type | Measures worse than national | Stars by year, 2019 to now |
| --- | --- | --- | --- | --- | --- | --- |
| Hardeman County Memorial Hospital (Quanah) | Critical Access Hospitals | Yes | not rated | — | 0 | not rated |

## Commitments

Dated, sourced promises from public documents, scored when due. Status is computed from the ledger rules in `r56/commitments/schema.yaml`.

| Vendor | Kind | Promise | Due | Delivered | Status | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Blue Summit II Wind, LLC | Chapter 313 | 2 qualified jobs committed in the application | 2019-01-01 | 3 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1246) |
| Blue Summit II Wind, LLC | Chapter 313 | $117,480,000 qualified investment proposed in the application | 2019-01-01 | $113,546,861 | partial | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1246) |
| Blue Summit III Wind, LLC | Chapter 313 | 2 qualified jobs committed in the application | 2020-01-01 | 2 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1245) |
| Blue Summit III Wind, LLC | Chapter 313 | $60,500,000 qualified investment proposed in the application | 2020-01-01 | $93,868,266 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1245) |
| Blue Summit III Wind, LLC | Chapter 313 | 3 qualified jobs committed in the application | 2020-01-01 | 3 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1322) |
| Blue Summit III Wind, LLC | Chapter 313 | $126,500,000 qualified investment proposed in the application | 2020-01-01 | $159,829,750 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1322) |
| Quanah Solar, LLC | Chapter 313 | 2 qualified jobs committed in the application | 2025-01-01 | 0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1575) |
| Quanah Solar, LLC | Chapter 313 | $20,000,000 qualified investment proposed in the application | 2025-01-01 | $0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1575) |
| Taabe Solar, LLC | Chapter 313 | 3 qualified jobs committed in the application | 2028-01-01 | 0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1810) |
| Taabe Solar, LLC | Chapter 313 | $25,000,000 qualified investment proposed in the application | 2028-01-01 | $0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1810) |

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
