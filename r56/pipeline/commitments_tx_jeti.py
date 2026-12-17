"""Commitment Ledger: Texas JETI agreements (Jobs, Energy, Technology and Innovation Act).

JETI (Gov't Code ch. 403, subch. T) replaced Chapter 313 in 2023. A school
district caps a project's taxable value; in return the company must, under
Sec. 403.604(b), create the required jobs and make the required investment "by the
end of the first tax year of the incentive period". R56 therefore sets due_on to
December 31 of the first incentive year.

Inputs (all public, Texas Comptroller):
  - current-agreements page: one row per executed agreement, with proposed
    investment and minimum required jobs ("N/A" for electric generation, which
    Sec. 403.604(a) exempts from the jobs test).
  - open-data table `jeti`: school district TEA id (first three digits = county
    number) and the posted file list, including any biennial report.
  - 2026 biennial reports (text PDFs): agreement date, first incentive year,
    required and actual jobs, required and actual investment.

Up to three promises per agreement:
  - required jobs (current-agreements table)
  - required investment (biennial report; only where a report is posted)
  - proposed investment (current-agreements table)
Delivered values come from the biennial report. Where no report is posted, the
first incentive year comes from Exhibit A of the scanned agreement, read by
jeti_ocr.py (data/jeti_agreement_terms.csv); the note says so. If the two
disagree, the report (filed later, by the company) wins and the note gives both.

Privacy: the reports also name company contacts and signers. R56 reads only the
numeric fields listed above and stores no names, emails or phone numbers.

Usage: python commitments_tx_jeti.py
"""
from __future__ import annotations

import json
import re
import subprocess
from io import StringIO

import pandas as pd

from common import ROOT, WORK, fetch

PAGE = "https://comptroller.texas.gov/economy/development/prop-tax/jeti/current-agreements.php"
API = "https://api.comptroller.texas.gov/open-data/v1/tables/jeti?limit=1000"
ASSETS = "https://assets.comptroller.texas.gov/"
LEDGER = ROOT / "commitments" / "commitments.csv"
# The open table lists Southwest ISD (Bexar County) with TEA id 1; its TEA id is 015912.
DISTRICT_FIX = {"J0032": 15912}


def money(text: str) -> float:
    """'$1.7 billion' -> 1.7e9; '$825 Million' -> 8.25e8; '$ 200,000,000' -> 2e8."""
    t = text.lower().replace(",", "").replace("$", "").strip()
    m = re.search(r"([\d.]+)\s*(billion|million)?", t)
    if not m:
        return float("nan")
    scale = {"billion": 1e9, "million": 1e6}.get(m.group(2), 1)
    return float(m.group(1)) * scale


# TEA numbers counties alphabetically 1-254, so FIPS = 2n - 1, except that TEA sorts
# McCulloch, McLennan and McMullen after Maverick while FIPS sorts them before Madison.
TEA_MC = {154: 313, 155: 315, 156: 317, 157: 319, 158: 321, 159: 323, 160: 307, 161: 309, 162: 311}


def county_fips(tea_id: int) -> str:
    n = int(str(int(tea_id)).zfill(6)[:3])
    return f"48{TEA_MC.get(n, 2 * n - 1):03d}"


def report_fields(pdf) -> dict:
    """Numeric fields from a JETI biennial report. Values sit on the line after their label."""
    lines = [l.strip() for l in subprocess.run(["pdftotext", "-layout", str(pdf), "-"],
                                               capture_output=True, text=True, check=True).stdout.splitlines()]
    lines = [l for l in lines if l]

    def after(label: str, col: int = 0) -> str | None:
        for i, l in enumerate(lines):
            if l.startswith(label) and i + 1 < len(lines):
                parts = re.split(r"\s{3,}", lines[i + 1])
                return parts[col] if col < len(parts) else None
        return None

    def num(s):
        if s is None:
            return float("nan")
        s = s.replace("$", "").replace(",", "").strip()
        return float(s) if re.fullmatch(r"\d+(\.\d+)?", s) else float("nan")

    return {
        "executed": after("Date of agreement executed"),
        "first_incentive_year": num(after("First Year of Incentive Period")),
        "jobs_required": num(after("Number of required jobs committed")),
        "jobs_actual": num(after("Number of required jobs actually created")),
        "inv_required": num(after("Total amount of required investment")),
        "inv_actual": num(after("Total amount of actual investment made")),
    }


def status(promised, delivered, due_year, report_year: int) -> str:
    if pd.isna(due_year) or due_year > report_year or pd.isna(delivered):
        return "open"
    if delivered >= promised:
        return "kept"
    return "partial" if delivered >= 0.8 * promised else "missed"


def main() -> None:
    page = fetch(PAGE, WORK / "tx" / "jeti-current-agreements.html", source_id="tx-jeti-current-agreements")
    table = pd.read_html(StringIO(page.read_text()), match="Current JETI Agreements")[0]
    table.columns = ["id", "applicant", "district", "project_type", "proposed", "limitation", "jobs"]
    table = table[table.id.astype(str).str.match(r"J\d{4}$")]

    apps = {a["id"]: a for a in json.loads(
        fetch(API, WORK / "tx" / "jeti.json", source_id="tx-jeti-open-data").read_text())["data"]}

    terms_path = ROOT / "data" / "jeti_agreement_terms.csv"  # written by jeti_ocr.py
    terms = pd.read_csv(terms_path, dtype=str).set_index("id") if terms_path.exists() else pd.DataFrame()
    cols = list(pd.read_csv(LEDGER, nrows=0).columns)
    old = pd.read_csv(LEDGER, dtype=str)
    old = old[old.kind != "jeti_agreement"]

    rows = []
    for _, t in table.iterrows():
        a = apps[t.id]
        files = a["files"][0] if a["files"] else {}
        fips = county_fips(DISTRICT_FIX.get(t.id, a["school_district_id"]))
        agmt = next((f for f in files.get("Agreement Phase", []) if f["name"] == "Agreement"), None)
        reports = [f for f in files.get("Reporting Phase", []) if f.get("path", "").endswith(".pdf")]
        rep, rep_url, rep_year = {}, None, None
        if reports:
            r = sorted(reports, key=lambda f: f["posted_date"][-4:])[-1]
            rep_url = ASSETS + r["path"]
            rep = report_fields(fetch(rep_url, WORK / "tx" / "jeti" / r["file_name"], source_id="tx-jeti-biennial"))
            rep_year = int(r["posted_date"][-4:]) - 1  # a 2026 report covers tax years through 2025
        executed = rep.get("executed") or (agmt["posted_date"] if agmt else None)
        promised_on = pd.to_datetime(executed, format="%m/%d/%Y").date().isoformat() if executed else ""
        fy = rep.get("first_incentive_year", float("nan"))
        ocr = terms.loc[t.id] if t.id in terms.index and pd.notna(terms.loc[t.id, "incentive_begins"]) else None
        ocr_year = int(ocr.incentive_begins[:4]) if ocr is not None else None
        due_note = ""
        if pd.isna(fy) and ocr_year:
            fy = ocr_year
            due_note = f"; due date read by OCR from Exhibit A of the {ocr.file.lower()}, page {int(float(ocr.page))}"
        elif ocr_year and int(fy) != ocr_year:
            due_note = f"; the report gives first incentive year {int(fy)}, the {ocr.file.lower()} {ocr_year}; R56 uses the report"
        due = f"{int(fy)}-12-31" if not pd.isna(fy) else ""
        agmt_url = ASSETS + "open-data/jeti/" + agmt["file_nm"] if agmt else PAGE
        base_note = str(t.project_type) + due_note + ("" if due else "; due date is set by the first incentive "
                                                      "year in the agreement, which could not be read")

        promises = []
        jobs = pd.to_numeric(str(t.jobs).strip(), errors="coerce")
        if not pd.isna(jobs):
            promises.append(("required jobs (Gov't Code 403.604)", "jobs", jobs, rep.get("jobs_actual"), agmt_url))
        if not pd.isna(rep.get("inv_required", float("nan"))):
            promises.append(("required investment (Gov't Code 403.604)", "USD", rep["inv_required"],
                             rep.get("inv_actual"), rep_url))
        promises.append(("investment proposed in the application", "USD", money(str(t.proposed)),
                         rep.get("inv_actual"), PAGE))
        for metric, unit, promised, delivered, src in promises:
            delivered = float("nan") if delivered is None else delivered
            rows.append({
                "county_fips": fips, "vendor": t.applicant, "vendor_id": f"tx-jeti-{t.id}",
                "sector": "large_project", "kind": "jeti_agreement", "metric": metric, "unit": unit,
                "promised_value": promised, "promised_on": promised_on, "due_on": due,
                "source_url": src, "source_tier": "reported",
                "delivered_value": delivered if rep else float("nan"),
                "checked_on": f"{rep_year}-12-31" if rep else "",
                "check_source_url": rep_url or "",
                "status": status(promised, delivered, fy, rep_year or 0),
                "note": base_note,
            })
    new = pd.DataFrame(rows)
    new["commitment_id"] = ("c-" + new.county_fips + "-" + new.promised_on.str.replace("-", "") + "-j"
                            + new.groupby(["county_fips", "promised_on"]).cumcount().add(1).astype(str))
    out = pd.concat([old, new.astype(str).replace("nan", "")], ignore_index=True)[cols]
    out.to_csv(LEDGER, index=False)
    print(len(table), "agreements;", sum(1 for _ in new.vendor_id.unique()), "in ledger;",
          new.check_source_url.astype(bool).sum(), "rows with a report;", len(new), "rows written")
    print(new.groupby(["unit", "status"]).size().to_string())


if __name__ == "__main__":
    main()
