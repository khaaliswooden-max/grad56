"""Broadband performance layer, v0: measured fixed broadband by county and quarter.

Source: Ookla for Good open data, fixed-network performance tiles (zoom-16 web
Mercator tiles, ~610 m at the equator), quarterly since 2019 Q1, licensed
CC BY-NC-SA 4.0. Each tile row carries the mean download, upload and latency of
the speed tests run inside it that quarter.

What this measures: the broadband a county's residents actually get, across all
providers combined. It is a community-level performance metric, not yet a
per-vendor one; provider attribution needs the FCC Broadband Data Collection
(see sources.yaml, `fcc-bdc`).

Method:
  * a tile is assigned to the county containing its centre point;
  * county means are weighted by test count (Ookla's own guidance);
  * share_tests_100_20 = share of tests in tiles whose mean is at least
    100 Mbps down and 20 Mbps up (the FCC's current "served" speed);
  * a county-quarter with fewer than MIN_TESTS tests is published with
    suppressed = true and no metric values.

Usage: python broadband_ookla.py 2026Q3 [2026Q2 ...]   (or "all")
"""
from __future__ import annotations

import math
import sys

import geopandas as gpd
import numpy as np
import pandas as pd
import pyarrow.parquet as pq

import counties
from common import DATA, WORK, fetch

BASE = "https://ookla-open-data.s3.amazonaws.com/parquet/performance/type=fixed"
MIN_TESTS = 100
OUT = DATA / "broadband_ookla_county_quarter.csv"
COLS = ["quadkey", "avg_d_kbps", "avg_u_kbps", "avg_lat_ms", "tests", "devices"]


def url_for(year: int, q: int) -> str:
    month = {1: "01", 2: "04", 3: "07", 4: "10"}[q]
    return f"{BASE}/year={year}/quarter={q}/{year}-{month}-01_performance_fixed_tiles.parquet"


def quadkey_centres(qk: pd.Series) -> tuple[np.ndarray, np.ndarray]:
    """Centre lon/lat of each quadkey tile."""
    z = qk.str.len().to_numpy()
    x = np.zeros(len(qk), dtype=np.int64)
    y = np.zeros(len(qk), dtype=np.int64)
    arr = qk.to_numpy()
    for i, key in enumerate(arr):
        xi = yi = 0
        for ch in key:
            d = ord(ch) - 48
            xi = (xi << 1) | (d & 1)
            yi = (yi << 1) | (d >> 1)
        x[i], y[i] = xi, yi
    n = 2.0 ** z
    lon = (x + 0.5) / n * 360.0 - 180.0
    lat = np.degrees(np.arctan(np.sinh(math.pi * (1 - 2 * (y + 0.5) / n))))
    return lon, lat


def process(year: int, q: int, cty: gpd.GeoDataFrame) -> pd.DataFrame:
    path = WORK / "ookla" / f"{year}q{q}.parquet"
    fetch(url_for(year, q), path, source_id="ookla-fixed-tiles")
    t = pq.read_table(path, columns=COLS).to_pandas()
    lon, lat = quadkey_centres(t["quadkey"])
    # rough box around the 50 states, DC and Puerto Rico before the exact join
    keep = (lon > -180) & (lon < -64) & (lat > 17) & (lat < 72)
    t = t.loc[keep].copy()
    pts = gpd.GeoDataFrame(t, geometry=gpd.points_from_xy(lon[keep], lat[keep]), crs="EPSG:4326")
    j = gpd.sjoin(pts, cty[["fips", "geometry"]], predicate="within", how="inner")
    j["served"] = (j.avg_d_kbps >= 100_000) & (j.avg_u_kbps >= 20_000)
    w = j.tests
    g = j.assign(wd=j.avg_d_kbps * w, wu=j.avg_u_kbps * w, wl=j.avg_lat_ms * w, ws=j.served * w)
    agg = g.groupby("fips").agg(tiles=("quadkey", "size"), tests=("tests", "sum"), devices=("devices", "sum"),
                                wd=("wd", "sum"), wu=("wu", "sum"), wl=("wl", "sum"), ws=("ws", "sum"))
    out = pd.DataFrame({
        "fips": agg.index, "period": f"{year}Q{q}", "tiles": agg.tiles, "tests": agg.tests, "devices": agg.devices,
        "mean_down_mbps": (agg.wd / agg.tests / 1000).round(1),
        "mean_up_mbps": (agg.wu / agg.tests / 1000).round(1),
        "mean_latency_ms": (agg.wl / agg.tests).round(1),
        "share_tests_100_20": (agg.ws / agg.tests).round(3),
    }).reset_index(drop=True)
    out["suppressed"] = out.tests < MIN_TESTS
    out.loc[out.suppressed, ["mean_down_mbps", "mean_up_mbps", "mean_latency_ms", "share_tests_100_20"]] = np.nan
    out["source_id"] = "ookla-fixed-tiles"
    out["tier"] = "verified"
    path.unlink()  # raw tiles are large; the archive log keeps url + sha256
    return out


def periods(args: list[str]) -> list[tuple[int, int]]:
    if args == ["all"]:
        return [(y, q) for y in range(2019, 2027) for q in range(1, 5) if (y, q) <= (2026, 3)]
    return [(int(a[:4]), int(a[-1])) for a in args]


def main(args: list[str]) -> None:
    cty = counties.load()
    prev = pd.read_csv(OUT, dtype={"fips": str}) if OUT.exists() else pd.DataFrame()
    for year, q in periods(args):
        label = f"{year}Q{q}"
        if not prev.empty and (prev.period == label).any():
            print("skip", label)
            continue
        df = process(year, q, cty)
        prev = pd.concat([prev, df], ignore_index=True)
        prev.sort_values(["period", "fips"]).to_csv(OUT, index=False)
        print(label, len(df), "counties,", int(df.suppressed.sum()), "suppressed")


if __name__ == "__main__":
    main(sys.argv[1:])
