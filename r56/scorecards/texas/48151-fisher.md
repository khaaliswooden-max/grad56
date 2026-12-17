# Fisher County, Texas: R56 scorecard

FIPS 48151 · RUCC 2023 code 8 · peer cohort `RUCC8-South` · population 3,692 (Census PEP vintage 2025 (July 1, 2025); +0.5% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 184.8 | 10 | -5.0 | +170.0 |
| Upload speed, measured | 71.3 | 14 | +19.1 | +68.4 |
| Latency, measured | 27.7 | 26 | +2.7 | -29.2 |
| Tests at 100/20 Mbps or better | 64% | 29 | +21 pts | +64 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 55% | 8 | +13 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 36% | 5 | -19 pts |
| Fiber to the home | 8% | 4 | -2 pts |
| Gigabit available (1,000/100) | 8% | 5 | -2 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| T-Mobile USA, Inc. | 29% |
| Optimum Communications | 28% |
| AT&T Inc. | 26% |
| Alenco Communications, Inc. | 8% |
| AMG Technology Investment Group LLC | 5% |
| Poka Lambro Telephone Cooperative, Inc. | 4% |
| Verizon Communications Inc. | 3% |
| Dialog Telecom, LLC | 1% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Oncor Electric Delivery Company LLC | Investor Owned | 66.6 | 79 | -0.7 | 0.72 | 71 | other |
| AEP Texas North Company | Investor Owned | 105.9 | 51 | +3.3 | 1.23 | 31 | IEEE 1366 |
| Taylor Electric Coop Inc - (TX) | Cooperative | 309.1 | 17 | +24.4 | 3.25 | 10 | IEEE 1366 |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

| Hospital | Type | Emergency | Stars | Percentile in type | Measures worse than national | Stars by year, 2019 to now |
| --- | --- | --- | --- | --- | --- | --- |
| Fisher County Hospital District (Rotan) | Critical Access Hospitals | Yes | not rated | — | 0 | not rated |

## Commitments

Dated, sourced promises from public documents, scored when due. Status is computed from the ledger rules in `r56/commitments/schema.yaml`.

| Vendor | Kind | Promise | Due | Delivered | Status | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Mesquite Star Special, LLC | Chapter 313 | 5 qualified jobs committed in the application | 2020-01-01 | 6 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1222) |
| Mesquite Star Special, LLC | Chapter 313 | $209,968,500 qualified investment proposed in the application | 2020-01-01 | $218,277,354 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1222) |
| Mesquite Star Special, LLC | Chapter 313 | 4 qualified jobs committed in the application | 2020-01-01 | 9 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1223) |
| Mesquite Star Special, LLC | Chapter 313 | $179,013,500 qualified investment proposed in the application | 2020-01-01 | $189,428,480 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1223) |
| Amadeus Wind, LLC | Chapter 313 | 4 qualified jobs committed in the application | 2021-01-01 | 3 | missed | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1410) |
| Amadeus Wind, LLC | Chapter 313 | $206,936,650 qualified investment proposed in the application | 2021-01-01 | $259,464,940 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1410) |
| Hill County Wind Power Mesquite Star Phase II, LLC | Chapter 313 | 4 qualified jobs committed in the application | 2028-01-01 | 0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1910) |
| Hill County Wind Power Mesquite Star Phase II, LLC | Chapter 313 | $286,600,000 qualified investment proposed in the application | 2028-01-01 | $0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1910) |

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
