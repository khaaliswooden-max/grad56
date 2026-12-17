"""Hospital star-rating history from the CMS Provider Data archive.

CMS keeps every Care Compare release in yearly archive files. For each year from
2019 R56 takes the first release dated on or after July 1 (CMS refreshes the
overall star rating about once a year), reads Hospital General Information, and
records each hospital's overall star rating. The current release is read by
health_cms.py; this file adds the past.

Archive files are 60-80 MB each and are deleted after the one release is read.

Usage: python health_cms_history.py            # 2019 to last year
"""
from __future__ import annotations

import datetime as dt
import io
import json
import sys
import urllib.request
import zipfile

import pandas as pd

from common import DATA, WORK, fetch

INDEX = "https://data.cms.gov/provider-data/api/1/archive/aggregate/theme/hospitals/relative"
OUT = DATA / "health_hospital_ratings_history.csv"


def annual_archives() -> dict[int, str]:
    with urllib.request.urlopen(INDEX, timeout=60) as r:
        d = json.load(r)["data"]
    return {int(x["name"][-5:-1]): "https://data.cms.gov" + x["url"] for x in d if x["type"] == "annual_theme"}


def mid_year_release(z: zipfile.ZipFile, year: int) -> str:
    rel = sorted(n for n in z.namelist() if n.endswith(".zip"))
    after = [n for n in rel if n.split("_")[-1][:10] >= f"{year}-07-01"]
    return (after or rel)[0]


def read_year(year: int, url: str) -> pd.DataFrame:
    path = fetch(url, WORK / "cms" / f"hospitals_annual_{year}.zip", source_id=f"cms-hospitals-annual-{year}")
    with zipfile.ZipFile(path) as z:
        name = mid_year_release(z, year)
        inner = zipfile.ZipFile(io.BytesIO(z.read(name)))
    member = next(n for n in inner.namelist()
                  if n.lower().replace(" ", "_").endswith("hospital_general_information.csv")
                  or n.endswith("xubh_q36u.csv"))  # mid-2020 releases name files by dataset id
    h = pd.read_csv(inner.open(member), dtype=str, encoding="latin-1")
    h.columns = [c.strip() for c in h.columns]
    ccn = h["Facility ID"] if "Facility ID" in h else h["Provider ID"]  # renamed in 2020
    out = pd.DataFrame({"ccn": ccn.str.zfill(6), "year": year, "release": name.split("_")[-1][:10],
                        "hospital_type": h["Hospital Type"],
                        "star_rating": pd.to_numeric(h["Hospital overall rating"], errors="coerce").astype("Int64")})
    path.unlink()  # keep the sha256 in the archive log, not the 70 MB file
    return out


def main() -> None:
    arch = annual_archives()
    last = dt.date.today().year - 1
    years = [y for y in sorted(arch) if 2019 <= y <= last]
    hist = pd.concat([read_year(y, arch[y]) for y in years])
    hist.to_csv(OUT, index=False)
    print(hist.groupby(["year", "release"]).star_rating.agg(["size", "count"]).to_string())


if __name__ == "__main__":
    main()
