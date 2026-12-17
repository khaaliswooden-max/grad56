"""Broadband coverage layer: what providers report they can deliver, from the FCC Broadband Data Collection.

Ookla (broadband_ookla.py) measures what people actually get. The FCC National
Broadband Map records what each provider says it can deliver at every location,
twice a year since June 2022. R56 keeps both: the gap between reported and
measured is itself a vendor signal.

County metrics (residential locations, all areas of the county), each release:
  share_served_100_20   wired or licensed fixed wireless at 100/20 Mbps or better
                        (the federal BEAD "served" definition)
  share_unserved        no wired or licensed fixed wireless service at 25/3 Mbps
  share_fiber           fiber to the premises at any speed
  share_gigabit         any terrestrial service at 1,000/100 Mbps
Scores: percentile in the county's peer cohort, change since the previous release
and since June 2022.

Vendor view: every fixed provider in each county with the share of the county's
residential locations it reports serving (FCC "Provider Summary by Geography").

FCC data is public domain. Authentication: the API needs two headers, `username`
(env FCC_BDC_USERNAME) and `hash_value` (the FCC token; in this project the
network proxy adds it, so the token never appears in code or logs).

Usage: python broadband_fcc.py            # every availability release
       python broadband_fcc.py latest     # newest release only
"""
from __future__ import annotations

import json
import os
import sys
import urllib.request
import zipfile

import pandas as pd

from common import DATA, WORK, fetch

API = "https://broadbandmap.fcc.gov/api/public/map"
OUT_COUNTY = DATA / "broadband_fcc_county.csv.gz"
OUT_PROVIDER = DATA / "broadband_fcc_county_providers.csv"
METRICS = {  # name: (technology, speed column)
    "share_served_100_20": ("All Wired and Licensed Fixed Wireless", "speed_100_20"),
    "share_unserved": ("All Wired and Licensed Fixed Wireless", "speed_25_3"),  # stored as 1 - value
    "share_fiber": ("Fiber", "speed_02_02"),
    "share_gigabit": ("Any Terrestrial", "speed_1000_100"),
}
# Satellite providers report every location in their footprint; listing them in every county says nothing
# about local choice, so the county provider view leaves them out (they stay in the source file).
SATELLITE = r"EchoStar|Hughes|Viasat|Space Exploration|Starlink"
HIGHER_IS_BETTER = {"share_served_100_20": True, "share_unserved": False, "share_fiber": True, "share_gigabit": True}


def headers() -> dict:
    user = os.environ.get("FCC_BDC_USERNAME")
    if not user:
        raise SystemExit("set FCC_BDC_USERNAME; the token goes in the hash_value header")
    h = {"username": user}
    if os.environ.get("FCC_BDC_TOKEN"):  # outside this project, pass the token yourself
        h["hash_value"] = os.environ["FCC_BDC_TOKEN"]
    return h


def api(path: str) -> list[dict]:
    with urllib.request.urlopen(urllib.request.Request(API + path, headers=headers()), timeout=120) as r:
        body = json.load(r)
    if body.get("status") != "successful":
        raise RuntimeError(f"FCC API {path}: {body.get('message')}")
    return body["data"]


def releases() -> list[str]:
    return sorted({d["as_of_date"][:10] for d in api("/listAsOfDates") if d["data_type"] == "availability"})


def download(as_of: str, subcategory: str, technology_type: str | None) -> pd.DataFrame:
    files = [f for f in api(f"/downloads/listAvailabilityData/{as_of}")
             if f.get("subcategory") == subcategory and (technology_type is None or f["technology_type"] == technology_type)]
    if len(files) != 1:
        raise RuntimeError(f"{as_of} {subcategory}: expected one file, found {len(files)}")
    f = files[0]
    path = fetch(f"{API}/downloads/downloadFile/availability/{f['file_id']}", WORK / "fcc" / f"{f['file_name']}.zip",
                 source_id=f"fcc-bdc-{as_of}-{subcategory.lower().replace(' ', '-')}", headers=headers())
    with zipfile.ZipFile(path) as z:
        return pd.read_csv(z.open(z.namelist()[0]), dtype=str)


def county_metrics(as_of: str) -> pd.DataFrame:
    d = download(as_of, "Summary by Geography Type - Other Geographies", "Fixed Broadband")
    d = d[(d.geography_type == "County") & (d.area_data_type == "Total") & (d.biz_res == "R")]
    rows = []
    for m, (tech, col) in METRICS.items():
        x = d[d.technology == tech][["geography_id", "total_units", col]].rename(columns={col: "value"})
        x["value"] = pd.to_numeric(x.value)
        if m == "share_unserved":
            x["value"] = 1 - x.value
        x["metric"] = m
        rows.append(x)
    out = pd.concat(rows).rename(columns={"geography_id": "fips", "total_units": "residential_units"})
    out["as_of"] = as_of
    return out


def providers(as_of: str) -> pd.DataFrame:
    p = download(as_of, "Provider Summary by Geography Type", None)
    p = p[(p.geography_type == "County") & (p.data_type == "Fixed Broadband")]
    names = download(as_of, "Provider List", None)
    names = names.rename(columns=str.lower)
    idcol = "provider_id" if "provider_id" in names else names.columns[0]
    namecol = next(c for c in ("holding_company", "provider_name", "brand_name") if c in names)
    names = names.drop_duplicates(idcol).set_index(idcol)[namecol]
    out = pd.DataFrame({"as_of": as_of, "fips": p.geography_id, "provider_id": p.provider_id,
                        "provider": p.provider_id.map(names), "share_residential": pd.to_numeric(p.res_st_pct)})
    out = out[~out.provider.fillna("").str.contains(SATELLITE, case=False) & (out.share_residential >= 0.005)]
    return out.sort_values(["fips", "share_residential"], ascending=[True, False])


def score(c: pd.DataFrame) -> pd.DataFrame:
    ctx = pd.read_csv(DATA / "context_county.csv", dtype={"fips": str})[["fips", "cohort", "rucc_2023"]]
    c = c.merge(ctx.dropna(subset=["cohort"]), on="fips", how="inner")
    # a "-US" fallback cohort is ranked against every county nationwide with the same RUCC code (as in score.py)
    c["rank_group"] = c.cohort.where(~c.cohort.str.endswith("-US"), "RUCC" + c.rucc_2023.astype("Int64").astype(str) + "-US")
    parts = []
    for m, hib in HIGHER_IS_BETTER.items():
        x = c[c.metric == m].copy()
        x["pctile"] = x.groupby(["as_of", "rank_group"]).value.rank(pct=True, ascending=hib).mul(100).round()
        parts.append(x)
    c = pd.concat(parts).sort_values(["metric", "fips", "as_of"])
    g = c.groupby(["metric", "fips"]).value
    c["chg_prev"] = g.diff()
    c["chg_base"] = c.value - g.transform("first")
    c["base_as_of"] = c.groupby(["metric", "fips"]).as_of.transform("first")
    return c.drop(columns=["rank_group", "rucc_2023"])


def main(which: str) -> None:
    rel = releases()
    todo = rel[-1:] if which == "latest" else rel
    got, skipped = [], []
    for a in todo:
        try:
            got.append(county_metrics(a))
        except RuntimeError as e:  # the earliest releases have no county summary file
            skipped.append(a)
            print("skipped", e)
    c = pd.concat(got)
    c = score(c)
    c["pctile"] = c.pctile.astype("Int64")
    c["tier"] = "reported"
    c.to_csv(OUT_COUNTY, index=False, float_format="%.4f")
    p = providers(rel[-1])
    ctx = pd.read_csv(DATA / "context_county.csv", dtype={"fips": str})
    p = p[p.fips.isin(ctx[ctx.rural.fillna(False).astype(bool)].fips)]  # provider rows for rural counties only, to keep the repo small
    p.to_csv(OUT_PROVIDER, index=False, float_format="%.4f")
    print(len(got), "releases, skipped", skipped, ";", c.fips.nunique(), "counties;", len(p), "provider-county rows (rural);",
          p.provider.isna().sum(), "provider ids without a name")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "all")
