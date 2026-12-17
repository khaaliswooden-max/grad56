# Burnet County, Texas: R56 scorecard

FIPS 48053 · RUCC 2023 code 6 · peer cohort `RUCC6-South` · population 57,015 (Census PEP vintage 2025 (July 1, 2025); +16.1% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 274.4 | 19 | +66.6 | +222.8 |
| Upload speed, measured | 81.9 | 6 | +42.1 | +74.5 |
| Latency, measured | 27.0 | 18 | -8.1 | -63.3 |
| Tests at 100/20 Mbps or better | 67% | 18 | +17 pts | +66 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 85% | 19 | +21 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 10% | 20 | -25 pts |
| Fiber to the home | 15% | 4 | +15 pts |
| Gigabit available (1,000/100) | 52% | 31 | +52 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| AMG Technology Investment Group LLC | 69% |
| JAB Wireless, Inc. | 64% |
| T-Mobile USA, Inc. | 62% |
| VGI Technology, Inc. | 55% |
| Verizon Communications Inc. | 50% |
| Mega Broadband Investments Holdings, LLC | 41% |
| Charter Communications | 35% |
| AT&T Inc. | 32% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Oncor Electric Delivery Company LLC | Investor Owned | 66.6 | 79 | -0.7 | 0.72 | 71 | other |
| Pedernales Electric Coop, Inc | Cooperative | 78.2 | 66 | +20.8 | 1.10 | 62 | IEEE 1366 |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

| Hospital | Type | Emergency | Stars | Percentile in type | Measures worse than national | Stars by year, 2019 to now |
| --- | --- | --- | --- | --- | --- | --- |
| Ascension Seton Highland Lakes (Burnet) | Critical Access Hospitals | Yes | 5 | 94 | 0 | 3 → 4 → — → — → — → — → — → 5 |
| Baylor Scott & White Medical Center - Marble Falls (Marble Falls) | Acute Care Hospitals | Yes | 4 | 74 | 0 | 5 → 5 → 5 → 5 → 5 → 5 → 5 → 4 |

## Commitments

No vendor commitments recorded for this county yet. The ledger format is in `r56/commitments/`.

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
