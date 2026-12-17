"""Commitment Ledger, first sourced rows: Texas Chapter 313 agreements.

Chapter 313 (Texas Economic Development Act, expired for new agreements in 2022)
let a school district cap a project's taxable value in exchange for promised
investment and jobs. Each company reports progress to the Comptroller every two
years; the Comptroller publishes the 2023 report year as an open table.

Two promises per agreement, both from the application, both due on January 1 of
the first year of the value limitation (the end of the qualifying time period):
  - qualified jobs committed (max_qj_cmtd_app) vs qualified jobs in the report year (qj_act_rpt_yr)
  - qualified investment proposed (qi_prop_app) vs qualified investment through the report year (qi_thru_rpt_yr)

Source tier is "reported": the Comptroller publishes what the company reported.
Values of 2,147,483,647 are a database ceiling (the largest 32-bit integer), not a
real amount; R56 treats them as unknown. Rows with no usable limitation year are left out.
A project that spans several counties gets one row per county, marked in `note`.

Usage: python commitments_tx313.py
"""
from __future__ import annotations

import json

import pandas as pd

from common import ROOT, WORK, fetch
from electric_eia861 import _norm, county_names

API = "https://api.comptroller.texas.gov/open-data/v1/tables/ch313-biennial-details?limit=1000"
DETAIL = "https://comptroller.texas.gov/economy/development/prop-tax/ch313/ch313-biennial-details.php?id={id}"
LEDGER = ROOT / "commitments" / "commitments.csv"
CEILING = 2_147_483_647
# appraisal-district spellings in the Comptroller table that are not county names
CAD_ALIASES = {"Deaf": "Deaf Smith", "Sterling City": "Sterling", "McCullouch": "McCulloch", "Klebert": "Kleberg"}
PROMISES = [  # (metric, unit, promised column, delivered column)
    ("qualified jobs committed in the application", "jobs", "max_qj_cmtd_app", "qj_act_rpt_yr"),
    ("qualified investment proposed in the application", "USD", "qi_prop_app", "qi_thru_rpt_yr"),
]


def status(promised: float, delivered: float, due_year: int, report_year: int) -> str:
    if due_year > report_year:
        return "open"
    if pd.isna(delivered):
        return "open"
    if delivered >= promised:
        return "kept"
    return "partial" if delivered >= 0.8 * promised else "missed"


def main() -> None:
    path = fetch(API, WORK / "tx" / "ch313-biennial-details.json", source_id="tx-ch313-biennial-2023")
    d = pd.DataFrame(json.loads(path.read_text())["data"])
    names = county_names()
    tx = names[names.key.str.startswith("TX|")].set_index("key").fips
    cols = list(pd.read_csv(LEDGER, nrows=0).columns)
    if "note" not in cols:
        cols.append("note")
    old = pd.read_csv(LEDGER, dtype=str)
    old = old[old.kind != "chapter_313"] if "kind" in old else old

    rows, skipped = [], {"no limitation year": 0, "county not matched": 0}
    for _, a in d.iterrows():
        l1 = int(a.l1 or 0)
        if not 2000 <= l1 <= 2045:
            skipped["no limitation year"] += 1
            continue
        counties = [c.strip() for c in str(a.cad).replace(" and ", ",").replace("-", ",").split(",") if c.strip()]
        fipss = list(dict.fromkeys(tx.get("TX|" + _norm(CAD_ALIASES.get(c, c))) for c in counties))
        if any(f is None for f in fipss):
            skipped["county not matched"] += 1
            continue
        for fips in fipss:
            for metric, unit, pc, dc in PROMISES:
                promised = float(a[pc])
                delivered = float(a[dc])
                if promised >= CEILING:
                    continue
                if promised <= 0:
                    continue
                if delivered >= CEILING:
                    delivered = float("nan")
                rows.append({
                    "county_fips": fips, "vendor": a.curr_comp_name, "vendor_id": f"tx-ch313-{a.id}",
                    "sector": "large_project", "kind": "chapter_313", "metric": metric, "unit": unit,
                    "promised_value": promised, "promised_on": a.date_exe, "due_on": f"{l1}-01-01",
                    "source_url": DETAIL.format(id=a.id), "source_tier": "reported",
                    "delivered_value": delivered, "checked_on": f"{a.rpt_yr}-12-31",
                    "check_source_url": DETAIL.format(id=a.id),
                    "status": status(promised, delivered, l1, int(a.rpt_yr)),
                    "note": (f"{a.elig_cat}; project spans {a.cad}" if len(fipss) > 1 else a.elig_cat),
                })
    new = pd.DataFrame(rows)
    new["commitment_id"] = ("c-" + new.county_fips + "-" + new.promised_on.str.replace("-", "") + "-"
                            + new.groupby(["county_fips", "promised_on"]).cumcount().add(1).astype(str))
    out = pd.concat([old, new.astype(str).replace("nan", "")], ignore_index=True)[cols]
    out.to_csv(LEDGER, index=False)
    print(len(d), "agreement reports;", len(new), "ledger rows written; skipped", skipped)
    print(new.groupby(["unit", "status"]).size().to_string())


if __name__ == "__main__":
    main()
