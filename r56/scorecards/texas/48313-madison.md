# Madison County, Texas: R56 scorecard

FIPS 48313 · RUCC 2023 code 8 · peer cohort `RUCC8-South` · population 14,226 (Census PEP vintage 2025 (July 1, 2025); +5.7% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 278.9 | 43 | +78.2 | +266.6 |
| Upload speed, measured | 165.8 | 36 | +40.1 | +162.2 |
| Latency, measured | 21.3 | 45 | -32.1 | -51.6 |
| Tests at 100/20 Mbps or better | 66% | 32 | +5 pts | +66 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 81% | 33 | +10 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 11% | 34 | -15 pts |
| Fiber to the home | 54% | 38 | +32 pts |
| Gigabit available (1,000/100) | 55% | 37 | +33 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| AMG Technology Investment Group LLC | 61% |
| MSEC Communications, LLC | 54% |
| T-Mobile USA, Inc. | 43% |
| Mega Broadband Investments Holdings, LLC | 35% |
| Verizon Communications Inc. | 26% |
| AT&T Inc. | 23% |
| Uniti Group Inc. | 13% |
| Wi-Fiber, Inc. | 1% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Entergy Texas Inc. | Investor Owned | 304.5 | 9 | -0.3 | 2.22 | 7 | IEEE 1366 |
| Mid-South Electric Coop Assn | Cooperative | 118.0 | 66 | +17.0 | 1.21 | 69 | other |
| Houston County Elec Coop Inc | Cooperative | 194.8 | 38 | -34.2 | 2.45 | 23 | other |
| Navasota Valley Elec Coop, Inc | Cooperative | 472.8 | 8 | -374.0 | 4.12 | 5 | IEEE 1366 |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

| Hospital | Type | Emergency | Stars | Percentile in type | Measures worse than national | Stars by year, 2019 to now |
| --- | --- | --- | --- | --- | --- | --- |
| Madison St Joseph Health Center (Madisonville) | Critical Access Hospitals | Yes | not rated | — | 0 | not rated |

## Commitments

Dated, sourced promises from public documents, scored when due. Status is computed from the ledger rules in `r56/commitments/schema.yaml`.

| Vendor | Kind | Promise | Due | Delivered | Status | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Hollow Branch Creek Solar, LLC | Chapter 313 | 2 qualified jobs committed in the application | 2028-01-01 | 0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1732) |
| Hollow Branch Creek Solar, LLC | Chapter 313 | $317,500,000 qualified investment proposed in the application | 2028-01-01 | $0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1732) |
| Hollow Branch Creek Solar, LLC | Chapter 313 | 2 qualified jobs committed in the application | 2028-01-01 | 0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1746) |
| Hollow Branch Creek Solar, LLC | Chapter 313 | $40,000,000 qualified investment proposed in the application | 2028-01-01 | $0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1746) |
| Savannah Oaks Solar Project, LLC | Chapter 313 | 1 qualified jobs committed in the application | 2029-01-01 | 0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1733) |
| Savannah Oaks Solar Project, LLC | Chapter 313 | $20,000,000 qualified investment proposed in the application | 2029-01-01 | $0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1733) |
| Savannah Oaks Solar Project, LLC | Chapter 313 | 1 qualified jobs committed in the application | 2029-01-01 | 0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=2008) |
| Savannah Oaks Solar Project, LLC | Chapter 313 | $15,000,000 qualified investment proposed in the application | 2029-01-01 | $0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=2008) |

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
