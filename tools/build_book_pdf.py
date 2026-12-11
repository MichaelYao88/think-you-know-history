#!/usr/bin/env python3
"""Build a print-ready PDF of the curated final book.

Typography:
  - fact numbers: Abril Fatface, muted red
  - headers: Fraunces SemiBold
  - body: Source Serif 4, 11pt
  - dividers: thin rule with a fleuron
"""
from __future__ import annotations

import html
import json
import re
import shutil
import subprocess
import tempfile
import threading
import time
import urllib.request
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import markdown
import yaml

ROOT = Path(__file__).resolve().parent.parent
FACTS = ROOT / "facts"
FONTS = ROOT / "assets" / "fonts"
OUT_DIR = ROOT / "books"
OUT_PDF = OUT_DIR / "think-you-know-history.pdf"

FONT_CSS_URL = (
    "https://fonts.googleapis.com/css2?"
    "family=Abril+Fatface&"
    "family=Fraunces:opsz,wght@9..144,600&"
    "family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400&"
    "display=swap"
)

CHROME_PATHS = [
    Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
    Path(r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"),
    Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"),
    Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
]


def book_order() -> list[str]:
    s = (ROOT / "tools" / "build_site.py").read_text(encoding="utf-8")
    m = re.search(r"BOOK_ORDER = \[(.*?)\n\]", s, re.S)
    return re.findall(r'"(F\d+)"', m.group(1))


def read_facts() -> dict[str, dict]:
    out = {}
    for path in sorted(FACTS.glob("F*.md")):
        text = path.read_text(encoding="utf-8")
        if not text.startswith("---"):
            continue
        _, front, body = text.split("---", 2)
        meta = yaml.safe_load(front)
        code = str(meta.get("code", "")).strip()
        if not code:
            continue
        out[code] = {"meta": meta, "body": body.strip()}
    return out


def ensure_fonts() -> str:
    """Download the Latin font subsets once and return local @font-face CSS."""
    FONTS.mkdir(parents=True, exist_ok=True)
    css_path = FONTS / "fonts.css"
    if css_path.exists():
        return css_path.read_text(encoding="utf-8")

    req = urllib.request.Request(
        FONT_CSS_URL,
        headers={
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/120.0.0.0 Safari/537.36"
            )
        },
    )
    css = urllib.request.urlopen(req, timeout=60).read().decode("utf-8")

    blocks = re.findall(
        r"/\*\s*(latin(?:-ext)?)\s*\*/\s*@font-face\s*\{(.*?)\}", css, re.S
    )
    faces = []
    for subset, block in blocks:
        family = re.search(r"font-family:\s*'([^']+)'", block).group(1)
        style = re.search(r"font-style:\s*([^;]+);", block).group(1).strip()
        weight = re.search(r"font-weight:\s*([^;]+);", block).group(1).strip()
        url = re.search(r"url\((https://[^)]+\.woff2)\)", block).group(1)
        urange = re.search(r"unicode-range:\s*([^;]+);", block).group(1).strip()
        slug = re.sub(r"[^a-z0-9]+", "-", f"{family}-{style}-{weight}-{subset}".lower()).strip("-")
        fname = slug + ".woff2"
        data = urllib.request.urlopen(url, timeout=60).read()
        (FONTS / fname).write_bytes(data)
        faces.append(
            "@font-face {\n"
            f"  font-family: '{family}';\n"
            f"  font-style: {style};\n"
            f"  font-weight: {weight};\n"
            "  font-display: block;\n"
            f"  src: url('../assets/fonts/{fname}') format('woff2');\n"
            f"  unicode-range: {urange};\n"
            "}"
        )

    text = "\n".join(faces) + "\n"
    css_path.write_text(text, encoding="utf-8")
    return text


def fact_html(code: str, fact: dict, number: int, total: int, long_fact: bool = False) -> str:
    meta = fact["meta"]
    title = html.escape(str(meta.get("title", code)))
    body_md = fact["body"]
    body_html = markdown.markdown(
        body_md, extensions=["extra", "tables", "sane_lists"]
    )
    display_code = code[1:] if code.startswith("F") else code
    cls = "fact long" if long_fact else "fact"
    lead_html = ""
    rest_html = body_html
    m = re.match(r"\s*(<p>.*?</p>)(.*)$", body_html, re.S)
    if m:
        lead_html, rest_html = m.group(1), m.group(2)
    else:
        lead_html, rest_html = body_html, ""
    lead = (
        f'<div class="fact-lead"><h1 class="fact-title">{title}</h1>{lead_html}</div>'
    )
    rest = f'<div class="fact-body">{rest_html}</div>' if rest_html else ""
    return f"""
<section class="{cls}" id="{code}">
  {lead}
  {rest}
</section>
"""


def build_html(
    order: list[str],
    facts: dict[str, dict],
    font_css: str,
    long_facts: set[str] | None = None,
) -> str:
    long_facts = long_facts or set()
    toc = []
    sections = []
    for i, code in enumerate(order, 1):
        fact = facts[code]
        title = html.escape(str(fact["meta"].get("title", code)))
        display_code = code[1:] if code.startswith("F") else code
        toc.append(
            f'<li><a href="#{code}">{title}</a></li>'
        )
        sections.append(
            fact_html(code, fact, i, len(order), long_fact=code in long_facts)
        )
        if i != len(order):
            sections.append('<div class="divider"><span>❧</span></div>')

    toc_html = "\n".join(toc)
    body = "\n".join(sections)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Think You Know History?</title>
<meta name="author" content="Michael Yao">
<meta name="description" content="A sourced factbook in {len(order)} entries.">
<style>
{font_css}
:root {{
  --ink: #1d1d1d;
  --muted: #666;
  --line: #d8d0c2;
  --paper: #ffffff;
  --red: #9d3f42;
}}
@page {{
  size: 6in 9in;
  margin: 0.7in;
}}
* {{ box-sizing: border-box; }}
html, body {{
  margin: 0;
  padding: 0;
  background: var(--paper);
  color: var(--ink);
  -webkit-print-color-adjust: exact;
  print-color-adjust: exact;
}}
body {{
  font-family: 'Source Serif 4', Georgia, serif;
  font-size: 10.5pt;
  line-height: 1.35;
}}
a {{ color: inherit; text-decoration: none; }}
.cover {{
  min-height: 180mm;
  display: flex;
  flex-direction: column;
  justify-content: center;
  break-after: page;
  padding: 0 5mm;
}}
.cover-kicker {{
  font-family: 'Source Serif 4', Georgia, serif;
  font-size: 9pt;
  letter-spacing: 0.18em;
  text-transform: uppercase;
  color: var(--muted);
  margin-bottom: 10mm;
}}
.cover h1 {{
  font-family: 'Fraunces', Georgia, serif;
  font-weight: 600;
  font-size: 31pt;
  line-height: 1.02;
  margin: 0 0 7mm;
  max-width: 105mm;
}}
.cover-sub {{
  font-family: 'Fraunces', Georgia, serif;
  font-weight: 600;
  font-size: 13pt;
  color: var(--red);
  margin: 0 0 10mm;
}}
.cover-rule {{
  display: flex;
  align-items: center;
  gap: 8pt;
  max-width: 75mm;
  color: var(--red);
  font-size: 11pt;
}}
.cover-rule::before, .cover-rule::after {{
  content: "";
  flex: 1;
  border-top: 0.5pt solid var(--line);
}}
.cover-note {{
  margin-top: 12mm;
  font-size: 9.5pt;
  color: var(--muted);
  max-width: 105mm;
}}
.toc {{
  break-after: page;
}}
.toc h1 {{
  font-family: 'Fraunces', Georgia, serif;
  font-weight: 600;
  font-size: 22pt;
  margin: 0 0 10pt;
  color: var(--ink);
}}
.toc-list {{
  column-count: 2;
  column-gap: 14mm;
  margin: 0;
  padding: 0;
  list-style: none;
  font-size: 8.8pt;
  line-height: 1.38;
}}
.toc-list li {{
  break-inside: avoid;
  margin: 0 0 4.2pt;
}}
.toc-code {{
  font-family: 'Abril Fatface', Georgia, serif;
  font-size: 8.2pt;
  color: var(--red);
  margin-right: 3pt;
}}
.fact {{
  margin: 0;
  break-inside: auto;
}}
.fact.long {{
  break-inside: auto;
}}
.fact-number {{
  font-family: 'Abril Fatface', Georgia, serif;
  font-weight: 400;
  font-size: 30pt;
  line-height: 0.95;
  color: var(--red);
  margin: 0 0 3pt;
  break-after: avoid;
}}
.fact-title {{
  font-family: 'Abril Fatface', Georgia, serif;
  font-weight: 400;
  font-size: 18pt;
  line-height: 1.1;
  margin: 0 0 8pt;
  color: var(--red);
  break-after: avoid;
}}
.fact-lead {{
  break-inside: avoid;
}}
.fact-body {{
  font-family: 'Source Serif 4', Georgia, serif;
  font-size: 10.5pt;
  line-height: 1.35;
  break-before: auto;
}}
.fact-body p {{
  margin: 0 0 5pt;
  orphans: 3;
  widows: 3;
}}
.fact-body p:first-child {{
  break-before: avoid;
}}
.fact-body em {{ font-style: italic; }}
.fact-body strong {{ font-weight: 600; }}
.fact-body img {{
  display: block;
  width: 100%;
  height: auto;
  margin: 9pt 0 4pt;
  break-inside: avoid;
  break-after: avoid;
}}
.fact-body img[src*="assets/charts/"] {{
  width: 82%;
  margin-left: auto;
  margin-right: auto;
}}
.fact-body img[src*="assets/images/"] {{
  width: auto;
  max-width: 100%;
  max-height: 1.7in;
  margin-left: auto;
  margin-right: auto;
}}
.fact-body table {{
  width: 100%;
  border-collapse: collapse;
  margin: 8pt 0 10pt;
  font-size: 8pt;
  line-height: 1.25;
  break-before: avoid;
  break-inside: avoid;
}}
.fact-body th, .fact-body td {{
  border-bottom: 0.5pt solid var(--line);
  padding: 2.5pt 4pt;
  text-align: left;
  vertical-align: top;
}}
.fact-body tr {{
  break-inside: avoid;
}}
.fact-body th {{
  font-weight: 600;
  background: #f2eee5;
}}
.fact-body blockquote {{
  margin: 8pt 0 10pt 10pt;
  padding-left: 10pt;
  border-left: 1.2pt solid var(--line);
  color: #444;
  break-inside: avoid;
}}
.fact-body ul, .fact-body ol {{
  margin: 0 0 8pt 16pt;
  padding: 0;
}}
.fact-body li {{ margin: 0 0 3pt; }}
.receipt {{
  font-size: 8.4pt;
  line-height: 1.35;
  color: var(--muted);
  border-top: 0.5pt solid var(--line);
  margin-top: 10pt;
  padding-top: 5pt;
  break-inside: avoid;
}}
.receipt strong {{
  display: block;
  font-family: 'Source Serif 4', Georgia, serif;
  font-weight: 600;
  font-size: 7.2pt;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--red);
  margin-bottom: 2pt;
}}
.divider {{
  display: flex;
  align-items: center;
  gap: 8pt;
  margin: 11pt 0 13pt;
  color: var(--red);
  font-size: 10pt;
  break-inside: avoid;
  break-after: avoid;
}}
.divider::before, .divider::after {{
  content: "";
  flex: 1;
  border-top: 0.5pt solid var(--line);
}}
.colophon {{
  break-before: page;
  display: flex;
  flex-direction: column;
  justify-content: center;
  min-height: 180mm;
  text-align: center;
  color: var(--muted);
  font-size: 9.5pt;
  line-height: 1.5;
}}
.colophon .fleuron {{
  font-size: 20pt;
  color: var(--red);
  margin-bottom: 10mm;
}}
.colophon p {{ margin: 0 0 6pt; }}
</style>
</head>
<body>
<section class="cover">
  <div class="cover-kicker">A sourced factbook</div>
  <h1>Think You Know History?</h1>
  <p class="cover-sub">{len(order)} facts, in reading order</p>
  <div class="cover-rule"><span>❧</span></div>
  <p class="cover-note">Short, sourced entries on history, words, money, war, belief and the things that turn out to be wrong.</p>
</section>

<section class="toc">
  <h1>Contents</h1>
  <ol class="toc-list">
{toc_html}
  </ol>
</section>

{body}

<section class="colophon">
  <div class="fleuron">❧</div>
  <p>Set in Abril Fatface, Fraunces and Source Serif 4.</p>
  <p>Built from the Think You Know History repository. Sources are listed with each fact.</p>
</section>
</body>
</html>
"""


MEASURE_SCRIPT = """
<script>
(async function () {
  try {
    if (document.fonts && document.fonts.ready) {
      await document.fonts.ready;
    }
    await Promise.all(Array.from(document.images).map(function (img) {
      return img.complete ? Promise.resolve() : new Promise(function (resolve) {
        img.onload = resolve;
        img.onerror = resolve;
      });
    }));
    var facts = Array.from(document.querySelectorAll('.fact')).map(function (f) {
      return { id: f.id, h: f.getBoundingClientRect().height };
    });
    var d = document.querySelector('.divider');
    var cs = getComputedStyle(d);
    var divider = d.getBoundingClientRect().height
      + parseFloat(cs.marginTop)
      + parseFloat(cs.marginBottom);
    document.body.setAttribute('data-measure', JSON.stringify({
      facts: facts,
      divider: divider,
      width: innerWidth
    }));
  } catch (err) {
    document.body.setAttribute('data-measure-error', String(err));
  }
})();
</script>
"""

PAGE_CONTENT_HEIGHT = 720.0  # 6x9 with 0.7in margins: ~730px; small safety margin.


def measure_layout(print_html: Path, url: str, profile: Path) -> tuple[dict[str, float], float]:
    """Measure each fact at the exact print content width."""
    measure_html = print_html.with_name("book-measure.html")
    source = print_html.read_text(encoding="utf-8")
    measure_css = (
        "<style>html,body{width:442px!important;margin:0!important;}"
        ".fact,.divider{width:442px!important;}</style>"
    )
    source = source.replace("</head>", measure_css + "</head>")
    measure_html.write_text(
        source.replace("</body>", MEASURE_SCRIPT + "</body>"), encoding="utf-8"
    )
    measure_url = url.replace(print_html.name, measure_html.name)
    cmd = [
        str(chrome_path()),
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--hide-scrollbars",
        "--window-size=460,1200",
        "--force-device-scale-factor=1",
        "--virtual-time-budget=20000",
        f"--user-data-dir={profile}",
        "--dump-dom",
        measure_url,
    ]
    try:
        proc = subprocess.run(
            cmd, check=True, capture_output=True, text=True, encoding="utf-8", timeout=120
        )
    finally:
        measure_html.unlink(missing_ok=True)

    m = re.search(r'data-measure="([^"]*)"', proc.stdout)
    if not m:
        err = re.search(r'data-measure-error="([^"]*)"', proc.stdout)
        raise SystemExit(f"Could not measure layout. {html.unescape(err.group(1)) if err else proc.stderr[-1000:]}")
    data = json.loads(html.unescape(m.group(1)))
    heights = {row["id"]: float(row["h"]) for row in data["facts"]}
    print(
        f"measured {len(heights)} facts at {data['width']}px; "
        f"divider {data['divider']:.1f}px"
    )
    return heights, float(data["divider"])


def paginate(
    order: list[str],
    heights: dict[str, float],
    divider_h: float,
    page_h: float = PAGE_CONTENT_HEIGHT,
) -> set[str]:
    """Keep packing until roughly 80% of the page is used.

    A new page starts only when less than 20% of the page would remain.
    Facts that do not fit are allowed to begin on the current page and
    continue onto the next, which cuts trailing whitespace.
    """
    breaks: set[str] = set()
    used = 0.0
    for i, code in enumerate(order):
        h = heights[code]
        if i > 0:
            remaining = page_h - used
            must_break = remaining < page_h * 0.2
            # If the fact cannot finish on this page, move it rather than
            # leaving a nearly empty continuation page behind.
            if used > 0 and h + divider_h > remaining and h <= page_h:
                must_break = True
            if must_break:
                breaks.add(code)
                used = 0.0
            elif used > 0:
                used += divider_h

        # Account for the page position where this fact actually starts.
        # The old code used h % page_h for long facts, which discarded the
        # fact's starting offset and produced nearly empty continuation pages.
        used = (used + h) % page_h
        if used == 0:
            used = page_h

    return breaks


def chrome_path() -> Path:
    for p in CHROME_PATHS:
        if p.exists():
            return p
    raise SystemExit("Chrome or Edge was not found.")


def build_pdf(out_pdf: Path = OUT_PDF) -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    out_pdf = out_pdf.resolve()
    out_pdf.parent.mkdir(parents=True, exist_ok=True)
    font_css = ensure_fonts()
    order = book_order()
    facts = read_facts()
    missing = [c for c in order if c not in facts]
    if missing:
        raise SystemExit(f"Missing fact files: {missing}")

    print_html = OUT_DIR / "book-print.html"
    print_html.write_text(build_html(order, facts, font_css), encoding="utf-8")

    handler = partial(SimpleHTTPRequestHandler, directory=str(ROOT))
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    port = server.server_address[1]
    url = f"http://127.0.0.1:{port}/books/{print_html.name}"

    profile = Path(tempfile.mkdtemp(prefix="book-pdf-"))
    try:
        heights, divider_h = measure_layout(print_html, url, profile)
        long_facts = {
            c for c in order
            if heights[c] > PAGE_CONTENT_HEIGHT or "assets/images/" in facts[c]["body"]
        }
        print(f"long facts allowed to split: {len(long_facts)}")
        print_html.write_text(
            build_html(order, facts, font_css, long_facts=long_facts),
            encoding="utf-8",
        )

        cmd = [
            str(chrome_path()),
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            "--no-pdf-header-footer",
            "--run-all-compositor-stages-before-draw",
            "--virtual-time-budget=20000",
            f"--user-data-dir={profile}",
            f"--print-to-pdf={out_pdf}",
            url,
        ]
        print("printing", url)
        subprocess.run(cmd, check=True, timeout=240)
    finally:
        server.shutdown()
        server.server_close()
        shutil.rmtree(profile, ignore_errors=True)
        print_html.unlink(missing_ok=True)

    print("wrote", out_pdf, out_pdf.stat().st_size, "bytes")


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Build the final-book PDF.")
    parser.add_argument("--out", type=Path, default=OUT_PDF, help="output PDF path")
    args = parser.parse_args()
    build_pdf(args.out)
