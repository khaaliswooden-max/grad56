# Donley County, Texas: R56 scorecard

FIPS 48129 · RUCC 2023 code 8 · peer cohort `RUCC8-South` · population 3,213 (Census PEP vintage 2025 (July 1, 2025); -1.4% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 349.1 | 73 | +41.2 | +334.5 |
| Upload speed, measured | 253.3 | 72 | +42.2 | +247.4 |
| Latency, measured | 17.2 | 61 | -27.9 | -31.3 |
| Tests at 100/20 Mbps or better | 81% | 64 | +2 pts | +81 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 75% | 24 | +61 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 7% | 49 | -9 pts |
| Fiber to the home | 60% | 44 | +56 pts |
| Gigabit available (1,000/100) | 60% | 40 | +56 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| Dialog Telecom, LLC | 89% |
| Uniti Group Inc. | 77% |
| T-Mobile USA, Inc. | 46% |
| Innovative Financial Technologies LLC | 43% |
| Verizon Communications Inc. | 34% |
| AT&T Inc. | 10% |
| Optimum Communications | 3% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Southwestern Public Service Co | Investor Owned | 151.2 | 26 | +35.0 | 1.31 | 23 | IEEE 1366 |
| Southwestern Electric Power Co | Investor Owned | 311.7 | 8 | +76.9 | 2.63 | 2 | IEEE 1366 |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

No Medicare-certified hospital in this county.

## Commitments

Dated, sourced promises from public documents, scored when due. Status is computed from the ledger rules in `r56/commitments/schema.yaml`.

| Vendor | Kind | Promise | Due | Delivered | Status | Source |
| --- | --- | --- | --- | --- | --- | --- |
| SALT FORK WIND, LLC | chapter 313 | 4 qualified jobs committed in the application | 2017-01-01 | 4 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=386) |
| SALT FORK WIND, LLC | chapter 313 | $167,487,805 qualified investment proposed in the application | 2017-01-01 | $156,471,902 | partial | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=386) |

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
