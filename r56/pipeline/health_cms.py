"""Rural health performance layer, v0: hospitals as vendors, from CMS Care Compare.

Source: CMS Provider Data Catalog, "Hospital General Information" (dataset xubh-q36u).
One row per Medicare-certified hospital: type (acute care, critical access, rural
emergency hospital, ...), ownership, emergency services, the CMS overall star
rating (1-5), and for three measure groups (mortality, safety, readmissions) how
many of the hospital's measures CMS rates better, no different or worse than the
national rate.

Vendor score: the hospital's star rating, and its percentile among hospitals of the
same type nationally (a critical access hospital is compared with critical access
hospitals). CMS publishes no star rating for most critical access hospitals
(too few measures); R56 shows "not rated" and never fills the gap.
County view: every hospital CMS lists in the county, with its scores.

Time axis: v0 is the current CMS release only (its release date is recorded).
CMS keeps earlier releases in its archive; back-filling them is listed in METHOD.md.

Usage: python health_cms.py
"""
from __future__ import annotations

import json
import urllib.request

import pandas as pd

from common import DATA, WORK, fetch
from electric_eia861 import _norm, county_names

DATASET = "xubh-q36u"
META = f"https://data.cms.gov/provider-data/api/1/metastore/schemas/dataset/items/{DATASET}?show-reference-ids=false"
OUT = DATA / "health_hospitals.csv"
GROUPS = {"MORT": "mortality", "Safety": "safety", "READM": "readmissions"}
# Connecticut's 2022 planning regions replaced its counties in RUCC 2023; CMS still uses county names.
# Counties and regions do not nest: each county goes to the region holding most of it (approximate).
CT_PLANNING = {"fairfield": "09190", "hartford": "09110", "litchfield": "09160", "middlesex": "09130",
               "new haven": "09170", "new london": "09180", "tolland": "09110", "windham": "09150"}

# CMS spellings that do not match the RUCC 2023 names (typos, abbreviations, retired areas).
ALIASES = {("AK", "North Slope Borouh"): "02185", ("AK", "Northwest Artic Borough"): "02188",
           ("AK", "Valdez-Cordova"): "02063",  # Valdez and Cordova are both in Chugach since 2019
           ("DC", "The District"): "11001", ("LA", "E. Baton Rouge"): "22033",
           ("LA", "Jeffrson Davis"): "22053", ("LA", "St. John Baptist"): "22095",
           ("MN", "Lake Of  Woods"): "27077", ("MN", "Yellow Medcine"): "27173",
           ("NE", "Scott Bluff"): "31157"}


def release() -> tuple[str, str]:
    req = urllib.request.Request(META)
    with urllib.request.urlopen(req, timeout=60) as r:
        meta = json.load(r)
    dist = meta["distribution"][0]
    url = dist.get("downloadURL") or dist["data"]["downloadURL"]
    return url, meta["modified"]


def main() -> None:
    url, modified = release()
    path = fetch(url, WORK / "cms" / f"hospital_general_information_{modified}.csv", source_id=f"cms-hgi-{modified}")
    h = pd.read_csv(path, dtype=str)
    out = pd.DataFrame({
        "ccn": h["Facility ID"],
        "name": h["Facility Name"].str.title(),
        "city": h["City/Town"].str.title(),
        "state": h["State"],
        "county_name": h["County/Parish"].str.title(),
        "hospital_type": h["Hospital Type"],
        "ownership": h["Hospital Ownership"],
        "emergency_services": h["Emergency Services"],
        "birthing_friendly": h["Meets criteria for birthing friendly designation"].fillna("N"),
        "star_rating": pd.to_numeric(h["Hospital overall rating"], errors="coerce").astype("Int64"),
    })
    for code, label in GROUPS.items():
        out[f"{label}_measures"] = pd.to_numeric(h[f"Count of Facility {code} Measures"], errors="coerce").astype("Int64")
        out[f"{label}_better"] = pd.to_numeric(h[f"Count of {code} Measures Better"], errors="coerce").astype("Int64")
        out[f"{label}_worse"] = pd.to_numeric(h[f"Count of {code} Measures Worse"], errors="coerce").astype("Int64")

    names = county_names()
    out["key"] = out.state + "|" + out.county_name.fillna("").map(_norm)
    out = out.merge(names, on="key", how="left")
    ct = (out.state == "CT") & out.fips.isna()
    out.loc[ct, "fips"] = out.loc[ct, "county_name"].str.lower().map(CT_PLANNING)
    alias = out.fips.isna()
    out.loc[alias, "fips"] = [ALIASES.get((s, c)) for s, c in zip(out.state[alias], out.county_name[alias])]

    ctx = pd.read_csv(DATA / "context_county.csv", dtype={"fips": str})[["fips", "rucc_2023", "rural"]]
    ctx["rucc_2023"] = ctx.rucc_2023.astype("Int64")
    out = out.merge(ctx, on="fips", how="left")
    rated = out.star_rating.notna()
    out.loc[rated, "star_pctile_in_type"] = (
        out[rated].groupby("hospital_type").star_rating.rank(pct=True, method="average").mul(100).round(1))
    out["cms_release"] = modified
    out["tier"] = "verified"
    out = out.drop(columns="key").sort_values(["state", "fips", "name"])
    out.to_csv(OUT, index=False)
    miss = out[out.fips.isna()]
    print(len(out), "hospitals;", int(rated.sum()), "star-rated;", len(miss), "unmatched to a county FIPS")
    if len(miss):
        print(miss[["ccn", "name", "state", "county_name"]].head(20).to_string())


if __name__ == "__main__":
    main()
