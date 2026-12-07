#!/usr/bin/env python3
"""Build one page per fact + collections + static site for GitHub Pages."""
import re, shutil, html
from pathlib import Path
import yaml
import markdown

ROOT = Path(__file__).resolve().parent.parent
MS = ROOT / "manuscript"
FACTS = ROOT / "facts"
DOCS = ROOT / "docs"

SOURCES = [
    ("01-ch1-2.md", "stocking"),
    ("01b-words.md", "stocking"),
    ("02-ch3-5.md", "stocking"),
    ("03-ch6-7.md", "stocking"),
    ("04-ch8-9.md", "stocking"),
    ("04b-filler.md", "stocking"),
    ("07-receipts.md", "receipts"),
    ("08-unplaced.md", "spare"),
    ("09-extras-quarantine.md", "extras"),
]

def slugify(s):
    s = re.sub(r"^\s*[RSXD]\d+\.\s*", "", s)
    s = s.lower()
    s = re.sub(r"[^a-z0-9]+", "-", s)
    return s.strip("-")[:70]

def parse_file(path, book):
    lines = path.read_text(encoding="utf-8").splitlines()
    has_h3 = any(l.startswith("### ") for l in lines)
    fact_level = 3 if has_h3 else 2
    chapter = ""
    out = []
    cur = None
    for line in lines:
        m = re.match(r"^(#{1,4})\s+(.*)$", line)
        if m:
            level, title = len(m.group(1)), m.group(2).strip()
            if level == fact_level:
                if cur: out.append(cur)
                cur = {"title": title, "lines": [], "chapter": chapter}
                continue
            if level < fact_level:
                if cur:
                    out.append(cur); cur = None
                chapter = title
                continue
            if cur:
                cur["lines"].append(line)
            continue
        if cur is not None:
            cur["lines"].append(line)
    if cur: out.append(cur)
    facts = []
    for item in out:
        body = "\n".join(item["lines"]).strip()
        body = body.strip("-").strip()
        receipt = ""
        rm = re.search(r"\*Receipt:(.*?)\*", body, re.S)
        if rm:
            receipt = re.sub(r"\s+", " ", rm.group(1)).strip()
            body = (body[:rm.start()] + body[rm.end():]).strip()
        body = re.sub(r"\n{3,}", "\n\n", body).strip()
        facts.append({
            "title": re.sub(r"^\s*[RSXD]\d+\.\s*", "", item["title"]).strip(),
            "chapter": item["chapter"],
            "book": book,
            "body": body,
            "receipt": receipt,
        })
    return facts

def main():
    if FACTS.exists():
        shutil.rmtree(FACTS)
    FACTS.mkdir(parents=True)
    all_facts = []
    n = 0
    for fname, book in SOURCES:
        p = MS / fname
        if not p.exists():
            print("missing", p); continue
        for f in parse_file(p, book):
            n += 1
            f["code"] = f"F{n:03d}"
            f["order"] = n
            f["slug"] = f"{f['code']}-{slugify(f['title'])}"
            f["tier"] = "A"
            all_facts.append(f)
            fm = {
                "code": f["code"], "title": f["title"], "chapter": f["chapter"],
                "book": f["book"], "order": f["order"], "tier": f["tier"],
                "sources": f["receipt"],
            }
            text = "---\n" + yaml.safe_dump(fm, sort_keys=False, allow_unicode=True) + "---\n\n" + f["body"] + "\n"
            (FACTS / f"{f['slug']}.md").write_text(text, encoding="utf-8")
    (FACTS / "ORDER.md").write_text(
        "# Suggested order\n\n" + "\n".join(f"{f['order']}. {f['code']} — {f['title']}" for f in all_facts) + "\n",
        encoding="utf-8")
    print("facts:", len(all_facts))

    # collections
    def clean_chapter(c):
        c = re.sub(r"^Chapter\s+\d+\s*[—–-]\s*", "", c)
        c = re.sub(r"^Part\s+[IVXLC]+\s*[—–-]\s*", "", c)
        return c.strip()

    collections = []
    seen = set()
    for f in all_facts:
        key = ("chapter", f["chapter"])
        if f["chapter"] and key not in seen:
            seen.add(key)
            nice = clean_chapter(f["chapter"])
            collections.append({
                "slug": "chapter-" + slugify(nice),
                "title": nice,
                "kind": "Chapter",
                "facts": [g for g in all_facts if g["chapter"] == f["chapter"]],
            })
    specials = [
        ("buffett", "Warren Buffett", lambda f: "Buffett" in f["title"]),
        ("billionaires", "Billionaires", lambda f: any(k in f["title"] for k in ["Buffett", "Jensen Huang", "Sultan of Brunei", "Mansa Musa", "richest 1%"])),
        ("egypt", "Ancient Egypt", lambda f: "Egypt" in f["chapter"] or "Egypt" in f["title"] or "pyramid" in f["title"].lower() or "Cleopatra" in f["title"]),
        ("food-origins", "Food Origins", lambda f: any(k in f["title"].lower() for k in ["fortune cookie", "orange chicken", "mongolian beef", "hamburger", "tea", "coffee"])),
    ]
    for slug, title, pred in specials:
        fs = [f for f in all_facts if pred(f)]
        if fs:
            collections.append({"slug": slug, "title": title, "kind": "Collection", "facts": fs})

    build_site(all_facts, collections)
    print("site built")

def md(text):
    return markdown.markdown(text, extensions=["extra", "sane_lists"])

CSS = """
:root{--bg:#faf7f0;--ink:#1c1a17;--muted:#6f6a61;--line:#e3ddd0;--accent:#b23a2e;--panel:#fffdf8}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font-family:Georgia,'Times New Roman',serif;line-height:1.65}
a{color:var(--accent);text-decoration:none}
a:hover{text-decoration:underline}
.wrap{max-width:780px;margin:0 auto;padding:0 24px}
header.site{border-bottom:1px solid var(--line);padding:18px 0;margin-bottom:40px}
header.site .wrap{display:flex;justify-content:space-between;align-items:baseline;gap:16px}
header.site .brand{font-weight:bold;font-size:18px}
header.site .brand a{color:var(--ink)}
header.site nav a{color:var(--muted);font-size:14px;margin-left:16px}
h1{font-size:clamp(30px,5vw,46px);line-height:1.1;margin:0 0 12px;letter-spacing:-.02em}
h2{font-size:22px;margin:44px 0 12px;border-bottom:1px solid var(--line);padding-bottom:8px}
h3{font-size:18px;margin:28px 0 8px}
.meta{color:var(--muted);font-size:14px;margin:0 0 28px}
.code{display:inline-block;font-family:ui-monospace,Consolas,monospace;font-size:12px;letter-spacing:.08em;background:var(--ink);color:var(--bg);padding:4px 8px;border-radius:4px;vertical-align:middle}
.badge{display:inline-block;font-size:11px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);border:1px solid var(--line);padding:3px 8px;border-radius:999px;margin-left:8px}
article p{font-size:18px}
article img{max-width:100%;height:auto;display:block;margin:28px auto;border:1px solid var(--line);border-radius:6px;background:#fff}
.receipt{margin:36px 0 0;padding:16px 18px;background:var(--panel);border-left:3px solid var(--accent);font-size:14px;color:var(--muted)}
.receipt strong{color:var(--ink)}
.pager{display:flex;justify-content:space-between;gap:16px;margin:48px 0;padding-top:20px;border-top:1px solid var(--line);font-size:14px}
.pager a{max-width:46%}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:12px;margin:18px 0 8px}
.card{display:block;background:var(--panel);border:1px solid var(--line);border-radius:8px;padding:14px 16px}
.card:hover{border-color:var(--accent)}
.card .t{font-size:16px;color:var(--ink);display:block;margin-bottom:6px}
.card .c{font-family:ui-monospace,Consolas,monospace;font-size:11px;color:var(--muted);letter-spacing:.06em}
.list{list-style:none;padding:0;margin:0}
.list li{padding:10px 0;border-bottom:1px solid var(--line);display:flex;gap:12px;align-items:baseline}
.list .c{font-family:ui-monospace,Consolas,monospace;font-size:11px;color:var(--muted);min-width:44px}
footer{border-top:1px solid var(--line);margin-top:64px;padding:24px 0 48px;color:var(--muted);font-size:13px}
.lede{font-size:19px;color:var(--muted);max-width:620px}
"""

def page(title, body, root=".", desc=""):
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}">
<link rel="stylesheet" href="{root}/style.css"></head><body>
<header class="site"><div class="wrap"><div class="brand"><a href="{root}/index.html">Think You Know History</a></div>
<nav><a href="{root}/index.html">All facts</a><a href="{root}/collections/buffett.html">Buffett</a><a href="{root}/collections/billionaires.html">Billionaires</a><a href="{root}/collections/food-origins.html">Food origins</a></nav></div></header>
<main class="wrap">{body}</main>
<footer><div class="wrap">Fact repository · <a href="https://github.com/MichaelYao88/think-you-know-history">source on GitHub</a></div></footer>
</body></html>"""

def build_site(all_facts, collections):
    if DOCS.exists(): shutil.rmtree(DOCS)
    (DOCS / "facts").mkdir(parents=True)
    (DOCS / "collections").mkdir(parents=True)
    (DOCS / "style.css").write_text(CSS, encoding="utf-8")
    (DOCS / ".nojekyll").write_text("", encoding="utf-8")
    charts_src = ROOT / "assets" / "charts"
    if charts_src.exists():
        shutil.copytree(charts_src, DOCS / "assets" / "charts")

    # fact pages
    for i, f in enumerate(all_facts):
        body = f'<div class="meta"><span class="code">{f["code"]}</span> <span class="badge">{html.escape(f["chapter"])}</span></div>'
        body += f"<h1>{html.escape(f['title'])}</h1>"
        body += f'<article>{md(f["body"])}</article>'
        if f["receipt"]:
            body += f'<div class="receipt"><strong>Receipts:</strong> {html.escape(f["receipt"])}</div>'
        prev = all_facts[i-1] if i > 0 else None
        nxt = all_facts[i+1] if i+1 < len(all_facts) else None
        nav = '<div class="pager">'
        nav += f'<a href="{prev["slug"]}.html">← {prev["code"]} {html.escape(prev["title"][:60])}</a>' if prev else '<span></span>'
        nav += f'<a href="{nxt["slug"]}.html" style="text-align:right">{nxt["code"]} {html.escape(nxt["title"][:60])} →</a>' if nxt else '<span></span>'
        nav += '</div>'
        body += nav
        (DOCS / "facts" / f"{f['slug']}.html").write_text(page(f'{f["code"]} · {f["title"]}', body, root="..", desc=f["title"]), encoding="utf-8")

    # collection pages
    for c in collections:
        items = "".join(f'<li><span class="c">{x["code"]}</span><a href="../facts/{x["slug"]}.html">{html.escape(x["title"])}</a></li>' for x in c["facts"])
        body = f'<div class="meta"><span class="badge">{c["kind"]}</span></div><h1>{html.escape(c["title"])}</h1>'
        body += f'<p class="lede">{len(c["facts"])} facts.</p><ul class="list">{items}</ul>'
        (DOCS / "collections" / f'{c["slug"]}.html').write_text(page(c["title"], body, root="..", desc=c["title"]), encoding="utf-8")

    # index
    coll_cards = "".join(f'<a class="card" href="collections/{c["slug"]}.html"><span class="t">{html.escape(c["title"])}</span><span class="c">{len(c["facts"])} facts</span></a>' for c in collections)
    body = '<h1>Think You Know History</h1><p class="lede">Every fact is its own page. Start anywhere, or use a collection.</p>'
    body += f'<h2>Collections</h2><div class="grid">{coll_cards}</div>'
    body += '<h2>All facts</h2>'
    current_book = None
    for f in all_facts:
        if f["book"] != current_book:
            current_book = f["book"]
            body += f'<h3>{ {"stocking":"The light book","receipts":"The Receipts","spare":"Spare facts","extras":"Extras & disputed"}[current_book] }</h3><ul class="list">'
        body += f'<li><span class="c">{f["code"]}</span><a href="facts/{f["slug"]}.html">{html.escape(f["title"])}</a></li>'
    body += '</ul>'
    (DOCS / "index.html").write_text(page("Think You Know History — facts", body, root=".", desc="A fact repository."), encoding="utf-8")

if __name__ == "__main__":
    main()
