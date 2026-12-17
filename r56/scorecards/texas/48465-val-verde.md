# Val Verde County, Texas: R56 scorecard

FIPS 48465 · RUCC 2023 code 5 · peer cohort `RUCC5-South` · population 47,835 (Census PEP vintage 2025 (July 1, 2025); +0.5% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 430.9 | 86 | +40.3 | +304.5 |
| Upload speed, measured | 135.7 | 24 | -27.5 | +124.2 |
| Latency, measured | 26.7 | 14 | +0.4 | -8.1 |
| Tests at 100/20 Mbps or better | 90% | 71 | +6 pts | +88 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 93% | 43 | +8 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 6% | 38 | -8 pts |
| Fiber to the home | 67% | 71 | +62 pts |
| Gigabit available (1,000/100) | 67% | 62 | +62 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| Charter Communications | 85% |
| T-Mobile USA, Inc. | 68% |
| Frontier Communications Corporation | 59% |
| Nevill Holdings, Inc. | 58% |
| AT&T Inc. | 21% |
| Verizon Communications Inc. | 19% |
| Southwest Texas Telcom, Inc. | 1% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AEP Texas Central Company | Investor Owned | 154.9 | 24 | +5.3 | 1.55 | 21 | IEEE 1366 |
| Rio Grande Electric Coop, Inc | Cooperative | 134.4 | 48 | -98.9 | — | — | IEEE 1366 |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

| Hospital | Type | Emergency | Stars | Percentile in type | Measures worse than national | Stars by year, 2019 to now |
| --- | --- | --- | --- | --- | --- | --- |
| Val Verde Regional Medical Center (Del Rio) | Acute Care Hospitals | Yes | 3 | 44 | 0 | 3 → 2 → 3 → 3 → 2 → — → — → 3 |

## Commitments

Dated, sourced promises from public documents, scored when due. Status is computed from the ledger rules in `r56/commitments/schema.yaml`.

| Vendor | Kind | Promise | Due | Delivered | Status | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Blue Valley Solar, LLC | Chapter 313 | 1 qualified jobs committed in the application | 2028-01-01 | 0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=2027) |
| Blue Valley Solar, LLC | Chapter 313 | $170,750,000 qualified investment proposed in the application | 2028-01-01 | $0 | open | [reported](https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id=2027) |

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
