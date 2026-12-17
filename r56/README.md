# R56: the Rural America benchmark

R56 measures how the vendors that serve rural America perform in the places they serve: the place (context), what was delivered (performance), and what was promised (commitments), on one county grain and one time axis. It is the measurement layer of GRAD's Rural Ontology. The method is in [METHOD.md](METHOD.md); every source is in [sources.yaml](sources.yaml).

The public layer is computed for every U.S. county. Adoption and sales work is focused on rural Texas.

## Status (phase 2, December 2026)

| Part | State |
| --- | --- |
| Method v0, sources registry, ontology v0.2 additions | Written |
| Context layer: RUCC 2023 cohorts and Census population for 3,235 counties and county equivalents, incl. Puerto Rico and the Island Areas (`data/context_county.csv`) | Built |
| Broadband performance, every county, 2019 Q1 to 2026 Q3 (`data/broadband_ookla_county_quarter.csv`) | Built |
| Electric reliability by utility, 2021 to 2025 (`data/electric_utility_year.csv`, `data/electric_county_utilities.csv`) | Built |
| Scores: percentile in cohort, 1-year change, change since base (`data/scores_broadband_county_quarter.csv`) | Built |
| Rural Texas scorecards, one per county, plus a Texas utility vendor view (`scorecards/texas/`) | Built |
| Hospitals: every Medicare-certified hospital, star rating and percentile within hospital type (`data/health_hospitals.csv`) | Built (phase 2) |
| Commitment Ledger: Chapter 313 jobs and investment promises vs reported results, 1,629 rows (`commitments/commitments.csv`) | Built (phase 2) |
| Vendor views: Texas utilities, rural Texas hospitals, promises made in rural Texas (`scorecards/texas/`) | Built |
| Public page with county lookup: getruralamericadone.com/r56 (`index.html`, `r56.js`) | Built (phase 2) |
| Broadband coverage reported by providers, every county, 8 FCC releases from Dec 2022, plus fixed providers per rural county (`data/broadband_fcc_county.csv.gz`, `data/broadband_fcc_county_providers.csv`) | Built (phase 2) |

## Run

```
pip install -r r56/requirements.txt
cd r56/pipeline
export R56_WORK=~/r56data            # raw downloads go here, not into the repo
python broadband_ookla.py all        # about 30 quarterly files, ~350 MB each, deleted after use
python context.py                    # RUCC 2023 + Census population estimates -> peer cohorts
python electric_eia861.py            # EIA-861, 2021-2025
FCC_BDC_USERNAME=... FCC_BDC_TOKEN=... python broadband_fcc.py   # FCC National Broadband Map, every release
python health_cms.py                 # CMS hospital general information, current release
python commitments_tx313.py          # Comptroller Chapter 313 reports -> Commitment Ledger
python score.py
python scorecards.py
```

Every downloaded file is logged in `data/source-archive.jsonl` with its URL, retrieval date, size and SHA-256, so each score can be traced to the exact file it came from.

## License note

FCC and other federal data are public domain.

Ookla open data is CC BY-NC-SA 4.0: attribution required, non-commercial use, share-alike. Public R56 scorecards derived from it carry the same terms. Paid vendor products cannot be built on the Ookla-derived metrics without a commercial license from Ookla.
