# Anderson County, Texas: R56 scorecard

FIPS 48001 · RUCC 2023 code 7 · peer cohort `RUCC7-South` · population 59,805 (Census PEP vintage 2025 (July 1, 2025); +3.2% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 395.8 | 84 | +143.7 | +361.4 |
| Upload speed, measured | 295.3 | 92 | +143.9 | +290.5 |
| Latency, measured | 20.2 | 53 | -26.2 | -58.7 |
| Tests at 100/20 Mbps or better | 81% | 58 | +16 pts | +81 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 75% | 10 | +30 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 17% | 12 | -33 pts |
| Fiber to the home | 66% | 48 | +46 pts |
| Gigabit available (1,000/100) | 66% | 42 | +46 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| Connect Holding II LLC | 59% |
| T-Mobile USA, Inc. | 51% |
| Zito West Holding, LLC | 41% |
| Verizon Communications Inc. | 39% |
| Charter Communications | 28% |
| East Texas Fiber Holdings LLC | 24% |
| AT&T Inc. | 22% |
| Uniti Group Inc. | 10% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Oncor Electric Delivery Company LLC | Investor Owned | 66.6 | 79 | -0.7 | 0.72 | 71 | other |
| Trinity Valley Elec Coop Inc | Cooperative | 142.0 | 54 | -125.3 | 1.98 | 35 | IEEE 1366 |
| Houston County Elec Coop Inc | Cooperative | 194.8 | 38 | -34.2 | 2.45 | 23 | other |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

| Hospital | Type | Emergency | Stars | Percentile in type | Measures worse than national | Stars by year, 2019 to now |
| --- | --- | --- | --- | --- | --- | --- |
| Palestine Regional Medical Center (Palestine) | Acute Care Hospitals | Yes | 1 | 3 | 1 | 2 → 2 → 4 → 4 → 2 → 2 → 2 → 1 |

## Commitments

Dated, sourced promises from public documents, scored when due. Status is computed from the ledger rules in `r56/commitments/schema.yaml`.

| Vendor | Kind | Promise | Due | Delivered | Status | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Skull Creek Solar, LLC | Chapter 313 | 1 qualified jobs committed in the application | 2025-01-01 | 0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1963) |
| Skull Creek Solar, LLC | Chapter 313 | $147,800,000 qualified investment proposed in the application | 2025-01-01 | $0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1963) |
| Neches Solar, LLC | Chapter 313 | 1 qualified jobs committed in the application | 2027-01-01 | 0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=2047) |
| Neches Solar, LLC | Chapter 313 | $426,000,000 qualified investment proposed in the application | 2027-01-01 | $0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=2047) |

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
