#!/usr/bin/env python3
"""One navigation for every page.

The site has no build step, so each page carries its own copy of the top nav.
This script is the single source for that copy: edit GROUPS below, then run

    python3 tools/nav.py          # rewrite the <header class="nav"> block in every page
    python3 tools/nav.py --check  # exit 1 if any page is out of date (for review)

Five tabs: four drop-down groups and About. Every page belongs to exactly one tab
(see owner()), which is marked aria-current="page" so the reader always knows where they are.
Rule (Dec 2026): every tool is one click from anywhere, so Tools is the first tab
and R56 is its first entry.
"""
import pathlib, re, sys
from html import escape

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKIP = ("emails/", "supabase/", "field-guide/02-who-pays-for-the-substation/kit.html")  # redirect stub, no nav

FG = [  # Field Guide modules, in order
    ("01-wire-to-your-porch", "The Wire to Your Porch"),
    ("02-who-pays-for-the-substation", "Who Pays for the Substation?"),
    ("03-why-ai-eats-power", "Why AI Eats Power"),
    ("04-the-water-question", "The Water Question"),
    ("05-noise-light-and-land", "Noise, Light, and Land"),
    ("06-the-rural-hospital-runs-on-compute", "The Rural Hospital Runs on Compute"),
    ("07-sun-storage-and-flexible-load", "Sun, Storage, and Flexible Load"),
    ("08-the-jobs-question", "The Jobs Question"),
    ("09-ai-on-the-farm", "AI on the Farm"),
    ("10-making-the-deal", "Making the Deal"),
    ("11-small-is-possible", "Small Is Possible"),
    ("12-the-three-clocks", "The Three Clocks"),
]
ST = [  # Straight Talk entries, by number
    ("power-bills", "Data centers are why my power bill went up"),
    ("water", "A data center will drain our water"),
    ("jobs", "It'll bring hundreds of jobs"),
    ("schools-and-taxes", "It will pay for our schools"),
    ("noise", "They're 96 decibels, 24 hours a day"),
    ("share-of-electricity", "AI already uses most of America's electricity"),
    ("nothing-we-can-do", "There's nothing we can do; they'll build anyway"),
    ("rural-benefits", "AI does nothing for rural people"),
    ("power-use-forecasts", "Data center power use will double forever"),
    ("secret-deals", "These deals are done in secret"),
    ("cutting-back", "Data centers can never cut back"),
    ("farm-data", "My farm data is mine automatically"),
]

# (key, tab label, [ (heading or None, [ (href, label, note or None, external) ]) ])
GROUPS = [
    ("tools", "Tools", [
        (None, [
            ("/r56", "R56 Benchmark", "Paused: no new scores. County scorecards for every rural U.S. county: broadband, electric, hospitals, promises.", False),
            ("/kits", "County Kits", "One-page checklists to hold a draft ordinance, tariff, or agreement against.", False),
            ("/earl", "Ask Earl", "Plain questions on power, chips, and data centers, answered from the graded library.", False),
        ]),
    ]),
    ("field-guide", "Field Guide", [
        (None, [("/field-guide", "All twelve modules", "One decision a month, each with a five-question self-check.", False)]),
        ("Modules", [(f"/field-guide/{s}", f"{i:02d} {t}", None, False) for i, (s, t) in enumerate(FG, 1)]),
        (None, [("/account", "Scores and certificate", "Your saved self-checks and the Field Certificate.", False)]),
    ]),
    ("straight-talk", "Straight Talk", [
        (None, [("/straight-talk", "All twelve claims, graded", "What people say about data centers, checked against the evidence.", False)]),
        ("Claims", [(f"/straight-talk/{s}", f"{i:02d} {t}", None, False) for i, (s, t) in enumerate(ST, 1)]),
    ]),
    ("family", "Family", [
        (None, [
            ("/grid-and-grain", "Grid & Grain", "Our education program: start where you sit, official, co-op, or resident.", False),
            ("/grid-and-grain#subscribe", "The monthly note", "One note a month. No spin.", False),
            ("https://ruralsim.io", "RuralSim", "Simulate a county choice before living with it.", True),
            ("https://truecounty.org", "TrueCounty", "A RuralSim product. Record what was decided and check whether it held.", True),
        ]),
    ]),
]
ABOUT = ("/about", "About")


def owner(rel: str) -> str:
    """Which tab a page lives under."""
    p = "/" + rel.removesuffix(".html").removesuffix("index").rstrip("/")
    if p.startswith(("/r56", "/kits", "/earl")) or p.endswith("/kit"):
        return "tools"
    if p.startswith(("/field-guide", "/sign-in", "/account", "/certificate")):
        return "field-guide"
    if p.startswith("/straight-talk"):
        return "straight-talk"
    if p.startswith("/grid-and-grain"):
        return "family"
    if p.startswith(("/about", "/aldrich-khaalis-wooden", "/conflicts", "/corrections", "/privacy", "/brand")):
        return "about"
    return ""  # home


def item(href, label, note, ext, here):
    cur = ' aria-current="page"' if href == here else ""
    tgt = ' target="_blank" rel="noopener"' if ext else ""
    arrow = '&nbsp;<span aria-hidden="true">&nearr;</span>' if ext else ""
    n = f'<span class="nav__note">{escape(note)}</span>' if note else ""
    return f'<li><a href="{href}"{tgt}{cur}><span class="nav__item">{escape(label)}{arrow}</span>{n}</a></li>'


def header(rel: str, extra_class: str) -> str:
    here = "/" + rel.removesuffix(".html").removesuffix("/index")
    if here == "/index":
        here = "/"
    tab = owner(rel)
    out = [f'<header class="nav{extra_class}" id="top">',
           '  <div class="wrap nav__inner">',
           '    <a class="nav__logo" href="/" aria-label="Get Rural America Done, home">',
           '      <img src="/assets/brand/wordmark-horizontal-light.svg" alt="Get Rural America Done" width="300" height="26">',
           '    </a>',
           '    <nav aria-label="Main">',
           '    <ul class="nav__links" id="nav-links">']
    for key, label, cols in GROUPS:
        cur = ' data-current' if key == tab else ""
        out.append(f'      <li class="nav__group"{cur}>')
        out.append(f'        <button class="nav__tab" type="button" aria-expanded="false" aria-controls="nav-{key}">{escape(label)}</button>')
        wide = " nav__menu--wide" if any(h for h, _ in cols) else ""
        out.append(f'        <div class="nav__menu{wide}" id="nav-{key}">')
        for heading, items in cols:
            if heading:
                out.append(f'          <p class="nav__h">{escape(heading)}</p>')
            cls = "nav__list nav__list--cols" if heading else "nav__list"
            out.append(f'          <ul class="{cls}">')
            for it in items:
                out.append("            " + item(*it, here))
            out.append('          </ul>')
        out.append('        </div>')
        out.append('      </li>')
    href, label = ABOUT
    cur = ' aria-current="page"' if here == href else (' data-current' if tab == "about" else "")
    out.append(f'      <li class="nav__group nav__group--link"><a class="nav__tab" href="{href}"{cur}>{label}</a></li>')
    out += ['    </ul>',
            '    </nav>',
            '    <div class="nav__cta">',
            '      <a class="nav__account" href="/sign-in" data-account-link>Sign in</a>',
            '      <button class="nav__toggle" type="button" aria-label="Open menu" aria-controls="nav-links" aria-expanded="false"><span></span></button>',
            '    </div>',
            '  </div>',
            '</header>']
    return "\n".join(out)


HEADER = re.compile(r'<header class="nav([^"]*)"[^>]*>.*?</header>', re.S)


def pages():
    for f in sorted(ROOT.rglob("*.html")):
        rel = f.relative_to(ROOT).as_posix()
        if rel.startswith(("emails/", "supabase/", "node_modules/")) or rel in SKIP:
            continue
        yield f, rel


def main(check=False):
    stale = []
    for f, rel in pages():
        s = f.read_text()
        m = HEADER.search(s)
        if not m:
            print(f"no nav header: {rel}", file=sys.stderr); stale.append(rel); continue
        keep = " ".join(c for c in m.group(1).split() if c not in ("is-scrolled",))
        new = header(rel, (" " + keep) if keep else "")
        if m.group(0) != new:
            stale.append(rel)
            if not check:
                f.write_text(s[:m.start()] + new + s[m.end():])
    if check and stale:
        print("out of date:", *stale, sep="\n  "); sys.exit(1)
    print(f"{'checked' if check else 'wrote'} {len(list(pages()))} pages, {len(stale)} {'stale' if check else 'changed'}")


if __name__ == "__main__":
    main("--check" in sys.argv)
