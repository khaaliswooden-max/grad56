# Brooks County, Texas: R56 scorecard

FIPS 48047 · RUCC 2023 code 9 · peer cohort `RUCC9-South` · population 6,579 (Census PEP vintage 2025 (July 1, 2025); -7.7% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 310.9 | 69 | +78.4 | +253.2 |
| Upload speed, measured | 143.6 | 39 | +19.7 | +127.7 |
| Latency, measured | 21.1 | 54 | -11.5 | -64.0 |
| Tests at 100/20 Mbps or better | 75% | 59 | +19 pts | +63 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 98% | 78 | +17 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 1% | 78 | -9 pts |
| Fiber to the home | 86% | 73 | +11 pts |
| Gigabit available (1,000/100) | 86% | 73 | +11 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| Valley Telephone Cooperative, Inc. (TX) | 98% |
| Charter Communications | 67% |
| T-Mobile USA, Inc. | 65% |
| Frontier Communications Corporation | 59% |
| AT&T Inc. | 30% |
| Verizon Communications Inc. | 15% |
| Gtek Communications | 13% |
| Smartcom Telephone, LLC | 5% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AEP Texas Central Company | Investor Owned | 154.9 | 24 | +5.3 | 1.55 | 21 | IEEE 1366 |
| Magic Valley Electric Coop Inc | Cooperative | 230.9 | 10 | +114.9 | — | — | IEEE 1366 |
| Medina Electric Coop, Inc | Cooperative | 259.0 | 23 | +23.7 | 2.49 | 22 | IEEE 1366 |
| Nueces Electric Cooperative | Cooperative | 113.5 | 68 | -57.4 | 1.06 | 74 | IEEE 1366 |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

No Medicare-certified hospital in this county.

## Commitments

Dated, sourced promises from public documents, scored when due. Status is computed from the ledger rules in `r56/commitments/schema.yaml`.

| Vendor | Kind | Promise | Due | Delivered | Status | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Bullhead Wind II LLC | chapter 313 | 3 qualified jobs committed in the application | 2028-01-01 | 0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1737) |
| Bullhead Wind II LLC | chapter 313 | $338,711,580 qualified investment proposed in the application | 2028-01-01 | $0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1737) |

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
