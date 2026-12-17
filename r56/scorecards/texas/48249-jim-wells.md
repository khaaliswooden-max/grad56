# Jim Wells County, Texas: R56 scorecard

FIPS 48249 · RUCC 2023 code 6 · peer cohort `RUCC6-South` · population 38,804 (Census PEP vintage 2025 (July 1, 2025); -0.2% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 296.4 | 32 | +0.7 | +229.8 |
| Upload speed, measured | 138.4 | 24 | +56.5 | +122.2 |
| Latency, measured | 17.5 | 59 | -15.3 | -54.6 |
| Tests at 100/20 Mbps or better | 61% | 12 | +2 pts | +55 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 99% | 88 | +4 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 1% | 88 | -2 pts |
| Fiber to the home | 47% | 32 | +21 pts |
| Gigabit available (1,000/100) | 47% | 26 | +22 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| Valley Telephone Cooperative, Inc. (TX) | 96% |
| Gtek Communications | 69% |
| Charter Communications | 63% |
| T-Mobile USA, Inc. | 56% |
| AT&T Inc. | 56% |
| Verizon Communications Inc. | 43% |
| Frontier Communications Corporation | 9% |
| Smartcom Telephone, LLC | 3% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AEP Texas Central Company | Investor Owned | 154.9 | 24 | +5.3 | 1.55 | 21 | IEEE 1366 |
| Nueces Electric Cooperative | Cooperative | 113.5 | 68 | -57.4 | 1.06 | 74 | IEEE 1366 |
| San Patricio Electric Coop Inc | Cooperative | 240.2 | 27 | +40.5 | 2.20 | 20 | IEEE 1366 |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

| Hospital | Type | Emergency | Stars | Percentile in type | Measures worse than national | Stars by year, 2019 to now |
| --- | --- | --- | --- | --- | --- | --- |
| Christus Spohn Hospital Alice (Alice) | Acute Care Hospitals | Yes | 3 | 44 | 1 | 3 → 4 → 3 → 5 → 4 → 4 → 5 → 3 |

## Commitments

Dated, sourced promises from public documents, scored when due. Status is computed from the ledger rules in `r56/commitments/schema.yaml`.

| Vendor | Kind | Promise | Due | Delivered | Status | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Enbridge Solar (Orange Grove), LLC | Chapter 313 | 1 qualified jobs committed in the application | 2025-01-01 | 0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1607) |
| Enbridge Solar (Orange Grove), LLC | Chapter 313 | $129,700,000 qualified investment proposed in the application | 2025-01-01 | $0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1607) |
| Monarch Energy Development LLC | Chapter 313 | 1 qualified jobs committed in the application | 2028-01-01 | 0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1941) |
| Monarch Energy Development LLC | Chapter 313 | $360,000,000 qualified investment proposed in the application | 2028-01-01 | $0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1941) |

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
