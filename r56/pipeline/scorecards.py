"""Write the public scorecards: one Markdown page per rural Texas county + one JSON file.

Rural Texas = Texas counties with RUCC 2023 code 4-9 (nonmetro). The monopoly
plan's working denominator is 174 (Texas Comptroller, Fiscal Notes Aug 2023);
the count printed here is whatever RUCC 2023 yields, and the README states both.
"""
from __future__ import annotations

import json
import re

import pandas as pd

from common import DATA, ROOT, today

OUTDIR = ROOT / "scorecards" / "texas"
LABEL = {
    "mean_down_mbps": ("Download speed, measured", "Mbps"),
    "mean_up_mbps": ("Upload speed, measured", "Mbps"),
    "mean_latency_ms": ("Latency, measured", "ms"),
    "share_tests_100_20": ("Tests at 100/20 Mbps or better", "share"),
}


def slug(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def fmt(v, unit):
    if pd.isna(v):
        return "—"
    return f"{v:.0%}" if unit == "share" else f"{v:,.1f}"


def fmt_chg(v, unit):
    if pd.isna(v):
        return "—"
    return f"{v * 100:+.0f} pts" if unit == "share" else f"{v:+,.1f}"


def main() -> None:
    ctx = pd.read_csv(DATA / "context_county.csv", dtype={"fips": str})
    sc = pd.read_csv(DATA / "scores_broadband_county_quarter.csv", dtype={"fips": str})
    tx = ctx[(ctx.state_fips.astype(str).str.zfill(2) == "48") & ctx.rural].sort_values("name")
    latest = sc.period.max()
    first = sc.period[sc.period.str.endswith(latest[-1])].min()
    OUTDIR.mkdir(parents=True, exist_ok=True)
    cards, index_rows = [], []
    for _, c in tx.iterrows():
        rows = sc[(sc.fips == c.fips) & (sc.period == latest)].set_index("metric")
        metrics = []
        lines = [f"# {c['name']} County, Texas: R56 scorecard", "",
                 f"FIPS {c.fips} · RUCC 2023 code {c.rucc_2023} · peer cohort `{c.cohort}` · "
                 f"population {int(c.population):,} ({c.population_source}) · generated {today()}", "",
                 f"## Broadband, measured ({latest})", "",
                 "All providers combined, from Ookla open speed-test data. Percentile is against the county's "
                 f"peer cohort (100 = best). Long-run change is against {first}.", "",
                 "| Metric | Value | Percentile in cohort | 1-year change | Change since " + first + " |",
                 "| --- | --- | --- | --- | --- |"]
        for m, (name, unit) in LABEL.items():
            r = rows.loc[m] if m in rows.index else None
            v = None if r is None else r.value
            p = None if r is None else r.pctile
            lines.append(f"| {name} | {fmt(v, unit)} | {'—' if r is None or pd.isna(p) else int(p)} | "
                         f"{'—' if r is None else fmt_chg(r.chg_1y, unit)} | "
                         f"{'—' if r is None else fmt_chg(r.chg_base, unit)} |")
            metrics.append({"metric": m, "value": None if r is None or pd.isna(v) else float(v),
                            "pctile": None if r is None or pd.isna(p) else int(p),
                            "chg_1y": None if r is None or pd.isna(r.chg_1y) else float(r.chg_1y),
                            "chg_base": None if r is None or pd.isna(r.chg_base) else float(r.chg_base)})
        supp = bool(rows.suppressed.iloc[0]) if len(rows) else True
        if supp:
            lines += ["", f"Fewer than 100 speed tests this quarter: values suppressed."]
        lines += ["", "## Electric reliability", "",
                  "Pending: utility reliability by vendor (EIA-861) lands once the data host is reachable.", "",
                  "## Commitments", "",
                  "No vendor commitments recorded for this county yet. The ledger format is in "
                  "`r56/commitments/`.", "",
                  "Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: "
                  "[r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.", ""]
        fname = f"{c.fips}-{slug(c['name'])}.md"
        (OUTDIR / fname).write_text("\n".join(lines))
        cards.append({"fips": c.fips, "name": c["name"], "rucc_2023": int(c.rucc_2023), "cohort": c.cohort,
                      "population": int(c.population), "period": latest, "suppressed": supp, "broadband": metrics})
        dl = rows.loc["mean_down_mbps"] if "mean_down_mbps" in rows.index else None
        index_rows.append(f"| [{c['name']}]({fname}) | {c.rucc_2023} | {int(c.population):,} | "
                          f"{fmt(None if dl is None else dl.value, 'Mbps')} | "
                          f"{'—' if dl is None or pd.isna(dl.pctile) else int(dl.pctile)} |")
    (OUTDIR / "README.md").write_text("\n".join([
        "# R56 scorecards: rural Texas", "",
        f"{len(tx)} Texas counties are nonmetro under RUCC 2023 (codes 4-9). The GRAD monopoly plan's working "
        "denominator is 174 (Texas Comptroller, Fiscal Notes Aug 2023); the two definitions differ slightly.", "",
        f"Latest period: {latest}. Generated {today()}.", "",
        "| County | RUCC 2023 | Population | Download, Mbps | Download percentile in cohort |",
        "| --- | --- | --- | --- | --- |", *index_rows, ""]))
    (DATA / "scorecards_texas.json").write_text(json.dumps(
        {"generated": today(), "period": latest, "counties": cards}, indent=1))
    print(len(tx), "Texas rural scorecards written for", latest)


if __name__ == "__main__":
    main()
