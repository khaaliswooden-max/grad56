"""Write the public scorecards: one Markdown page per rural Texas county + one JSON file.

Rural Texas = Texas counties with RUCC 2023 code 4-9 (nonmetro): 168 counties,
GRAD's working denominator since 2026-12-17.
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
    if unit == "share":
        return f"{v:.0%}"
    return f"{v:.2f}" if unit == "x" else f"{v:,.1f}"


def pint(v):
    return "—" if pd.isna(v) else str(int(v))


def money(v, unit):
    return ("$" if unit == "USD" else "") + f"{float(v):,.0f}"


def fmt_chg(v, unit):
    if pd.isna(v):
        return "—"
    return f"{v * 100:+.0f} pts" if unit == "share" else f"{v:+,.1f}"


def main() -> None:
    ctx = pd.read_csv(DATA / "context_county.csv", dtype={"fips": str})
    sc = pd.read_csv(DATA / "scores_broadband_county_quarter.csv.gz", dtype={"fips": str})
    ctx["rucc_2023"] = ctx.rucc_2023.astype("Int64")
    tx = ctx[(ctx.state_fips.astype(str).str.zfill(2) == "48") & ctx.rural].sort_values("name")
    latest = sc.period.max()
    eu_all = pd.read_csv(DATA / "electric_utility_year.csv", dtype={"utility_id": str})
    eu_all = eu_all[eu_all.state == "TX"]
    ey = int(eu_all.year.max())
    prior = eu_all[eu_all.year == ey - 1].set_index("utility_id").saidi_without_med
    eu = eu_all[eu_all.year == ey].copy()
    eu["saidi_chg_1y"] = eu.utility_id.map(prior).rsub(eu.saidi_without_med)
    ter = pd.read_csv(DATA / "electric_county_utilities.csv", dtype={"utility_id": str, "fips": str})
    ter = ter[ter.year == ey][["utility_id", "fips"]]
    first = sc.period[sc.period.str.endswith(latest[-1])].min()
    hosp = pd.read_csv(DATA / "health_hospitals.csv", dtype={"fips": str, "ccn": str})
    hosp["star_rating"] = hosp.star_rating.astype("Int64")
    hrel = hosp.cms_release.iloc[0]
    led = pd.read_csv(ROOT / "commitments" / "commitments.csv", dtype=str)
    OUTDIR.mkdir(parents=True, exist_ok=True)
    cards, index_rows = [], []
    for _, c in tx.iterrows():
        rows = sc[(sc.fips == c.fips) & (sc.period == latest)].set_index("metric")
        metrics = []
        lines = [f"# {c['name']} County, Texas: R56 scorecard", "",
                 f"FIPS {c.fips} · RUCC 2023 code {c.rucc_2023} · peer cohort `{c.cohort}` · "
                 f"population {int(c.population):,} ({c.population_source}; {c.pop_change_since_2020:+.1%} since 2020) · "
                 f"generated {today()}", "",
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
        lines += ["", f"## Electric reliability, by utility ({ey})", "",
                  "Every utility EIA lists as serving this county. Outage minutes and interruptions per customer, "
                  "excluding major event days. Percentile is against peer utilities (same ownership type and "
                  "size), 100 = most reliable. A utility's number covers its whole system in the state, not just "
                  "this county.", ""]
        serv = ter[(ter.fips == c.fips)].merge(eu, on="utility_id", how="inner").drop_duplicates("utility_id")
        if serv.empty:
            lines += ["No reliability report on file for the utilities EIA lists here.", ""]
        else:
            lines += ["| Utility | Ownership | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Standard |",
                      "| --- | --- | --- | --- | --- | --- | --- | --- |"]
            for _, u in serv.sort_values("customers", ascending=False).iterrows():
                lines.append(f"| {u.utility_name} | {u.ownership} | {fmt(u.saidi_without_med, "min")} | "
                             f"{pint(u.saidi_without_med_pctile)} | {fmt_chg(u.saidi_chg_1y, 'min')} | "
                             f"{fmt(u.saifi_without_med, "x")} | {pint(u.saifi_without_med_pctile)} | {u.standard} |")
            lines.append("")
        lines += [f"## Hospitals ({hrel} CMS release)", "",
                  "Every Medicare-certified hospital CMS lists in this county. Star rating is CMS's overall rating "
                  "(1-5); percentile is against hospitals of the same type nationwide (100 = best). Most critical "
                  "access hospitals report too few measures for a star rating. Measure columns count the "
                  "hospital's mortality, safety and readmission measures CMS rates worse than the national rate.", ""]
        hs = hosp[hosp.fips == c.fips].sort_values("name")
        if hs.empty:
            lines += ["No Medicare-certified hospital in this county.", ""]
        else:
            lines += ["| Hospital | Type | Emergency | Stars | Percentile in type | Measures worse than national |",
                      "| --- | --- | --- | --- | --- | --- |"]
            for _, h in hs.iterrows():
                worse = sum(int(h[f"{g}_worse"]) for g in ("mortality", "safety", "readmissions") if pd.notna(h[f"{g}_worse"]))
                lines.append(f"| {h['name']} ({h.city}) | {h.hospital_type} | {h.emergency_services} | "
                             f"{'not rated' if pd.isna(h.star_rating) else int(h.star_rating)} | "
                             f"{pint(h.star_pctile_in_type)} | {worse} |")
            lines.append("")
        cl = led[led.county_fips == c.fips].sort_values("due_on")
        lines += ["## Commitments", ""]
        if cl.empty:
            lines += ["No vendor commitments recorded for this county yet. The ledger format is in "
                      "`r56/commitments/`.", ""]
        else:
            lines += ["Dated, sourced promises from public documents, scored when due. "
                      "Status is computed from the ledger rules in `r56/commitments/schema.yaml`.", "",
                      "| Vendor | Kind | Promise | Due | Delivered | Status | Source |",
                      "| --- | --- | --- | --- | --- | --- | --- |"]
            for _, k in cl.iterrows():
                dv = "—" if pd.isna(k.delivered_value) else money(k.delivered_value, k.unit)
                lines.append(f"| {k.vendor} | {k.kind.replace('_', ' ')} | {money(k.promised_value, k.unit)} {k.metric} | "
                             f"{k.due_on} | {dv} | {k.status} | [{k.source_tier}]({k.source_url}) |")
            lines.append("")
        lines += [
                  "Method: [r56/METHOD.md](../../METHOD.md). Sources and archive: "
                  "[r56/sources.yaml](../../sources.yaml), `r56/data/source-archive.jsonl`.", ""]
        fname = f"{c.fips}-{slug(c['name'])}.md"
        (OUTDIR / fname).write_text("\n".join(lines))
        cards.append({"fips": c.fips, "name": c["name"], "rucc_2023": int(c.rucc_2023), "cohort": c.cohort,
                      "population": int(c.population), "period": latest, "suppressed": supp, "broadband": metrics,
                      "utilities": serv.utility_id.tolist(),
                      "hospitals": [{"ccn": h.ccn, "name": h["name"], "city": h.city, "type": h.hospital_type,
                                     "emergency": h.emergency_services,
                                     "stars": None if pd.isna(h.star_rating) else int(h.star_rating),
                                     "pctile": None if pd.isna(h.star_pctile_in_type) else int(h.star_pctile_in_type)}
                                    for _, h in hs.iterrows()],
                      "commitments": [{"vendor": k.vendor,
                                       "promise": f"{money(k.promised_value, k.unit)} {k.metric}",
                                       "due_on": k.due_on, "status": k.status,
                                       "delivered": None if pd.isna(k.delivered_value) else money(k.delivered_value, k.unit),
                                       "source_url": k.source_url, "source_tier": k.source_tier}
                                      for _, k in cl.iterrows()]})
        dl = rows.loc["mean_down_mbps"] if "mean_down_mbps" in rows.index else None
        index_rows.append(f"| [{c['name']}]({fname}) | {c.rucc_2023} | {int(c.population):,} | "
                          f"{fmt(None if dl is None else dl.value, 'Mbps')} | "
                          f"{'—' if dl is None or pd.isna(dl.pctile) else int(dl.pctile)} |")
    (OUTDIR / "README.md").write_text("\n".join([
        "# R56 scorecards: rural Texas", "",
        f"{len(tx)} Texas counties are nonmetro under RUCC 2023 (codes 4-9). The GRAD monopoly plan's working "
        "denominator uses the same definition.", "",
        f"Latest period: {latest}. Generated {today()}.", "",
        "Vendor views: [Texas electric utilities](utilities.md) · [rural Texas hospitals](hospitals.md) · "
        "[promises made in rural Texas](commitments.md).", "",
        "| County | RUCC 2023 | Population | Download, Mbps | Download percentile in cohort |",
        "| --- | --- | --- | --- | --- |", *index_rows, ""]))
    # vendor view: every Texas utility with a reliability report
    ut = ["# R56 vendor scorecard: Texas electric utilities", "",
          f"EIA-861 {ey}, outage minutes and interruptions per customer excluding major event days. Percentile is "
          "against peer utilities nationwide with the same ownership type and size band (100 = most reliable).", "",
          "| Utility | Ownership | Customers | Outage minutes | Percentile | 1-year change | Interruptions | Percentile | Peer group (n) |",
          "| --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    for _, u in eu.sort_values("saidi_without_med_pctile", ascending=False).iterrows():
        ut.append(f"| {u.utility_name} | {u.ownership} | {u.customers:,.0f} | {fmt(u.saidi_without_med, "min")} | "
                  f"{pint(u.saidi_without_med_pctile)} | {fmt_chg(u.saidi_chg_1y, 'min')} | {fmt(u.saifi_without_med, "x")} | "
                  f"{pint(u.saifi_without_med_pctile)} | {u.peer_group} ({int(u.peer_group_size)}) |")
    (OUTDIR / "utilities.md").write_text("\n".join(ut + [""]))
    # vendor view: every hospital in a rural Texas county
    rh = hosp[hosp.fips.isin(tx.fips)].merge(tx[["fips", "name"]].rename(columns={"name": "county"}), on="fips")
    ht = ["# R56 vendor scorecard: rural Texas hospitals", "",
          f"CMS Care Compare, {hrel} release. {len(rh)} Medicare-certified hospitals in the {len(tx)} rural Texas "
          f"counties; {int(rh.star_rating.notna().sum())} carry a CMS star rating. Percentile is against hospitals of "
          "the same type nationwide (100 = best).", "",
          "| Hospital | County | Type | Ownership | Emergency | Stars | Percentile in type | Mortality worse | Safety worse | Readmissions worse |",
          "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    for _, h in rh.sort_values(["county", "name"]).iterrows():
        ht.append(f"| {h['name']} | {h.county} | {h.hospital_type} | {h.ownership} | {h.emergency_services} | "
                  f"{'not rated' if pd.isna(h.star_rating) else int(h.star_rating)} | {pint(h.star_pctile_in_type)} | "
                  f"{pint(h.mortality_worse)} | {pint(h.safety_worse)} | {pint(h.readmissions_worse)} |")
    (OUTDIR / "hospitals.md").write_text("\n".join(ht + [""]))
    # vendor view: promise record of every company with a commitment in a rural Texas county
    rl = led[led.county_fips.isin(tx.fips)].drop_duplicates(["vendor_id", "metric"])  # one row per promise, not per county
    due = rl[rl.status.isin(["kept", "partial", "missed"])]
    vs = due.groupby("vendor").status.value_counts().unstack(fill_value=0).reindex(columns=["kept", "partial", "missed"], fill_value=0)
    vs["scored"] = vs.sum(axis=1)
    vs["share_kept"] = vs.kept / vs.scored
    vs["open"] = rl[rl.status == "open"].groupby("vendor").size().reindex(vs.index, fill_value=0)
    lt = ["# R56 vendor scorecard: promises made in rural Texas", "",
          f"Commitment Ledger, Chapter 313 agreements (Texas Comptroller, report year 2023). {rl.vendor_id.nunique()} "
          f"agreements in rural Texas counties, {len(rl)} promises, {len(due)} already due. A promise is kept when the "
          "reported value meets the promised value by the due date, partial at 80% or more, missed below that. "
          "Investment promises are the estimate given in the application, not the legal minimum.", "",
          "| Company | Promises due | Kept | Partial | Missed | Share kept | Not yet due |",
          "| --- | --- | --- | --- | --- | --- | --- |"]
    for v, r in vs.sort_values(["scored", "share_kept"], ascending=False).iterrows():
        lt.append(f"| {v} | {int(r.scored)} | {int(r.kept)} | {int(r.partial)} | {int(r.missed)} | {r.share_kept:.0%} | {int(r.open)} |")
    (OUTDIR / "commitments.md").write_text("\n".join(lt + [""]))
    (DATA / "scorecards_texas.json").write_text(json.dumps(
        {"generated": today(), "period": latest, "electric_year": ey, "cms_release": hrel,
         "utilities": [{"id": u.utility_id, "name": u.utility_name, "ownership": u.ownership,
                        "customers": None if pd.isna(u.customers) else int(u.customers),
                        "saidi": None if pd.isna(u.saidi_without_med) else round(float(u.saidi_without_med), 1),
                        "saidi_pctile": None if pd.isna(u.saidi_without_med_pctile) else int(u.saidi_without_med_pctile),
                        "saifi": None if pd.isna(u.saifi_without_med) else round(float(u.saifi_without_med), 2),
                        "saifi_pctile": None if pd.isna(u.saifi_without_med_pctile) else int(u.saifi_without_med_pctile),
                        "peer_group": u.peer_group} for _, u in eu.iterrows()],
         "counties": cards}, indent=1))
    print(len(tx), "Texas rural scorecards written for", latest)


if __name__ == "__main__":
    main()
