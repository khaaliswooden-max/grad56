# Gillespie County, Texas: R56 scorecard

FIPS 48171 · RUCC 2023 code 7 · peer cohort `RUCC7-South` · population 28,527 (Census PEP vintage 2025 (July 1, 2025); +6.7% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 260.4 | 20 | +65.9 | +173.8 |
| Upload speed, measured | 127.6 | 32 | +39.6 | +111.4 |
| Latency, measured | 24.4 | 36 | -0.2 | -62.1 |
| Tests at 100/20 Mbps or better | 74% | 41 | +16 pts | +72 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 96% | 69 | +45 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 3% | 65 | -40 pts |
| Fiber to the home | 46% | 32 | +20 pts |
| Gigabit available (1,000/100) | 48% | 24 | +21 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| Valley Telephone Cooperative, Inc. (TX) | 96% |
| T-Mobile USA, Inc. | 51% |
| Hill Country Telephone Cooperative, Inc. | 47% |
| Charter Communications | 47% |
| Frontier Communications Corporation | 36% |
| AT&T Inc. | 29% |
| Verizon Communications Inc. | 26% |
| 4ip Technology and Media LLC | 8% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Pedernales Electric Coop, Inc | Cooperative | 78.2 | 66 | +20.8 | 1.10 | 62 | IEEE 1366 |
| AEP Texas North Company | Investor Owned | 105.9 | 51 | +3.3 | 1.23 | 31 | IEEE 1366 |
| Central Texas Elec Coop, Inc | Cooperative | 192.6 | 39 | +62.7 | 1.82 | 41 | IEEE 1366 |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

| Hospital | Type | Emergency | Stars | Percentile in type | Measures worse than national | Stars by year, 2019 to now |
| --- | --- | --- | --- | --- | --- | --- |
| Methodist Hospital Hill Country (Fredericksburg) | Acute Care Hospitals | Yes | 4 | 74 | 0 | 5 → 5 → 5 → 5 → 5 → 5 → 4 → 4 |

## Commitments

No vendor commitments recorded for this county yet. The ledger format is in `r56/commitments/`.

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
