"""Electric performance layer, v0: reliability by utility, the first per-vendor metric.

Source: EIA Form EIA-861 annual files (Reliability and Service Territory workbooks).
Utilities report SAIDI (average outage minutes per customer per year) and SAIFI
(average interruptions per customer per year), with and without major event
days (MED). Most report under the IEEE 1366 standard; some report under another
standard. R56 uses IEEE when present, else the other standard, and records which.
Lower is better for both.

Vendor score: a utility's percentile among peer utilities (same ownership type
and customer-count band) in the same year, on SAIDI and SAIFI without MED
(the day-to-day reliability a utility controls most directly).
County view: every utility EIA lists as serving the county, with its scores.
EIA does not report customers by county, so R56 lists utilities rather than
averaging them into one county number.

Usage: python electric_eia861.py            # 2019-2025
"""
from __future__ import annotations

import re
import sys
import unicodedata
import zipfile

import pandas as pd

from common import DATA, WORK, fetch

URLS = ["https://www.eia.gov/electricity/data/eia861/zip/f861{y}.zip",
        "https://www.eia.gov/electricity/data/eia861/archive/zip/f861{y}.zip"]
OUT_UTIL = DATA / "electric_utility_year.csv"
OUT_COUNTY = DATA / "electric_county_utilities.csv"
SIZE_BANDS = [0, 5_000, 20_000, 100_000, 1_000_000, float("inf")]
SIZE_LABELS = ["<5k", "5k-20k", "20k-100k", "100k-1M", "1M+"]
# positional columns in the Reliability sheets, layout checked on 2019-2025: 2021 onward has three
# header rows; 2019 and 2020 have two, and 2019 has an extra "Short Form" column after Ownership.
HEADER_ROWS = {2019: 2, 2020: 2}
COL_SHIFT = {2019: 1}
IEEE = {"saidi_with_med": 5, "saifi_with_med": 6, "saidi_without_med": 8, "saifi_without_med": 9, "customers": 14}
OTHER = {"saidi_with_med": 17, "saifi_with_med": 18, "saidi_without_med": 20, "saifi_without_med": 21, "customers": 23}


def _fetch(year: int):
    last = None
    dest = WORK / "eia861" / f"f861{year}.zip"
    for u in URLS:
        try:
            path = fetch(u.format(y=year), dest, source_id=f"eia-861-{year}")
            if zipfile.is_zipfile(path):
                return path
            path.unlink()  # EIA answers a moved file with an HTML page, not a 404
            last = "not a zip"
        except Exception as e:  # noqa: BLE001
            last = e
    raise RuntimeError(f"EIA-861 {year} not reachable: {last}")


def _member(z: zipfile.ZipFile, stem: str) -> str:
    return next(n for n in z.namelist() if n.lower().startswith(stem.lower()) and n.lower().endswith(".xlsx"))


def reliability(z: zipfile.ZipFile, year: int) -> pd.DataFrame:
    name = _member(z, f"Reliability_{year}")
    frames = []
    for sheet in ("Reliability_States", "Reliability_Territories"):
        raw = pd.read_excel(z.open(name), sheet_name=sheet, header=None, skiprows=HEADER_ROWS.get(year, 3))
        sh = COL_SHIFT.get(year, 0)
        num = lambda c: pd.to_numeric(raw[c + sh], errors="coerce")  # noqa: E731
        base = pd.DataFrame({"utility_id": pd.to_numeric(raw[1], errors="coerce").astype("Int64").astype(str), "utility_name": raw[2],
                             "state": raw[3], "ownership": raw[4]})
        ieee = pd.DataFrame({k: num(c) for k, c in IEEE.items()})
        oth = pd.DataFrame({k: num(c) for k, c in OTHER.items()})
        use_ieee = ieee.saidi_without_med.notna()
        vals = ieee.where(use_ieee, oth, axis=0)
        f = pd.concat([base, vals], axis=1)
        f["standard"] = use_ieee.map({True: "IEEE 1366", False: "other"})
        frames.append(f)
    u = pd.concat(frames, ignore_index=True)
    u = u[u.utility_id.str.fullmatch(r"\d+") & u.saidi_without_med.notna()].copy()
    u["year"] = year
    u["size_band"] = pd.cut(u.customers, SIZE_BANDS, labels=SIZE_LABELS, right=False).astype(str)
    u["peer_group"] = u.ownership.str.strip() + " / " + u.size_band
    for m in ["saidi_without_med", "saifi_without_med", "saidi_with_med", "saifi_with_med"]:
        # lower is better: highest percentile = fewest outage minutes in the peer group
        u[f"{m}_pctile"] = (u.groupby("peer_group")[m].rank(pct=True, ascending=False) * 100).round(0)
    u["peer_group_size"] = u.groupby("peer_group").utility_id.transform("size")
    u["source_id"] = f"eia-861-{year}"
    u["tier"] = "verified"
    return u


def _norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower().replace("saint ", "st ").replace("st. ", "st ").replace("ste. ", "ste ")
    s = re.sub(r"\b(county|parish|borough|census area|municipality|city and borough|municipio|planning region)\b", "", s)
    return re.sub(r"[^a-z0-9]", "", s)


def territory(z: zipfile.ZipFile, year: int, names: pd.DataFrame) -> pd.DataFrame:
    name = _member(z, f"Service_Territory_{year}")
    t = pd.concat([pd.read_excel(z.open(name), sheet_name=s, dtype=str) for s in ("Counties_States", "Counties_Territories")])
    t["Utility Number"] = t["Utility Number"].str.replace(r"\.0$", "", regex=True)
    t = t.rename(columns={"Utility Number": "utility_id", "State": "state", "County": "county_name"})
    t["key"] = t.state.str.strip() + "|" + t.county_name.fillna("").map(_norm)
    t = t.merge(names[["key", "fips"]], on="key", how="left")
    t["year"] = year
    return t[["year", "utility_id", "state", "county_name", "fips"]].drop_duplicates()


def county_names() -> pd.DataFrame:
    """state abbreviation + normalized county name -> FIPS, from the RUCC 2023 file."""
    r = pd.read_csv(WORK / "ers" / "rucc2023.csv", dtype=str, encoding="latin-1")
    r = r.drop_duplicates("FIPS")
    return pd.DataFrame({"fips": r.FIPS.str.zfill(5), "key": r.State + "|" + r.County_Name.map(_norm)})


def main(years: list[int]) -> None:
    bad = [y for y in years if y < 2019]
    if bad:
        raise SystemExit(f"layout not verified for {bad}; supported from 2019")
    names = county_names()
    us, ts = [], []
    for y in years:
        with zipfile.ZipFile(_fetch(y)) as z:
            us.append(reliability(z, y))
            ts.append(territory(z, y, names))
    u, t = pd.concat(us), pd.concat(ts)
    u.to_csv(OUT_UTIL, index=False)
    t.to_csv(OUT_COUNTY, index=False)
    print(len(u), "utility-years with reliability;", t.fips.isna().sum(), "of", len(t), "territory rows unmatched to FIPS")
    print(t[t.fips.isna()].head(15).to_string())


if __name__ == "__main__":
    main([int(a) for a in sys.argv[1:]] or list(range(2019, 2026)))
