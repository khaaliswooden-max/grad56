#!/usr/bin/env python3
"""Write sitemap.xml from the canonical link of every indexable page. Run after adding or removing a page.

    python3 tools/sitemap.py
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
urls = set()
for f in ROOT.rglob("*.html"):
    if f.relative_to(ROOT).parts[0] in ("emails", "supabase", "assets", "node_modules"):
        continue
    s = f.read_text()
    m = re.search(r'<link rel="canonical" href="([^"]+)"', s)
    if m and "noindex" not in s and not m.group(1).endswith("/sign-in"):
        urls.add(m.group(1))
body = "".join(f"  <url><loc>{u}</loc></url>\n" for u in sorted(urls))
(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + body + "</urlset>\n")
print(len(urls), "pages")
