"""Read the incentive period from scanned JETI agreements (OCR).

The Comptroller posts each JETI agreement as a scanned PDF with no text layer.
Exhibit A of every agreement states the dates in a fixed form:

    n. Incentive Period Beginning Date: January 01, 2028
    o. Incentive Period Ending Date: December 31, 2037

and, below them, the required jobs and investment "by the end of the first tax
year of the Incentive Period". This script renders pages to images (pdftoppm),
runs Tesseract on them, and keeps only those fields. For an agreement that was
amended, the newest posted amendment that restates Exhibit A wins; otherwise the
original agreement.

Output: data/jeti_agreement_terms.csv, one row per agreement, with the file and
page each value was read from, so every value can be checked by eye.

Privacy: agreements carry signatures and contact names. OCR text is cached in
R56_WORK only (never committed) and only the fields above are written out.

Needs: pdftoppm (poppler) and tesseract on PATH.
Usage: python jeti_ocr.py
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pandas as pd

from common import DATA, WORK, fetch

ASSETS = "https://assets.comptroller.texas.gov/open-data/jeti/"
OUT = DATA / "jeti_agreement_terms.csv"
CACHE = WORK / "tx" / "jeti" / "ocr"
BEGIN = re.compile(r"Incentive\s+Period\s+Beginning\s+Date\s*[:;.]?\s*([A-Z][a-z]+\s+[0-9OoIl|]{1,2}\s*,?\s*[0-9OoIl|]{4})", re.I)
END = re.compile(r"Incentive\s+Period\s+Ending\s+Date\s*[:;.]?\s*([A-Z][a-z]+\s+[0-9OoIl|]{1,2}\s*,?\s*[0-9OoIl|]{4})", re.I)
JOBS = re.compile(r"\(1\)\s*([0-9,]+)\s+jobs\s+by\s+the\s+end\s+of\s+the\s+first\s+tax\s+year", re.I)
INV = re.compile(r"\$\s*([0-9.,]+)\s*(million|billion)?\s+by\s+the\s+end\s+of\s+the\s+first\s+tax\s+year", re.I)


def digits(s: str) -> str:
    return s.translate(str.maketrans({"O": "0", "o": "0", "I": "1", "l": "1", "|": "1"}))


def to_date(s: str | None) -> str | None:
    if not s:
        return None
    s = digits(re.sub(r"\s+", " ", s.replace(",", ", "))).replace(" ,", ",")
    try:
        return pd.to_datetime(s, format="mixed").date().isoformat()
    except (ValueError, TypeError):
        return None


def pages(pdf: Path) -> int:
    info = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True).stdout
    return int(re.search(r"Pages:\s+(\d+)", info).group(1))


def ocr_page(pdf: Path, n: int) -> str:
    cache = CACHE / f"{pdf.stem}-p{n:03d}.txt"
    if cache.exists():
        return cache.read_text()
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["pdftoppm", "-r", "200", "-gray", "-f", str(n), "-l", str(n), str(pdf), f"{tmp}/p"], check=True)
        img = next(Path(tmp).glob("p*"))
        try:  # one thread per page; a noisy scan can stall Tesseract, so give up on a page after 90 s
            text = subprocess.run(["tesseract", str(img), "stdout"], capture_output=True, text=True, timeout=90,
                                  env={**os.environ, "OMP_THREAD_LIMIT": "1"}).stdout
        except subprocess.TimeoutExpired:
            text = ""
    cache.parent.mkdir(parents=True, exist_ok=True)
    cache.write_text(text)
    return text


def exhibit_a(pdf: Path) -> dict | None:
    """Scan pages from the back third forward, then the rest, until Exhibit A's dates turn up."""
    total = pages(pdf)
    start = max(1, total * 11 // 20)  # Exhibit A sits after the body, about 55-80% of the way through
    order = list(range(start, total + 1)) + list(range(1, start))
    for n in order:
        text = ocr_page(pdf, n)
        b = BEGIN.search(text)
        if not b:
            continue
        nxt = ocr_page(pdf, n + 1) if n < total else ""
        both = text + "\n" + nxt
        e, j, i = END.search(both), JOBS.search(both), INV.search(both)
        inv = None
        if i:
            inv = float(i.group(1).replace(",", "")) * {"million": 1e6, "billion": 1e9}.get((i.group(2) or "").lower(), 1)
        return {"page": n, "incentive_begins": to_date(b.group(1)), "incentive_ends": to_date(e.group(1)) if e else None,
                "jobs_required": int(j.group(1).replace(",", "")) if j else None, "investment_required": inv}
    return None


def agreement_files(app: dict) -> list[dict]:
    """Agreement and amendments, newest first."""
    files = app["files"][0] if app["files"] else {}
    ag = [f for f in files.get("Agreement Phase", []) if "greement" in f["name"]]
    return sorted(ag, key=lambda f: pd.to_datetime(f["posted_date"]), reverse=True)


def one(app: dict) -> dict | None:
    for f in agreement_files(app):
        url = ASSETS + f["file_nm"]
        pdf = fetch(url, WORK / "tx" / "jeti" / Path(f["file_nm"]).name, source_id="tx-jeti-agreement")
        terms = exhibit_a(pdf)
        if terms and terms["incentive_begins"]:
            return {"id": app["id"], "file": f["name"], "source_url": url, **terms}
    return {"id": app["id"], "file": None, "source_url": None, "page": None, "incentive_begins": None,
            "incentive_ends": None, "jobs_required": None, "investment_required": None}


def main(ids: list[str] | None = None) -> None:
    apps = json.loads((WORK / "tx" / "jeti.json").read_text())["data"]
    apps = [a for a in apps if agreement_files(a) and (not ids or a["id"] in ids)]
    with ThreadPoolExecutor(max_workers=4) as ex:
        rows = [r for r in ex.map(one, apps) if r]
    out = pd.DataFrame(rows).sort_values("id")
    out.to_csv(OUT, index=False)
    print(len(out), "agreements;", out.incentive_begins.notna().sum(), "with an incentive period read")
    print(out.to_string(index=False))


if __name__ == "__main__":
    import sys
    main(sys.argv[1:] or None)
