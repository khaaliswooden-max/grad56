# Dickens County, Texas: R56 scorecard

FIPS 48125 · RUCC 2023 code 8 · peer cohort `RUCC8-South` · population 1,692 (Census PEP vintage 2025 (July 1, 2025); -4.3% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 245.2 | 29 | +32.9 | +32.9 |
| Upload speed, measured | 122.6 | 25 | +45.0 | +45.0 |
| Latency, measured | 22.6 | 39 | +4.9 | +4.9 |
| Tests at 100/20 Mbps or better | 84% | 75 | -5 pts | -5 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 97% | 78 | +6 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 2% | 76 | -6 pts |
| Fiber to the home | 97% | 89 | +6 pts |
| Gigabit available (1,000/100) | 97% | 89 | +97 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| Cap Rock Telephone Cooperative, Inc. | 92% |
| T-Mobile USA, Inc. | 48% |
| AT&T Inc. | 37% |
| South Plains Telephone Cooperative, Inc. | 5% |
| Verizon Communications Inc. | 2% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AEP Texas North Company | Investor Owned | 105.9 | 51 | +3.3 | 1.23 | 31 | IEEE 1366 |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

No Medicare-certified hospital in this county.

## Commitments

Dated, sourced promises from public documents, scored when due. Status is computed from the ledger rules in `r56/commitments/schema.yaml`.

| Vendor | Kind | Promise | Due | Delivered | Status | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Greenalia Solar Power Donegal, LLC FKA HE-Cottonwood Solar, LLC | chapter 313 | 1 qualified jobs committed in the application | 2026-01-01 | 0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1849) |
| Greenalia Solar Power Donegal, LLC FKA HE-Cottonwood Solar, LLC | chapter 313 | $183,780,000 qualified investment proposed in the application | 2026-01-01 | $0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1849) |

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
