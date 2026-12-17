"""Scoring, method v0.

For every metric, county and period:
  * pctile      percentile inside the county's peer cohort (0-100, 100 = best);
                suppressed county-periods are left out of the ranking;
  * chg_1y      change against the same quarter one year earlier;
  * chg_base    change against the same quarter of the first year on record.
No composite score in v0 (see METHOD.md).
"""
from __future__ import annotations

import pandas as pd

from common import DATA

BROADBAND = {  # metric -> higher is better?
    "mean_down_mbps": True,
    "mean_up_mbps": True,
    "mean_latency_ms": False,
    "share_tests_100_20": True,
}
OUT = DATA / "scores_broadband_county_quarter.csv.gz"


def score_broadband(context: pd.DataFrame | None) -> pd.DataFrame:
    bb = pd.read_csv(DATA / "broadband_ookla_county_quarter.csv", dtype={"fips": str})
    long = bb.melt(id_vars=["fips", "period", "suppressed", "tests"], value_vars=list(BROADBAND),
                   var_name="metric", value_name="value")
    if context is not None:
        long = long.merge(context[["fips", "cohort", "rural", "rucc_2023"]], on="fips", how="left")
    else:
        long["cohort"], long["rural"], long["rucc_2023"] = None, None, None
    long["higher_is_better"] = long.metric.map(BROADBAND)
    ok = long.value.notna() & long.cohort.notna()
    long["pctile"] = float("nan")
    for metric, higher in BROADBAND.items():
        m = ok & (long.metric == metric)
        long.loc[m, "pctile"] = long[m].groupby(["period", "cohort"]).value.rank(pct=True, ascending=higher)
        # a "-US" fallback cohort is ranked against every county nationwide with the same RUCC code
        nat = long[m].groupby(["period", "rucc_2023"]).value.rank(pct=True, ascending=higher)
        us = m & long.cohort.str.endswith("-US", na=False)
        long.loc[us, "pctile"] = nat[us[m].to_numpy()]
    long["pctile"] = (long.pctile * 100).round(0)
    long["year"] = long.period.str[:4].astype(int)
    long["q"] = long.period.str[-1]
    base = long.sort_values("year").groupby(["fips", "metric", "q"]).value.transform(
        lambda s: s.dropna().iloc[0] if s.notna().any() else None)
    prev = long.set_index(["fips", "metric", "q", "year"]).value
    key = list(zip(long.fips, long.metric, long.q, long.year - 1))
    long["chg_1y"] = (long.value.to_numpy() - prev.reindex(key).to_numpy()).round(2)
    long["chg_base"] = (long.value - base).round(2)
    long = long.drop(columns=["year", "q"])
    long.sort_values(["period", "metric", "fips"]).to_csv(OUT, index=False)
    return long


if __name__ == "__main__":
    ctx_path = DATA / "context_county.csv"
    ctx = pd.read_csv(ctx_path, dtype={"fips": str}) if ctx_path.exists() else None
    s = score_broadband(ctx)
    print(len(s), "rows;", "cohorts present" if ctx is not None else "no context yet: percentiles empty")
