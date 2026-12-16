# R56: the Rural America benchmark

R56 measures how the vendors that serve rural America perform in the places they serve: the place (context), what was delivered (performance), and what was promised (commitments), on one county grain and one time axis. It is the measurement layer of GRAD's Rural Ontology. The method is in [METHOD.md](METHOD.md); every source is in [sources.yaml](sources.yaml).

The public layer is computed for every U.S. county. Adoption and sales work is focused on rural Texas.

## Status (phase 1, December 2026)

| Part | State |
| --- | --- |
| Method v0, sources registry, ontology v0.2 additions | Written |
| Broadband performance, every county, 2019 Q1 to 2026 Q3 (`data/broadband_ookla_county_quarter.csv`) | Built |
| Context layer and peer cohorts (`pipeline/context.py`) | Written; waits on USDA ERS and Census hosts |
| Electric reliability by utility (`pipeline/electric_eia861.py`) | Written; waits on EIA host |
| Commitment Ledger format (`commitments/`) | Written; no rows yet |
| Rural Texas scorecards (`scorecards/texas/`) | Generated once cohorts exist |

## Run

```
pip install -r r56/requirements.txt
cd r56/pipeline
export R56_WORK=~/r56data            # raw downloads go here, not into the repo
python broadband_ookla.py all        # about 30 quarterly files, ~350 MB each, deleted after use
python context.py                    # RUCC 2023 + ACS population -> peer cohorts
python electric_eia861.py 2024
python score.py
python scorecards.py
```

Every downloaded file is logged in `data/source-archive.jsonl` with its URL, retrieval date, size and SHA-256, so each score can be traced to the exact file it came from.

## License note

Ookla open data is CC BY-NC-SA 4.0: attribution required, non-commercial use, share-alike. Public R56 scorecards derived from it carry the same terms. Paid vendor products cannot be built on the Ookla-derived metrics without a commercial license from Ookla.
