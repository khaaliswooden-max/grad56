# Fayette County, Texas: R56 scorecard

FIPS 48149 · RUCC 2023 code 6 · peer cohort `RUCC6-South` · population 25,459 (Census PEP vintage 2025 (July 1, 2025); +4.0% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 262.7 | 17 | +91.3 | +229.2 |
| Upload speed, measured | 203.7 | 55 | +84.8 | +197.4 |
| Latency, measured | 20.9 | 39 | -5.6 | -41.8 |
| Tests at 100/20 Mbps or better | 58% | 10 | +14 pts | +56 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 83% | 12 | +33 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 10% | 16 | -26 pts |
| Fiber to the home | 68% | 54 | +31 pts |
| Gigabit available (1,000/100) | 69% | 49 | +33 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| Colorado Valley Telephone Cooperative, Inc. | 88% |
| T-Mobile USA, Inc. | 54% |
| Cable One, Inc. | 33% |
| Frontier Communications Corporation | 21% |
| Verizon Communications Inc. | 10% |
| JAB Wireless, Inc. | 9% |
| AMG Technology Investment Group LLC | 9% |
| AT&T Inc. | 9% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Bluebonnet Electric Coop, Inc | Cooperative | 88.3 | 61 | -28.8 | 1.18 | 54 | IEEE 1366 |
| Guadalupe Valley Elec Coop Inc | Cooperative | 119.6 | 44 | -12.4 | 1.70 | 31 | IEEE 1366 |
| San Bernard Electric Coop, Inc | Cooperative | 110.0 | 69 | -52.5 | 1.18 | 70 | IEEE 1366 |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

No Medicare-certified hospital in this county.

## Commitments

Dated, sourced promises from public documents, scored when due. Status is computed from the ledger rules in `r56/commitments/schema.yaml`.

| Vendor | Kind | Promise | Due | Delivered | Status | Source |
| --- | --- | --- | --- | --- | --- | --- |
| 7V Solar Ranch, LLC | chapter 313 | 1 qualified jobs committed in the application | 2023-01-01 | 1 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1446) |
| 7V Solar Ranch, LLC | chapter 313 | $140,000,000 qualified investment proposed in the application | 2023-01-01 | $312,075,010 | kept | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=1446) |

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
