# Blanco County, Texas: R56 scorecard

FIPS 48031 · RUCC 2023 code 8 · peer cohort `RUCC8-South` · population 13,581 (Census PEP vintage 2025 (July 1, 2025); +19.4% since 2020) · generated 2026-12-17

## Broadband, measured (2026Q3)

All providers combined, from Ookla open speed-test data. Percentile is against the county's peer cohort (100 = best). Long-run change is against 2019Q3.

| Metric | Value | Percentile in cohort | 1-year change | Change since 2019Q3 |
| --- | --- | --- | --- | --- |
| Download speed, measured | 246.6 | 29 | +130.9 | +187.8 |
| Upload speed, measured | 146.0 | 31 | +119.5 | +127.8 |
| Latency, measured | 26.0 | 29 | -10.0 | -113.7 |
| Tests at 100/20 Mbps or better | 64% | 29 | +42 pts | +59 pts |

## Broadband, reported by providers (FCC, as of 2026-06-30)

What providers report they can deliver to the county's residential locations, from the FCC National Broadband Map. Percentile is against the peer cohort (100 = best; for unserved, 100 = fewest unserved). Change is against 2022-12-31.

| Metric | Share of homes | Percentile in cohort | Change since 2022-12-31 |
| --- | --- | --- | --- |
| Served at 100/20 Mbps (wired or licensed fixed wireless) | 74% | 23 | -1 pts |
| Unserved (nothing wired or licensed fixed wireless at 25/3) | 16% | 25 | -8 pts |
| Fiber to the home | 44% | 27 | +24 pts |
| Gigabit available (1,000/100) | 45% | 28 | +27 pts |

Fixed providers by share of the county's homes they report serving (satellite left out):

| Provider | Share of homes |
| --- | --- |
| Craion, Inc. | 87% |
| T-Mobile USA, Inc. | 57% |
| Wi-Fiber, Inc. | 43% |
| Verizon Communications Inc. | 36% |
| AMG Technology Investment Group LLC | 31% |
| AT&T Inc. | 27% |
| Guadalupe Valley Telephone Cooperative, Inc. | 27% |
| JAB Wireless, Inc. | 22% |

## Electric reliability, by utility (2025)

Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, excluding major event days. Percentile is against peer utilities (same ownership type and size), 100 = most reliable. A utility's number covers its whole system in the state, not just this county.

| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Pedernales Electric Coop, Inc | Cooperative | 78.2 | 66 | +20.8 | 1.10 | 62 | IEEE 1366 |
| Central Texas Elec Coop, Inc | Cooperative | 192.6 | 39 | +62.7 | 1.82 | 41 | IEEE 1366 |

## Hospitals (2026-10-26 CMS release)

Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating (1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical access hospitals report too few measures for a star rating. Measure columns count the hospital's mortality, safety and readmission measures CMS rates worse than the national rate.

No Medicare-certified hospital in this county.

## Commitments

No vendor commitments recorded for this county yet. The ledger format is in `r56/commitments/`.

Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: [r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.
