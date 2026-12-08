#!/usr/bin/env python3
"""Typeset the book as a 6x9 PDF with WeasyPrint.

Usage:
    /tmp/pdfvenv/bin/python tools/build_pdf.py [--out PATH]

The default output is build/think-you-know-history.pdf.  Content comes from
facts/F*.md, ordered by BOOK_ORDER in tools/build_site.py; the afterword and
sources come from manuscript/04c-afterword.md and manuscript/05-sources.md.
"""
import argparse
import html
import re
import sys
from pathlib import Path

import markdown
import yaml
from weasyprint import HTML

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.build_site import BOOK_ORDER  # noqa: E402

FACTS = ROOT / "facts"
MS = ROOT / "manuscript"
DEFAULT_OUT = ROOT / "build" / "think-you-know-history.pdf"

# Page geometry (all values in inches unless noted otherwise).
PAGE_W = 6.0
PAGE_H = 9.0
INNER = 0.85
OUTER = 0.75
TOP = 0.70
BOTTOM = 0.70
CONTENT_W = PAGE_W - INNER - OUTER          # 4.4in
CONTENT_H = PAGE_H - TOP - BOTTOM           # 7.6in
SPLIT_FRACTION = 0.70

# A divider that lands within this distance of the top or bottom of the page
# content area is considered stranded and gets hidden (see build()).
DIVIDER_EDGE_TOLERANCE = 0.15                # inches
MAX_DIVIDER_ITERATIONS = 8

HTML_EXTENSIONS = ["extra", "sane_lists"]

FLEURON = (
    '<svg class="fleuron" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg" '
    'aria-hidden="true">'
    '<g transform="rotate(-18 12 12)">'
    '<path fill="currentColor" d="M12 20.6C7.2 17 4 14 4 10.4 4 7.8 5.9 5.8 '
    '8.4 5.8c1.5 0 2.9.8 3.6 2 .7-1.2 2.1-2 3.6-2 2.5 0 4.4 2 4.4 4.6 '
    '0 3.6-3.2 6.6-8 10.2z"/>'
    '<path fill="none" stroke="currentColor" stroke-width="1.15" '
    'stroke-linecap="round" d="M12 20.2c.2 1.4 1.2 2.2 2.7 2.4"/>'
    '</g></svg>'
)

CSS = f"""
@font-face {{
  font-family: "Abril Fatface";
  src: url(../assets/fonts/AbrilFatface-Regular.ttf);
  font-weight: 400;
  font-style: normal;
}}
@font-face {{
  font-family: "Fraunces";
  src: url(../assets/fonts/Fraunces-Variable.ttf);
  font-weight: 100 900;
  font-style: normal;
}}
@font-face {{
  font-family: "Source Serif 4";
  src: url(../assets/fonts/SourceSerif4-Variable.ttf);
  font-weight: 200 900;
  font-style: normal;
}}
@font-face {{
  font-family: "Source Serif 4";
  src: url(../assets/fonts/SourceSerif4-Italic-Variable.ttf);
  font-weight: 200 900;
  font-style: italic;
}}

@page {{
  size: {PAGE_W}in {PAGE_H}in;
  margin: {TOP}in {OUTER}in {BOTTOM}in {INNER}in;
  @bottom-center {{
    content: counter(page);
    font-family: "Source Serif 4", serif;
    font-size: 9pt;
    color: #6f6a61;
  }}
}}
@page :right {{
  margin-left: {INNER}in;
  margin-right: {OUTER}in;
}}
@page :left {{
  margin-left: {OUTER}in;
  margin-right: {INNER}in;
}}
@page :first {{
  @bottom-center {{ content: none; }}
}}

html {{
  color: #1c1a17;
  font-family: "Source Serif 4", serif;
  font-size: 11pt;
  line-height: 1.45;
}}
body {{ margin: 0; }}

/* ---------- title page ---------- */
.title-page {{
  break-after: page;
  text-align: center;
  padding-top: 1.75in;
}}
.title-page h1 {{
  font-family: "Abril Fatface", serif;
  font-size: 43pt;
  font-weight: 400;
  line-height: 1.04;
  letter-spacing: -0.01em;
  color: #1c1a17;
  margin: 0 0 0.32in;
}}
.title-page .subtitle {{
  font-family: "Source Serif 4", serif;
  font-style: italic;
  font-size: 14.5pt;
  line-height: 1.4;
  color: #6f6a61;
  max-width: 3.5in;
  margin: 0 auto;
}}
.title-page .title-rule {{
  width: 1.2in;
  border-top: 1px solid #d8d2c4;
  margin: 0.45in auto 0;
}}

/* ---------- fact entries ---------- */
.entry {{
  break-inside: avoid;
  margin: 0;
}}
.entry.allow-split {{ break-inside: auto; }}

.divider {{
  display: flex;
  align-items: center;
  gap: 0.16in;
  margin: 0.40in 0 0.40in;
  break-after: avoid;
}}
.divider .rule {{
  flex: 1 1 auto;
  border-top: 1px solid #d8d2c4;
}}
.divider .fleuron {{
  flex: 0 0 auto;
  width: 0.18in;
  height: 0.18in;
  color: #a23b2a;
}}
.entry.first .divider {{ display: none; }}
.divider.hidden {{ visibility: hidden; }}

.fact-number {{
  font-family: "Abril Fatface", serif;
  font-size: 38pt;
  font-weight: 400;
  line-height: 0.95;
  color: #a23b2a;
  margin: 0 0 0.06in;
  break-after: avoid;
}}
.fact-title {{
  font-family: "Fraunces", serif;
  font-size: 18pt;
  font-weight: 600;
  line-height: 1.18;
  color: #1c1a17;
  margin: 0 0 0.14in;
  break-after: avoid;
}}
.fact-body {{
  orphans: 3;
  widows: 3;
  text-align: justify;
  hyphens: auto;
}}
.fact-body p {{ margin: 0 0 0.10in; }}
.fact-body p:last-child {{ margin-bottom: 0; }}
.fact-body em {{ font-style: italic; }}
.fact-body strong {{ font-weight: 700; }}
.fact-body a {{ color: #a23b2a; text-decoration: none; }}
.fact-body img {{
  display: block;
  max-width: 100% !important;
  height: auto !important;
  margin: 0.18in auto;
  break-inside: avoid;
}}
.fact-body table {{
  width: 100%;
  table-layout: fixed;
  border-collapse: collapse;
  margin: 0.16in 0;
  font-size: 8.5pt;
  line-height: 1.3;
}}
.fact-body th,
.fact-body td {{
  padding: 3.5pt 4.5pt;
  border-bottom: 1px solid #e3ddd0;
  text-align: left;
  vertical-align: top;
  overflow-wrap: break-word;
  word-wrap: break-word;
}}
.fact-body th {{
  font-size: 7.5pt;
  font-weight: 700;
  letter-spacing: 0.04em;
  text-transform: uppercase;
  color: #6f6a61;
  border-bottom: 1px solid #1c1a17;
  hyphens: manual;
}}
.fact-body table.cols4 {{ font-size: 8.2pt; }}
.fact-body table.cols4 th:nth-child(1),
.fact-body table.cols4 td:nth-child(1) {{ width: 18%; }}
.fact-body table.cols4 th:nth-child(2),
.fact-body table.cols4 td:nth-child(2) {{ width: 15%; }}
.fact-body table.cols4 th:nth-child(3),
.fact-body table.cols4 td:nth-child(3) {{ width: 30%; }}
.fact-body table.cols4 th:nth-child(4),
.fact-body table.cols4 td:nth-child(4) {{ width: 37%; }}
.fact-body tbody tr:last-child td {{ border-bottom: none; }}
.fact-body thead {{ display: table-header-group; }}
.fact-body tr {{ break-inside: avoid; }}
.fact-body ul,
.fact-body ol {{ margin: 0.10in 0 0.10in 0.25in; padding: 0; }}
.fact-body li {{ margin: 0 0 0.04in; }}
.fact-source {{
  font-style: italic;
  font-size: 8.5pt;
  line-height: 1.35;
  color: #6f6a61;
  margin: 0.16in 0 0;
  break-before: avoid;
  break-inside: avoid;
}}

/* ---------- back matter ---------- */
.backmatter {{ break-before: page; }}
.backmatter h1 {{
  font-family: "Fraunces", serif;
  font-size: 25pt;
  font-weight: 600;
  line-height: 1.15;
  color: #1c1a17;
  margin: 0 0 0.25in;
  break-after: avoid;
}}
.backmatter h2 {{
  font-family: "Fraunces", serif;
  font-size: 14pt;
  font-weight: 600;
  line-height: 1.25;
  margin: 0.28in 0 0.10in;
  break-after: avoid;
}}
.backmatter p {{
  margin: 0 0 0.11in;
  text-align: justify;
  hyphens: auto;
  orphans: 3;
  widows: 3;
}}
.backmatter em {{ font-style: italic; }}
.backmatter strong {{ font-weight: 700; }}
.backmatter ol,
.backmatter ul {{
  margin: 0.08in 0 0.12in 0.28in;
  padding: 0;
}}
.backmatter li {{
  font-size: 9.8pt;
  line-height: 1.34;
  margin: 0 0 0.045in;
}}
.backmatter hr {{
  border: 0;
  border-top: 1px solid #d8d2c4;
  margin: 0.25in 0;
}}
"""


def parse_fact(path):
    """Parse one facts/F*.md file into a dict, or None if it is not a fact."""
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return None
    parts = text.split("---", 2)
    if len(parts) != 3:
        return None
    _, front, body = parts
    meta = yaml.safe_load(front) or {}
    if not meta.get("code"):
        return None
    body = body.strip()
    # The title lives in the front matter.  Defensively drop a leading heading
    # if one is present so it is never rendered twice.
    body = re.sub(r"^\s*#{1,3}\s+.*\n", "", body, count=1).strip()
    return {
        "code": meta["code"],
        "title": str(meta.get("title", "")).strip(),
        "sources": re.sub(r"\s+", " ", str(meta.get("sources") or "")).strip(),
        "body": body,
    }


def load_facts():
    by_code = {}
    for path in sorted(FACTS.glob("F*.md")):
        fact = parse_fact(path)
        if fact:
            by_code[fact["code"]] = fact
    assert len(BOOK_ORDER) == len(set(BOOK_ORDER)) == 141, "BOOK_ORDER is not 141 unique facts"
    missing = [code for code in BOOK_ORDER if code not in by_code]
    assert not missing, f"facts missing from facts/: {missing}"
    return [by_code[code] for code in BOOK_ORDER]


def _table_class(match):
    table = match.group(0)
    cols = table.count("<th")
    return table.replace("<table>", f'<table class="cols{cols}">', 1)


def md(text):
    rendered = markdown.markdown(text, extensions=HTML_EXTENSIONS)
    return re.sub(r"<table>.*?</table>", _table_class, rendered, flags=re.S)


def divider(code, hidden=False):
    classes = "divider hidden" if hidden else "divider"
    return (
        f'<div class="{classes}" data-code="{code}">'
        f'<span class="rule"></span>{FLEURON}<span class="rule"></span></div>'
    )


def entry_html(number, fact, first=False, allow_split=False, show_divider=True,
               hidden_divider=False):
    classes = "entry first" if first else "entry"
    if allow_split:
        classes += " allow-split"
    source = ""
    if fact["sources"]:
        source = f'<p class="fact-source">Sources: {html.escape(fact["sources"])}</p>'
    rule = "" if first or not show_divider else divider(fact["code"], hidden=hidden_divider)
    return (
        f'<div class="{classes}" data-code="{fact["code"]}">'
        f'{rule}'
        f'<div class="fact">'
        f'<div class="fact-number">{number}</div>'
        f'<h2 class="fact-title">{html.escape(fact["title"])}</h2>'
        f'<div class="fact-body">{md(fact["body"])}</div>'
        f'{source}'
        f'</div></div>'
    )


def measured_height(entry):
    """Lay the entry out on a tall, content-width page and return its CSS-pixel height."""
    measure_css = CSS + f"""
@page {{
  size: {CONTENT_W}in 60in;
  margin: 0;
  @bottom-center {{ content: none; }}
}}
@page :right {{
  size: {CONTENT_W}in 60in;
  margin: 0;
}}
@page :left {{
  size: {CONTENT_W}in 60in;
  margin: 0;
}}
body {{ margin: 0; }}
"""
    doc = HTML(
        string=f"<!doctype html><html lang='en'><head><meta charset='utf-8'>"
        f"<style>{measure_css}</style></head><body>{entry}</body></html>",
        base_url=str(FACTS) + "/",
    ).render()
    page_box = doc.pages[0]._page_box
    for box in page_box.descendants():
        element = getattr(box, "element", None)
        if element is not None and "entry" in (element.get("class") or ""):
            return box.margin_height()
    raise RuntimeError("could not measure entry")


def estimate_height(fact, first=False):
    """Return an estimated entry height in CSS pixels, with a fallback proxy."""
    html_entry = entry_html(1, fact, first=first)
    try:
        return measured_height(html_entry)
    except Exception:
        words = len(re.findall(r"[A-Za-z0-9'’-]+", fact["body"]))
        images = fact["body"].count("![")
        return words * 0.55 + images * 180 + 120


def title_page():
    subtitle = "Fun Facts for Dads, History Buffs, and Anyone Who Suspects the Textbook Was Edited"
    front = MS / "00-front-intro.md"
    if front.exists():
        for line in front.read_text(encoding="utf-8").splitlines():
            if line.startswith("### "):
                subtitle = line[4:].strip()
                break
    return (
        '<section class="title-page">'
        "<h1>Think You Know History?</h1>"
        f'<p class="subtitle">{html.escape(subtitle)}</p>'
        '<div class="title-rule"></div>'
        "</section>"
    )


def backmatter():
    parts = []
    for path in (MS / "04c-afterword.md", MS / "05-sources.md"):
        if path.exists():
            parts.append(f'<section class="backmatter">{md(path.read_text(encoding="utf-8"))}</section>')
    return "".join(parts)


def build_document(facts, split_flags, hidden_dividers):
    entries = []
    for i, (fact, allow_split) in enumerate(zip(facts, split_flags), 1):
        entries.append(entry_html(
            i, fact, first=(i == 1), allow_split=allow_split,
            hidden_divider=fact["code"] in hidden_dividers,
        ))
    return (
        '<!doctype html><html lang="en"><head><meta charset="utf-8">'
        "<title>Think You Know History?</title>"
        f"<style>{CSS}</style></head><body>"
        f"{title_page()}{''.join(entries)}{backmatter()}"
        "</body></html>"
    )


def stranded_dividers(rendered):
    """Return {code: 'top'|'bottom'} for dividers stuck at a page edge.

    WeasyPrint exposes the laid-out box tree.  ``position_y`` is the top of a
    box's margin box; when a divider is the first thing on a page its top
    margin is discarded and ``position_y`` collapses to the page content top.
    The visual rule/fleuron lives in the content box, so the bottom check uses
    the content box's lower edge instead.
    """
    tolerance = DIVIDER_EDGE_TOLERANCE * 96
    stranded = {}
    for page in rendered.pages:
        page_box = page._page_box
        content_top = page_box.content_box_y()
        content_bottom = content_top + page_box.height
        for box in page_box.descendants():
            element = getattr(box, "element", None)
            if element is None:
                continue
            classes = element.get("class") or ""
            if "divider" not in classes or "hidden" in classes:
                continue
            code = element.get("data-code")
            if box.position_y <= content_top + tolerance:
                stranded[code] = "top"
            elif box.content_box_y() + box.height >= content_bottom - tolerance:
                stranded.setdefault(code, "bottom")
    return stranded


def split_violations(rendered, facts, split_flags):
    """Return {code: [pages]} for atomic (<=70%) entries split across pages."""
    atomic = {fact["code"] for fact, allow in zip(facts, split_flags) if not allow}
    pages_by_code = {}
    for number, page in enumerate(rendered.pages, 1):
        seen = set()
        for box in page._page_box.descendants():
            element = getattr(box, "element", None)
            if element is not None and element.get("data-code"):
                seen.add(element.get("data-code"))
        for code in seen:
            pages_by_code.setdefault(code, []).append(number)
    return {code: pages for code, pages in pages_by_code.items()
            if code in atomic and len(pages) > 1}


# Leaf-ish boxes that track visible content.  Container fragments (html, body,
# .entry, .fact, .fact-body) are stretched to fill the page remainder, so
# their height says nothing about where the last ink actually ends.
CONTENT_TAGS = {
    "p", "h1", "h2", "h3", "h4", "h5", "h6", "li", "td", "th", "img", "svg",
    "table", "pre", "blockquote", "figcaption",
}


def sparse_pages(rendered, threshold=SPLIT_FRACTION):
    """Return [(page, used_fraction, last_code)] for pages ending early."""
    rows = []
    for number, page in enumerate(rendered.pages, 1):
        page_box = page._page_box
        top = page_box.content_box_y()
        height = page_box.height
        bottom = top
        last_code = None
        current_code = None
        for box in page_box.descendants():
            element = getattr(box, "element", None)
            if element is None:
                continue
            classes = element.get("class") or ""
            if "entry" in classes and element.get("data-code"):
                current_code = element.get("data-code")
            if element.tag not in CONTENT_TAGS and not (
                element.tag == "div" and ("fact-number" in classes or "divider" in classes)
            ):
                continue
            box_bottom = box.content_box_y() + box.height
            if top <= box_bottom <= top + height + 1 and box_bottom > bottom:
                bottom = box_bottom
                last_code = element.get("data-code") or current_code
        used = (bottom - top) / height
        if used < threshold:
            rows.append((number, used, last_code))
    return rows


def build(out_path):
    facts = load_facts()
    # WeasyPrint reports layout lengths in CSS pixels (96 per inch).
    usable_px = CONTENT_H * 96
    threshold = usable_px * SPLIT_FRACTION

    split_flags = []
    for fact in facts:
        split_flags.append(estimate_height(fact) > threshold)
    split_count = sum(split_flags)

    hidden = set()
    rendered = None
    iterations = 0
    for iterations in range(1, MAX_DIVIDER_ITERATIONS + 1):
        document = build_document(facts, split_flags, hidden)
        rendered = HTML(string=document, base_url=str(FACTS) + "/").render()
        stranded = stranded_dividers(rendered)
        new = {code: edge for code, edge in stranded.items() if code not in hidden}
        if not new:
            break
        hidden.update(new)
        print(f"divider pass {iterations}: hiding {len(new)} stranded "
              f"(top={sum(e == 'top' for e in new.values())}, "
              f"bottom={sum(e == 'bottom' for e in new.values())})")
        if iterations == MAX_DIVIDER_ITERATIONS:
            # Re-render with the last batch hidden so the written PDF and the
            # warning below describe the same layout.
            document = build_document(facts, split_flags, hidden)
            rendered = HTML(string=document, base_url=str(FACTS) + "/").render()
            remaining = stranded_dividers(rendered)
            if remaining:
                print(f"WARNING: {len(remaining)} dividers still stranded after "
                      f"{MAX_DIVIDER_ITERATIONS} passes: "
                      f"{', '.join(sorted(remaining))}")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    rendered.write_pdf(str(out_path))
    print(f"wrote {out_path}")
    print(f"facts: {len(facts)}; allow-split entries: {split_count}; "
          f"split threshold: {threshold / 96:.1f}in of {CONTENT_H:.1f}in usable height")
    print(f"divider passes: {iterations}; hidden dividers: {len(hidden)}")
    remaining = stranded_dividers(rendered)
    print(f"stranded dividers remaining: {len(remaining)}")
    violations = split_violations(rendered, facts, split_flags)
    if violations:
        codes = ", ".join(f"{c} (pp {p})" for c, p in sorted(violations.items()))
        print(f"WARNING: atomic entries split across pages: {codes}")
    else:
        print("atomic (<=70%) entries split across pages: 0")
    sparse = sparse_pages(rendered)
    print(f"pages ending above {SPLIT_FRACTION:.0%} of content height: {len(sparse)}")
    for number, used, code in sparse:
        print(f"  p{number}: {used:.0%} used, last={code}")


def main():
    parser = argparse.ArgumentParser(description="Build the 6x9 PDF edition.")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT, help="output PDF path")
    args = parser.parse_args()
    build(args.out)


if __name__ == "__main__":
    main()
