"""Shared helpers for the R56 pipeline: paths, provenance, source archive."""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import os
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]          # r56/
DATA = ROOT / "data"                                 # committed outputs (small CSV/JSON)
WORK = Path(os.environ.get("R56_WORK", Path.home() / "r56data"))  # raw downloads, not committed
ARCHIVE_LOG = ROOT / "data" / "source-archive.jsonl"


def today() -> str:
    return dt.date.today().isoformat()


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def fetch(url: str, dest: Path, *, source_id: str, headers: dict | None = None) -> Path:
    """Download url to dest once, then log url, retrieval date, size and sha256.

    The log is the benchmark's archive record: every file a score was computed
    from can be identified later, even if the publisher removes it.
    """
    dest.parent.mkdir(parents=True, exist_ok=True)
    if not dest.exists():
        tmp = dest.with_suffix(dest.suffix + ".part")
        req = urllib.request.Request(url, headers=headers or {})  # default urllib agent: CMS refuses some custom agents
        with urllib.request.urlopen(req, timeout=600) as r, open(tmp, "wb") as f:
            while chunk := r.read(1 << 20):
                f.write(chunk)
        tmp.rename(dest)
    record = {
        "source_id": source_id,
        "url": url,
        "file": dest.name,
        "retrieved_at": today(),
        "bytes": dest.stat().st_size,
        "sha256": sha256(dest),
    }
    log_archive(record)
    return dest


def log_archive(record: dict) -> None:
    ARCHIVE_LOG.parent.mkdir(parents=True, exist_ok=True)
    seen = set()
    if ARCHIVE_LOG.exists():
        for line in ARCHIVE_LOG.read_text().splitlines():
            r = json.loads(line)
            seen.add((r["url"], r["sha256"]))
    if (record["url"], record["sha256"]) not in seen:
        with open(ARCHIVE_LOG, "a") as f:
            f.write(json.dumps(record, sort_keys=True) + "\n")
