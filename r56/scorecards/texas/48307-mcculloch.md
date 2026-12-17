# McCulloch County, Texas: R56 scorecard

FIPS 48307 · RUCC 2023 code 9 · peer cohort `RUCC9-South` · population 7,472 (Census PEP vintage 2025 (July 1, 2025); -2.1% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 289.8 | 58 | +50.1 | +279.4 |
| Upload speed, measured | 173.6 | 49 | -38.3 | +169.5 |
| Latency, measured | 22.1 | 51 | +1.3 | -20.9 |
| Tests at 100/20 Mbps or better | 72% | 51 | -2 pts | +72 pts |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Oncor Electric Delivery Company LLC | Investor Owned | 66.6 | 79 | -0.7 | 0.72 | 71 | other |
| AEP Texas North Company | Investor Owned | 105.9 | 51 | +3.3 | 1.23 | 31 | IEEE 1366 |
| Central Texas Elec Coop, Inc | Cooperative | 192.6 | 39 | +62.7 | 1.82 | 41 | IEEE 1366 |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

| Hospital | Type | Emergency | Stars | Percentile in type | Measures worse than national |
| --- | --- | --- | --- | --- | --- |
| Heart Of Texas Memorial Hospital (Brady) | Critical Access Hospitals | Yes | not rated | — | 0 |

## Commitments

Dated, sourced promises from public documents, scored when due. Status is computed from the ledger rules in `r56/commitments/schema.yaml`.

| Vendor | Kind | Promise | Due | Delivered | Status | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Rattlesnake Power, LLC | chapter 313 | 1 qualified jobs committed in the application | 2018-01-01 | 1 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1096) |
| Rattlesnake Power, LLC | chapter 313 | $37,324,000 qualified investment proposed in the application | 2018-01-01 | $31,839,088 | partial | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1096) |
| Rattlesnake Power, LLC | chapter 313 | 4 qualified jobs committed in the application | 2018-01-01 | 4 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1101) |
| Rattlesnake Power, LLC | chapter 313 | $20,000,000 qualified investment proposed in the application | 2018-01-01 | $147,455,246 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1101) |
| Heart of Texas Wind, LLC | chapter 313 | 4 qualified jobs committed in the application | 2020-01-01 | 5 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1129) |
| Heart of Texas Wind, LLC | chapter 313 | $182,250,000 qualified investment proposed in the application | 2020-01-01 | $183,303,489 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1129) |

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
