# Loving County, Texas: R56 scorecard

FIPS 48301 · RUCC 2023 code 9 · peer cohort `RUCC9-South` · population 52 (Census PEP vintage 2025 (July 1, 2025); -16.1% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 103.3 | 2 | +11.0 | +96.4 |
| Upload speed, measured | 25.2 | 4 | +10.9 | +21.2 |
| Latency, measured | 47.8 | 7 | -4.9 | -103.6 |
| Tests at 100/20 Mbps or better | 21% | 3 | +16 pts | +21 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 39% | 2 | +21 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 50% | 2 | -31 pts |
| Fiber to the home | 9% | 5 | +7 pts |
| Gigabit available (1,000/100) | 9% | 7 | +9 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| Dell Telephone Cooperative, Inc. | 83% |
| Uniti Group Inc. | 62% |
| AT&T Inc. | 2% |
| ENMR Telephone Cooperative, Inc. | 1% |
| Dialog Telecom, LLC | 1% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Oncor Electric Delivery Company LLC | Investor Owned | 66.6 | 79 | -0.7 | 0.72 | 71 | other |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

No Medicare-certified hospital in this county.

## Commitments

Dated, sourced promises from public documents, scored when due. Status is computed from the ledger rules in `r56/commitments/schema.yaml`.

| Vendor | Kind | Promise | Due | Delivered | Status | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Enterprise Products Operating LLC | Chapter 313 | 10 qualified jobs committed in the application | 2021-01-01 | 10 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1278) |
| Enterprise Products Operating LLC | Chapter 313 | $625,000,000 qualified investment proposed in the application | 2021-01-01 | $412,000,000 | missed | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1278) |
| MarkWest Tornado GP, L.L.C | Chapter 313 | 3 qualified jobs committed in the application | 2023-01-01 | 6 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1433) |
| MarkWest Tornado GP, L.L.C | Chapter 313 | $110,000,000 qualified investment proposed in the application | 2023-01-01 | $120,144,541 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1433) |

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
