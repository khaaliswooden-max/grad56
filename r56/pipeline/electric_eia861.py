"""Electric performance layer, v0: reliability by utility, the first per-vendor metric.

Source: EIA Form EIA-861 annual files (Reliability and Service Territory sheets).
Utilities report SAIDI (average outage minutes per customer per year) and SAIFI
(average interruptions per customer per year), with and without major event
days, under the IEEE 1366 standard. Lower is better for both.

Vendor score: a utility's percentile among peer utilities (same ownership type
and customer-count band) for the same year.
County view: every utility EIA lists as serving the county, with its scores.
EIA does not report customers by county, so R56 does not average utilities
into one county number; it lists them.

Status: written, not yet run. www.eia.gov is blocked from the build
environment; first run will confirm the sheet layout.
"""
from __future__ import annotations

import sys
import zipfile

import pandas as pd

from common import DATA, WORK, fetch

ZIP = "https://www.eia.gov/electricity/data/eia861/zip/f861{year}.zip"
OUT_UTIL = DATA / "electric_utility_year.csv"
OUT_COUNTY = DATA / "electric_county_utilities.csv"
SIZE_BANDS = [0, 5_000, 20_000, 100_000, 1_000_000, float("inf")]


def _sheet(z: zipfile.ZipFile, stem: str) -> pd.DataFrame:
    name = next(n for n in z.namelist() if stem.lower() in n.lower() and n.lower().endswith((".xlsx", ".xls")))
    raw = pd.read_excel(z.open(name), header=None, dtype=str)
    hdr = raw.index[raw.apply(lambda r: r.astype(str).str.contains("Utility Number", case=False).any(), axis=1)][0]
    top = raw.iloc[hdr - 1].ffill() if hdr > 0 else pd.Series([""] * raw.shape[1])
    cols = [(f"{t} | {b}" if isinstance(t, str) and t.strip() and t != b else str(b)).strip()
            for t, b in zip(top, raw.iloc[hdr])]
    df = raw.iloc[hdr + 1:].copy()
    df.columns = cols
    return df


def _col(df: pd.DataFrame, *needles: str) -> str:
    for c in df.columns:
        if all(n.lower() in c.lower() for n in needles):
            return c
    raise KeyError(needles)


def process(year: int) -> tuple[pd.DataFrame, pd.DataFrame]:
    path = fetch(ZIP.format(year=year), WORK / "eia861" / f"f861{year}.zip", source_id=f"eia-861-{year}")
    with zipfile.ZipFile(path) as z:
        rel = _sheet(z, "Reliability")
        ter = _sheet(z, "Service_Territory")
    num = lambda s: pd.to_numeric(s, errors="coerce")  # noqa: E731
    u = pd.DataFrame({
        "utility_id": rel[_col(rel, "Utility Number")].str.strip(),
        "utility_name": rel[_col(rel, "Utility Name")],
        "state": rel[_col(rel, "State")],
        "ownership": rel[_col(rel, "Ownership")],
        "saidi_with_med": num(rel[_col(rel, "IEEE", "SAIDI With MED")]),
        "saifi_with_med": num(rel[_col(rel, "IEEE", "SAIFI With MED")]),
        "saidi_without_med": num(rel[_col(rel, "IEEE", "SAIDI Without MED")]),
        "saifi_without_med": num(rel[_col(rel, "IEEE", "SAIFI Without MED")]),
        "customers": num(rel[_col(rel, "IEEE", "Number of Customers")]),
    })
    u = u.dropna(subset=["saidi_with_med"])
    u["year"] = year
    u["size_band"] = pd.cut(u.customers, SIZE_BANDS, labels=["<5k", "5-20k", "20-100k", "100k-1M", "1M+"])
    u["peer_group"] = u.ownership.str.strip() + " / " + u.size_band.astype(str)
    for m in ["saidi_with_med", "saifi_with_med", "saidi_without_med", "saifi_without_med"]:
        # lower is better: percentile = share of peers doing worse
        u[f"{m}_pctile"] = (u.groupby("peer_group")[m].rank(pct=True, ascending=False) * 100).round(0)
    u["source_id"] = f"eia-861-{year}"
    u["tier"] = "verified"
    t = pd.DataFrame({
        "utility_id": ter[_col(ter, "Utility Number")].str.strip(),
        "state": ter[_col(ter, "State")].str.strip(),
        "county_name": ter[_col(ter, "County")].str.strip(),
    }).drop_duplicates()
    t["year"] = year
    return u, t


if __name__ == "__main__":
    years = [int(a) for a in sys.argv[1:]] or [2024]
    us, ts = zip(*(process(y) for y in years))
    pd.concat(us).to_csv(OUT_UTIL, index=False)
    pd.concat(ts).to_csv(OUT_COUNTY, index=False)  # county names; joined to FIPS in score.py
