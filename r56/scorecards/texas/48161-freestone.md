# Freestone County, Texas: R56 scorecard

FIPS 48161 · RUCC 2023 code 9 · peer cohort `RUCC9-South` · population 20,811 (Census PEP vintage 2025 (July 1, 2025); +7.1% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 207.6 | 27 | +3.5 | +182.3 |
| Upload speed, measured | 114.7 | 30 | -7.3 | +108.9 |
| Latency, measured | 19.8 | 58 | -11.2 | -78.0 |
| Tests at 100/20 Mbps or better | 53% | 24 | +3 pts | +53 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 67% | 24 | +4 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 23% | 23 | -9 pts |
| Fiber to the home | 22% | 8 | +8 pts |
| Gigabit available (1,000/100) | 25% | 13 | +12 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| AMG Technology Investment Group LLC | 48% |
| Uniti Group Inc. | 45% |
| T-Mobile USA, Inc. | 41% |
| Mega Broadband Investments Holdings, LLC | 34% |
| Verizon Communications Inc. | 31% |
| AT&T Inc. | 23% |
| 1stel, Inc. | 8% |
| Charter Communications | 8% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Oncor Electric Delivery Company LLC | Investor Owned | 66.6 | 79 | -0.7 | 0.72 | 71 | other |
| Houston County Elec Coop Inc | Cooperative | 194.8 | 38 | -34.2 | 2.45 | 23 | other |
| Navasota Valley Elec Coop, Inc | Cooperative | 472.8 | 8 | -374.0 | 4.12 | 5 | IEEE 1366 |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

| Hospital | Type | Emergency | Stars | Percentile in type | Measures worse than national | Stars by year, 2019 to now |
| --- | --- | --- | --- | --- | --- | --- |
| Freestone Medical Center (Fairfield) | Acute Care Hospitals | Yes | not rated | — | 0 | 4 → 3 → 3 → — → — → — → — → — |

## Commitments

Dated, sourced promises from public documents, scored when due. Status is computed from the ledger rules in `r56/commitments/schema.yaml`.

| Vendor | Kind | Promise | Due | Delivered | Status | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Bar C Solar LLC | Chapter 313 | 1 qualified jobs committed in the application | 2024-01-01 | 0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1674) |
| Bar C Solar LLC | Chapter 313 | $20,000,000 qualified investment proposed in the application | 2024-01-01 | $0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1674) |
| Tehuacana Creek Solar,LLC | Chapter 313 | 2 qualified jobs committed in the application | 2028-01-01 | 0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1786) |
| Tehuacana Creek Solar,LLC | Chapter 313 | $374,500,000 qualified investment proposed in the application | 2028-01-01 | $0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1786) |
| Core Solar Land Holdings I, LLC | Chapter 313 | 2 qualified jobs committed in the application | 2028-01-01 | 0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1819) |
| Core Solar Land Holdings I, LLC | Chapter 313 | $450,000,000 qualified investment proposed in the application | 2028-01-01 | $0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1819) |

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
