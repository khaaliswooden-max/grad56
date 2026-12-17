# Jim Hogg County, Texas: R56 scorecard

FIPS 48247 · RUCC 2023 code 8 · peer cohort `RUCC8-South` · population 4,555 (Census PEP vintage 2025 (July 1, 2025); -5.8% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 231.7 | 24 | -43.3 | +220.5 |
| Upload speed, measured | 119.5 | 23 | -96.0 | +117.7 |
| Latency, measured | 26.3 | 28 | +9.6 | -18.3 |
| Tests at 100/20 Mbps or better | 83% | 71 | +0 pts | +83 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 97% | 74 | +70 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 3% | 69 | -68 pts |
| Fiber to the home | 87% | 81 | +78 pts |
| Gigabit available (1,000/100) | 87% | 81 | +78 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| Valley Telephone Cooperative, Inc. (TX) | 96% |
| Smartcom Telephone, LLC | 84% |
| T-Mobile USA, Inc. | 70% |
| AT&T Inc. | 32% |
| Hilliary Communications, LLC | 1% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AEP Texas Central Company | Investor Owned | 154.9 | 24 | +5.3 | 1.55 | 21 | IEEE 1366 |
| Medina Electric Coop, Inc | Cooperative | 259.0 | 23 | +23.7 | 2.49 | 22 | IEEE 1366 |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

No Medicare-certified hospital in this county.

## Commitments

Dated, sourced promises from public documents, scored when due. Status is computed from the ledger rules in `r56/commitments/schema.yaml`.

| Vendor | Kind | Promise | Due | Delivered | Status | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Sendero Wind Energy, LLC | Chapter 313 | 3 qualified jobs committed in the application | 2016-01-01 | 6 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=327) |
| Sendero Wind Energy, LLC | Chapter 313 | $113,390,000 qualified investment proposed in the application | 2016-01-01 | $122,719,677 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=327) |
| Barranca Wind Energy, LLC | Chapter 313 | 3 qualified jobs committed in the application | 2026-01-01 | 0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1452) |
| Barranca Wind Energy, LLC | Chapter 313 | $25,000,000 qualified investment proposed in the application | 2026-01-01 | $0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1452) |
| Bullhead Wind LLC | Chapter 313 | 3 qualified jobs committed in the application | 2028-01-01 | 0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1726) |
| Bullhead Wind LLC | Chapter 313 | $349,769,843 qualified investment proposed in the application | 2028-01-01 | $0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1726) |

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
