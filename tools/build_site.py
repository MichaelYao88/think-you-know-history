#!/usr/bin/env python3
"""Build one page per fact + theme collections + tempo path for GitHub Pages."""
import re, shutil, html, json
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

# Move these facts to the back of their book for reading order, without
# changing their F-codes (which would break URLs and the interface).
MOVE_TO_BACK = {"F077"}

# Facts reclassified as filler: tagged "filler" and moved to the end of their book.
FILLER_CODES = {
    "F026", "F029", "F030", "F032", "F036", "F044", "F046", "F048", "F054", "F057", "F060", "F062", "F067", "F074", "F075", "F077", "F151", "F153", "F164",
    "F084", "F112", "F114", "F115", "F116", "F117",
    "F119", "F120", "F121", "F130", "F131",
    "F145", "F165", "F166", "F171", "F172", "F173",
}

# Extra theme tags for facts that are clearly war-related but fall outside the
# war chapter's keyword net.
BOOK_ORDER = [
    "F203",
    "F191",
    "F198",
    "F192",
    "F197",
    "F080",
    "F159",
    "F158",
    "F015",
    "F152",
    "F038",
    "F005",
    "F037",
    "F065",
    "F184",
    "F176",
    "F002",
    "F001",
    "F034",
    "F189",
    "F190",
    "F003",
    "F006",
    "F033",
    "F031",
    "F008",
    "F196",
    "F009",
    "F012",
    "F013",
    "F014",
    "F050",
    "F051",
    "F052",
    "F053",
    "F188",
    "F027",
    "F028",
    "F016",
    "F017",
    "F018",
    "F019",
    "F020",
    "F205",
    "F206",
    "F021",
    "F022",
    "F023",
    "F024",
    "F025",
    "F199",
    "F040",
    "F187",
    "F194",
    "F195",
    "F201",
    "F193",
    "F041",
    "F042",
    "F043",
    "F047",
    "F049",
    "F055",
    "F056",
    "F058",
    "F059",
    "F061",
    "F063",
    "F064",
    "F169",
    "F170",
    "F035",
    "F066",
    "F068",
    "F069",
    "F070",
    "F202",
    "F177",
    "F039",
    "F178",
    "F071",
    "F072",
    "F073",
    "F076",
    "F078",
    "F079",
    "F186",
    "F081",
    "F082",
    "F083",
    "F085",
    "F086",
    "F087",
    "F088",
    "F089",
    "F090",
    "F091",
    "F093",
    "F094",
    "F095",
    "F096",
    "F097",
    "F147",
    "F148",
    "F149",
    "F150",
    "F154",
    "F155",
    "F156",
    "F157",
    "F136",
    "F160",
    "F161",
    "F007",
    "F179",
    "F180",
    "F118",
    "F092",
    "F122",
    "F124",
    "F126",
    "F127",
    "F129",
    "F133",
    "F134",
    "F200",
    "F181",
    "F182",
    "F138",
    "F139",
    "F140",
    "F141",
    "F142",
    "F143",
    "F144",
    "F146",
    "F204",
    "F183",
    "F185",
    "F167",
    "F168",
    "F162",
    "F163",
]

THEME_OVERRIDES = {
    "F007": "money",  # AAirpass story
    "F186": "system", # China poverty comparison
    "F187": "ancient",# deep human history
    "F188": "body",   # happiness/parenthood
    "F189": "money",  # wealth inequality
    "F190": "money",  # wealth growth
    "F191": "words",  # forks invented in China
    "F192": "words",  # fork manners
    "F193": "ancient",# wool dog
    "F194": "ancient",# farming wheat
    "F195": "ancient",# founder crops
    "F202": "body",   # ABCC11 body odor and submarines
    "F204": "belief", # modern horoscope astrology
    "F205": "food",   # meat consumption by country
    "F206": "food",   # alcohol consumption by country
    "F197": "food",   # spaghetti by hand
    "F198": "words",  # four-tine fork
    "F199": "food",   # Haagen-Dazs marketing history
}

TAG_EXTRAS = {
    "F073": ["war"],  # Confederate monuments
    "F082": ["war"],  # War Plan Red
    "F083": ["war"],  # North Korea tree incident
    "F113": ["war"],  # Hedy Lamarr / WWII
    "F121": ["war"],  # Bengal famine / WWII
    "F174": ["filler"],  # disputed appendix
    "F175": ["filler"],  # disputed appendix
    "F177": ["words"], "F178": ["words"], "F179": ["words"],
    "F180": ["words"], "F181": ["words"], "F182": ["words"],
    "F183": ["words"], "F184": ["words"], "F185": ["words"],
}

# slug, title, description, keywords
THEMES = [
    ("body", "The Body",
     "What is actually true about you.",
     ["tongue taste map", "vein blood", "five senses", "testosterone", "tarrare"]),
    ("myths", "The Story You Were Taught",
     "Myths, corrections, and the version that got edited.",
     ["columbus", "viking", "napoleon", "einstein", "ten percent", "great wall",
      "salem", "let them eat cake", "spanish flu", "iron maiden", "betsy ross",
      "pledge of allegiance", "national anthem", "in god we trust",
      "pocahontas", "squanto", "cinco de mayo"]),
    ("belief", "The Machinery of Belief",
     "How religious ideas formed.",
     ["december 25", "trinity", "canon", "original bible", "revelation", "satan",
      "hell", "monotheistic", "monotheism", "jesus", "pericope", "aisha", "freud"]),
    ("media", "The Screen",
     "Movies, quotes, and the lines that were never said.",
     ["argo", "21 whitewashed", "whitewashed", "movie", "film", "hollywood",
      "elementary", "beam me up", "luke, i am", "play it again", "titanic",
      "pearl harbor", "the patriot", "u-571", "braveheart", "gladiator",
      "great wall cast"]),
    ("empire", "The Record",
     "Empire, coups, and the ledger.",
     ["1833", "haiti", "congo", "human zoo", "india produced", "berlin conference",
      "amritsar", "bengal famine", "iran, 1953", "oil company became bp",
      "guatemala", "chile, 1973", "nixon:", "corruption list"]),
    ("war", "War and What It Leaves",
     "Wars, atrocities, and the aftermath.",
     ["philippine-american", "kill everyone over ten", "agent orange", "tiger force",
      "french women", "eisenhower", "grant on the mexican", "spot resolutions",
      "atomic bombs"]),
    ("money", "Money and Power",
     "Who owns what, and how.",
     ["buffett", "sultan of brunei", "mansa musa", "carnegie", "rockefeller",
      "howard hughes", "onassis", "aairpass", "richest 1%"]),
    ("food", "The Table",
     "Where the food came from.",
     ["fortune cookies", "hawaiian pizza", "orange chicken", "mongolian beef",
      "chinese restaurants", "world's number-one tea", "hamburger", "ketchup",
      "sandwich", "italians use less garlic"]),
    ("words", "Language",
     "Words and what they used to mean.",
     ["ketchup", "sandwich", "quarantine", "muscle", "disaster", "salary",
      "porcupine", "mortgage", "sinister", "candidate", "vaccine", "boycott",
      "literally", "pineapple", "concrete", "shrimp"]),
    ("ancient", "The Ancient World",
     "Before the modern world.",
     ["egypt", "pyramid", "mammoth", "cleopatra", "oxford", "tenochtitlan",
      "cahokia", "inca", "sparta", "xerxes", "gladiator", "roman toilets",
      "library of alexandria", "first author"]),
    ("system", "The Hidden System",
     "The machinery running underneath.",
     ["liberty bell", "waffle house", "eruv", "oil wells", "armenia",
      "sterilized flies", "traffic jams", "blue is", "wombats",
      "sing all the time", "mercator", "greenland"]),
    ("crime", "Crime and Punishment",
     "Who gets counted, and who gets punished.",
     ["prison population", "cowboys", "serial killer"]),
    ("us-history", "American History",
     "The American record.",
     ["tulsa", "martin luther king", "confederate monuments", "regime change",
      "dangerous for children", "immigrants", "texas", "green book",
      "founding fathers", "washington ran", "lincoln is the only",
      "cinco de mayo"]),
    ("filler", "Filler",
     "Facts moved to the back.",
     []),
]

THEME_BY_SLUG = {t[0]: (t[1], t[2]) for t in THEMES}

CHAPTER_THEME = [
    ("Chapter 1 —", "money"), ("Chapter 1b", "words"), ("Words Are Weird", "words"),
    ("Chapter 2 —", "ancient"), ("Chapter 3 —", "myths"), ("Chapter 4 —", "ancient"),
    ("Chapter 5 —", "media"), ("Chapter 6 —", "words"), ("Chapter 7 —", "myths"),
    ("Chapter 8 —", "body"), ("Chapter 9 —", "system"),
    ("Part I —", "empire"), ("Part II —", "empire"), ("Part III —", "war"),
    ("Part IV —", "myths"), ("Part V —", "system"),
    ("Filler", "system"), ("Part Three", "myths"), ("Part One B", "myths"),
    ("Appendix", "myths"),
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
        code = ""
        body_lines = []
        for line in item["lines"]:
            cm = re.match(r"<!--\s*code:\s*(F\d+)\s*-->", line.strip())
            if cm:
                code = cm.group(1)
                continue
            body_lines.append(line)
        body = "\n".join(body_lines).strip()
        body = body.strip("-").strip()
        receipt = ""
        rm = re.search(r"\*Receipt:(.*?)\*", body, re.S)
        if rm:
            receipt = re.sub(r"\s+", " ", rm.group(1)).strip()
            body = (body[:rm.start()] + body[rm.end():]).strip()
        body = re.sub(r"\n{3,}", "\n\n", body).strip()
        facts.append({
            "code": code,
            "title": re.sub(r"^\s*[RSXD]\d+\.\s*", "", item["title"]).strip(),
            "chapter": item["chapter"],
            "book": book,
            "body": body,
            "receipt": receipt,
        })
    return facts

def assign_themes(f):
    text = (f["title"] + " " + f["body"]).lower()
    matches = []
    for slug, title, desc, keys in THEMES:
        for k in keys:
            if re.search(r"\b" + re.escape(k.lower()) + r"\b", text):
                matches.append((slug, title, desc))
                break
    if not matches:
        for key, slug in CHAPTER_THEME:
            if key in f["chapter"]:
                t, d = THEME_BY_SLUG[slug]
                matches.append((slug, t, d))
                break
    if not matches:
        matches = [("other", "Other", "Uncategorised.")]
    if "filler" in f["chapter"].lower() and not any(m[0] == "filler" for m in matches):
        matches.insert(0, ("filler", "Filler", "Facts moved to the back."))
    return matches

RELATED_PAIRS = [
    ("iran, 1953", "oil company became bp"),
    ("guatemala, 1954", "coup led to a civil war"),
    ("sultan of brunei", "richest 1%"),
    ("turkey is the world", "ottoman empire lasted"),
]

def related_for(f, all_facts):
    rel = []
    for g in all_facts:
        if g["code"] == f["code"]:
            continue
        if g["title"].lower() == f["title"].lower():
            rel.append(g); continue
        for a, b in RELATED_PAIRS:
            if a in f["title"].lower() and b in g["title"].lower():
                rel.append(g); break
            if b in f["title"].lower() and a in g["title"].lower():
                rel.append(g); break
    seen, out = set(), []
    for g in rel:
        if g["code"] in seen: continue
        seen.add(g["code"]); out.append(g)
    return out

def main():
    if FACTS.exists():
        shutil.rmtree(FACTS)
    FACTS.mkdir(parents=True)
    all_facts = []
    n = 0
    used_codes = set()
    next_code = 176
    for fname, book in SOURCES:
        p = MS / fname
        if not p.exists():
            print("missing", p); continue
        for f in parse_file(p, book):
            f["source"] = fname
            n += 1
            code = f.get("code") or ""
            if not code or code in used_codes:
                while f"F{next_code:03d}" in used_codes:
                    next_code += 1
                code = f"F{next_code:03d}"
                next_code += 1
            used_codes.add(code)
            f["code"] = code
            f["order"] = n
            f["slug"] = f"{f['code']}-{slugify(f['title'])}"
            f["tier"] = "A"
            f["words"] = len(re.findall(r"[A-Za-z0-9'’-]+", f["body"]))
            if f["code"] in FILLER_CODES:
                f["chapter"] = "Filler"
            f["themes"] = assign_themes(f)
            if f["code"] in THEME_OVERRIDES:
                slug = THEME_OVERRIDES[f["code"]]
                t, d = THEME_BY_SLUG[slug]
                f["themes"] = [(slug, t, d)]
            f["theme"] = f["themes"][0][0]
            f["tags"] = [t[0] for t in f["themes"]]
            for extra in TAG_EXTRAS.get(f["code"], []):
                if extra not in f["tags"]:
                    f["tags"].append(extra)
            all_facts.append(f)
            fm = {
                "code": f["code"], "title": f["title"], "chapter": f["chapter"],
                "book": f["book"], "order": f["order"], "tier": f["tier"],
                "theme": f["theme"], "tags": f["tags"], "sources": f["receipt"],
            }
            text = "---\n" + yaml.safe_dump(fm, sort_keys=False, allow_unicode=True) + "---\n\n" + f["body"] + "\n"
            (FACTS / f"{f['slug']}.md").write_text(text, encoding="utf-8")

    # Reading order: the curated light book first, then the remaining facts,
    # then everything tagged filler at the very end.
    book_index = {code: i for i, code in enumerate(BOOK_ORDER)}
    light = [f for f in all_facts if f["code"] in book_index]
    light.sort(key=lambda f: book_index[f["code"]])
    rest = [f for f in all_facts if f["code"] not in book_index
            and f["code"] not in FILLER_CODES and "filler" not in f["tags"]]
    filler = [f for f in all_facts if f["code"] in FILLER_CODES or "filler" in f["tags"]]
    all_facts = light + rest + filler

    (FACTS / "ORDER.md").write_text(
        "# Suggested order\n\n" + "\n".join(f"{i}. {f['code']} — {f['title']}" for i, f in enumerate(all_facts, 1)) + "\n",
        encoding="utf-8")
    print("facts:", len(all_facts))

    theme_cols = []
    for slug, title, desc, keys in THEMES:
        fs = [f for f in all_facts if slug in f["tags"]]
        if fs:
            theme_cols.append({"slug": "theme-" + slug, "title": title,
                               "kind": "Theme", "desc": desc, "facts": fs})

    specials = [
        ("buffett", "Warren Buffett", lambda f: "Buffett" in f["title"]),
        ("billionaires", "Billionaires", lambda f: any(k in f["title"] for k in ["Buffett", "Sultan of Brunei", "Mansa Musa", "richest 1%"])),
        ("egypt", "Ancient Egypt", lambda f: "Egypt" in f["chapter"] or "Egypt" in f["title"] or "pyramid" in f["title"].lower() or "Cleopatra" in f["title"]),
        ("food-origins", "Food Origins", lambda f: any(k in f["title"].lower() for k in ["fortune cookie", "orange chicken", "mongolian beef", "hamburger", "tea", "coffee", "hawaiian pizza"])),
        ("fork", "The Fork", lambda f: f["code"] in {"F191", "F198", "F192", "F197"}),
    ]
    special_cols = []
    for slug, title, pred in specials:
        fs = [f for f in all_facts if pred(f)]
        if fs:
            special_cols.append({"slug": slug, "title": title, "kind": "Collection",
                                 "desc": "", "facts": fs})

    by_len = sorted(all_facts, key=lambda f: f["words"], reverse=True)
    tempo = []
    i, j = 0, len(by_len) - 1
    while i <= j:
        tempo.append(by_len[i]); i += 1
        if i <= j:
            tempo.append(by_len[j]); j -= 1

    build_site(all_facts, theme_cols + special_cols, tempo)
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
header.site .wrap{display:flex;justify-content:space-between;align-items:baseline;gap:16px;flex-wrap:wrap}
header.site .brand{font-weight:bold;font-size:18px}
header.site .brand a{color:var(--ink)}
header.site nav a{color:var(--muted);font-size:14px;margin-left:16px}
h1{font-size:clamp(30px,5vw,46px);line-height:1.1;margin:0 0 12px;letter-spacing:-.02em}
h2{font-size:22px;margin:44px 0 12px;border-bottom:1px solid var(--line);padding-bottom:8px}
h3{font-size:18px;margin:28px 0 8px}
.meta{color:var(--muted);font-size:14px;margin:0 0 28px}
.code{display:inline-block;font-family:ui-monospace,Consolas,monospace;font-size:12px;letter-spacing:.08em;background:var(--ink);color:var(--bg);padding:4px 8px;border-radius:4px;vertical-align:middle}
.badge{display:inline-block;font-size:11px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);border:1px solid var(--line);padding:3px 8px;border-radius:999px;margin-left:8px}
.tag{display:inline-block;font-size:11px;color:var(--accent);border:1px solid var(--line);padding:3px 8px;border-radius:999px;margin:2px 4px 2px 0}
article p{font-size:18px}
article img{max-width:100%;height:auto;display:block;margin:28px auto;border:1px solid var(--line);border-radius:6px;background:#fff}
.receipt{margin:36px 0 0;padding:16px 18px;background:var(--panel);border-left:3px solid var(--accent);font-size:14px;color:var(--muted)}
.receipt strong{color:var(--ink)}
.pager{display:flex;justify-content:space-between;gap:16px;margin:48px 0 0;padding-top:20px;border-top:1px solid var(--line);font-size:14px}
.pager a{max-width:46%}
.hint{color:var(--muted);font-size:12px;text-align:center;margin:12px 0 0;letter-spacing:.04em}
kbd{font-family:ui-monospace,Consolas,monospace;font-size:11px;border:1px solid var(--line);border-bottom-width:2px;border-radius:4px;padding:1px 5px;background:var(--panel)}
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
table{width:100%;border-collapse:collapse;margin:24px 0;font-size:15px}
th,td{padding:9px 10px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}
th{font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:var(--muted);border-bottom:1px solid var(--ink)}
tbody tr:last-child td{border-bottom:none}
td:not(:first-child),th:not(:first-child){text-align:right;font-variant-numeric:tabular-nums}
"""

# Old slugs for facts that were merged into another page. These keep the
# old URLs working instead of returning a 404.
REDIRECTS = {
    "F188-having-kids-makes-you-less-happy-in-some-ways": "F188-does-having-kids-make-you-happier",
    "F181-rickshaw-is-short-for-a-japanese-person-power-vehicle": "F181-rickshaw-is-from-japanese",
    "F123-the-oil-company-became-bp": "F122-the-gas-company-bp-hides-a-crazy-past",
    "F125-the-coup-led-to-a-civil-war-that-killed-about-200-000": "F124-guatemala-1954",
    "F128-nixon-make-the-economy-scream": "F127-chile-1973",
    "F135-eisenhower-thought-the-bomb-was-unnecessary": "F071-did-the-atomic-bombs-end-the-war",
    "F136-grant-on-the-mexican-war": "F136-grant-and-lincoln-on-the-mexican-war",
    "F137-lincoln-s-spot-resolutions": "F136-grant-and-lincoln-on-the-mexican-war",
}

NAV_SCRIPT = """
<script>
document.addEventListener('keydown', function (e) {
  if (e.target && /INPUT|TEXTAREA|SELECT/.test(e.target.tagName)) return;
  if (e.key === 'ArrowLeft') {
    var a = document.querySelector('a[rel="prev"]');
    if (a) { e.preventDefault(); location.href = a.href; }
  }
  if (e.key === 'ArrowRight') {
    var a = document.querySelector('a[rel="next"]');
    if (a) { e.preventDefault(); location.href = a.href; }
  }
});
</script>
"""

def page(title, body, root=".", desc=""):
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}">
<link rel="stylesheet" href="{root}/style.css"></head><body>
<header class="site"><div class="wrap"><div class="brand"><a href="{root}/index.html">Think You Know History</a></div>
<nav><a href="{root}/index.html">Themes</a><a href="{root}/book.html">Book</a><a href="{root}/final-book.html">Final Book</a><a href="{root}/tempo.html">Tempo</a><a href="{root}/index.html#all">All facts</a><a href="{root}/collections/buffett.html">Buffett</a><a href="{root}/editor.html">Edit</a></nav></div></header>
<main class="wrap">{body}</main>
<footer><div class="wrap">Fact repository · <a href="https://github.com/MichaelYao88/think-you-know-history">source on GitHub</a></div></footer>
""" + NAV_SCRIPT + "</body></html>"

def build_site(all_facts, collections, tempo):
    if DOCS.exists(): shutil.rmtree(DOCS)
    (DOCS / "facts").mkdir(parents=True)
    (DOCS / "collections").mkdir(parents=True)
    (DOCS / "style.css").write_text(CSS, encoding="utf-8")
    (DOCS / ".nojekyll").write_text("", encoding="utf-8")
    charts_src = ROOT / "assets" / "charts"
    if charts_src.exists():
        shutil.copytree(charts_src, DOCS / "assets" / "charts")
    images_src = ROOT / "assets" / "images"
    if images_src.exists():
        shutil.copytree(images_src, DOCS / "assets" / "images")

    editor_src = ROOT / "assets" / "editor.html"
    if editor_src.exists():
        shutil.copy2(editor_src, DOCS / "editor.html")

    payload = [{
        "id": f'{f["source"]}|{f["code"]}',
        "code": f["code"],
        "title": f["title"],
        "body": f["body"],
        "receipt": f["receipt"],
        "source": f["source"],
        "book": f["book"],
        "chapter": f["chapter"],
    } for f in all_facts]
    (DOCS / "facts.json").write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
    pdf_src = ROOT / "books" / "think-you-know-history.pdf"
    if pdf_src.exists():
        (DOCS / "books").mkdir(parents=True, exist_ok=True)
        shutil.copy2(pdf_src, DOCS / "books" / pdf_src.name)

    for i, f in enumerate(all_facts):
        tags = " ".join(f'<a class="tag" href="../collections/theme-{t}.html">{html.escape(t)}</a>' for t in f["tags"])
        body = f'<div class="meta"><span class="code">{f["code"]}</span></div>'
        body += f"<h1>{html.escape(f['title'])}</h1>"
        body += f'<div style="margin-bottom:24px">{tags}</div>'
        body += f'<article>{md(f["body"])}</article>'
        if f["receipt"]:
            body += f'<div class="receipt"><strong>Receipts:</strong> {html.escape(f["receipt"])}</div>'
        rel = related_for(f, all_facts)
        if rel:
            links = " · ".join(f'<a href="{g["slug"]}.html">{g["code"]} {html.escape(g["title"][:50])}</a>' for g in rel)
            body += f'<div class="receipt"><strong>Related:</strong> {links}</div>'
        prev = all_facts[i-1] if i > 0 else None
        nxt = all_facts[i+1] if i+1 < len(all_facts) else None
        nav = '<div class="pager">'
        nav += f'<a rel="prev" href="{prev["slug"]}.html">← {prev["code"]} {html.escape(prev["title"][:60])}</a>' if prev else '<span></span>'
        nav += f'<a rel="next" href="{nxt["slug"]}.html" style="text-align:right">{nxt["code"]} {html.escape(nxt["title"][:60])} →</a>' if nxt else '<span></span>'
        nav += '</div>'
        nav += '<p class="hint"><kbd>←</kbd> <kbd>→</kbd> to page</p>'
        body += nav
        (DOCS / "facts" / f"{f['slug']}.html").write_text(page(f'{f["code"]} · {f["title"]}', body, root="..", desc=f["title"]), encoding="utf-8")

    for old, new in REDIRECTS.items():
        target = f"{new}.html"
        redirect = (
            '<!doctype html><html><head><meta charset="utf-8">'
            f'<meta http-equiv="refresh" content="0; url={target}">'
            '<title>Moved</title></head><body>'
            f'<p>This fact moved to <a href="{target}">{new}</a>.</p>'
            '</body></html>'
        )
        (DOCS / "facts" / f"{old}.html").write_text(redirect, encoding="utf-8")

    for c in collections:
        items = "".join(f'<li><span class="c">{x["code"]}</span><a href="../facts/{x["slug"]}.html">{html.escape(x["title"])}</a></li>' for x in c["facts"])
        body = f'<div class="meta"><span class="badge">{c["kind"]}</span></div><h1>{html.escape(c["title"])}</h1>'
        if c.get("desc"):
            body += f'<p class="lede">{html.escape(c["desc"])}</p>'
        body += f'<p class="lede">{len(c["facts"])} facts.</p><ul class="list">{items}</ul>'
        (DOCS / "collections" / f'{c["slug"]}.html').write_text(page(c["title"], body, root="..", desc=c["title"]), encoding="utf-8")

    items = "".join(f'<li><span class="c">{x["code"]}</span><a href="facts/{x["slug"]}.html">{html.escape(x["title"])}</a> <span style="color:var(--muted);font-size:12px">{x["words"]}w</span></li>' for x in tempo)
    body = '<div class="meta"><span class="badge">Reading order</span></div><h1>Tempo</h1>'
    body += '<p class="lede">Long, short, long, short — the order that keeps the pages moving. Longest first, then shortest, working inward.</p>'
    body += f'<ul class="list">{items}</ul>'
    (DOCS / "tempo.html").write_text(page("Tempo — reading order", body, root=".", desc="A long/short reading order."), encoding="utf-8")

    light = [f for f in all_facts if f["code"] in BOOK_ORDER]
    items = "".join(f'<li><span class="c">{x["code"]}</span><a href="facts/{x["slug"]}.html">{html.escape(x["title"])}</a></li>' for x in light)
    body = '<div class="meta"><span class="badge">Book</span></div><h1>Think You Know History?</h1>'
    body += f'<p class="lede">The light book: {len(light)} facts, in reading order.</p>'
    body += '<p><a class="card" href="final-book.html"><span class="t">Read the final book</span><span class="c">one fact at a time, arrow keys</span></a></p>'
    body += f'<ul class="list">{items}</ul>'
    (DOCS / "book.html").write_text(page("Think You Know History? — the light book", body, root=".", desc="The light book reading order."), encoding="utf-8")

    # Final-book reader: one fact at a time, arrows scoped to the book order.
    slides = []
    toc = []
    for i, f in enumerate(light):
        fact_html = md(f["body"]).replace('src="../assets/', 'src="assets/').replace('href="../assets/', 'href="assets/')
        receipt = f'<div class="receipt"><strong>Receipts:</strong> {html.escape(f["receipt"])}</div>' if f["receipt"] else ""
        active = " active" if i == 0 else ""
        slides.append(
            f'<section class="book-fact{active}" id="{f["code"]}">'
            f'<div class="meta"><span class="code">{f["code"]}</span></div>'
            f'<h1>{html.escape(f["title"])}</h1>'
            f'<article>{fact_html}</article>{receipt}</section>'
        )
        toc.append(f'<a href="#{f["code"]}">{i + 1}. {html.escape(f["title"])}</a>')

    book_css = """<style>
main.wrap{max-width:1120px}
.book-shell{display:grid;grid-template-columns:300px minmax(0,1fr);gap:40px;align-items:start}
.book-toc{position:sticky;top:18px;max-height:calc(100vh - 36px);overflow:auto;border-right:1px solid var(--line);padding-right:16px}
.book-toc .toc-label{font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);margin-bottom:8px}
.book-toc a{display:block;font-size:13px;line-height:1.35;padding:4px 0;color:var(--muted)}
.book-toc a.active{color:var(--accent);font-weight:bold}
.book-fact{display:none}
.book-fact.active{display:block}
.book-nav{display:flex;justify-content:space-between;align-items:center;gap:16px;border-top:1px solid var(--line);margin-top:44px;padding-top:18px;font-size:14px}
.book-progress{color:var(--muted);font-size:12px;letter-spacing:.06em}
@media(max-width:820px){.book-shell{display:block}.book-toc{position:static;max-height:none;border-right:none;padding-right:0;margin-bottom:24px;border-bottom:1px solid var(--line);padding-bottom:12px}.book-toc a{display:inline-block;margin-right:12px}}
</style>"""
    body = book_css
    body += '<div class="meta"><span class="badge">Final book</span> <a class="tag" href="books/think-you-know-history.pdf" download>PDF</a></div><h1>Think You Know History?</h1>'
    body += f'<p class="lede">The final book — {len(light)} facts, in order. Use the arrows or ← →.</p>'
    body += '<div class="book-shell"><nav class="book-toc" id="book-toc"><div class="toc-label">Contents</div>'
    body += "".join(toc)
    body += '</nav><div class="book-main">'
    body += "".join(slides)
    body += '<div class="book-nav"><a id="book-prev" href="#">← Previous</a><span class="book-progress" id="book-progress"></span><a id="book-next" href="#">Next →</a></div>'
    body += '</div></div>'
    body += """<script>
(function(){
  var slides = Array.prototype.slice.call(document.querySelectorAll('.book-fact'));
  var links = Array.prototype.slice.call(document.querySelectorAll('.book-toc a'));
  var prev = document.getElementById('book-prev');
  var next = document.getElementById('book-next');
  var progress = document.getElementById('book-progress');
  var i = 0;
  function fromHash(){
    var h = location.hash.slice(1);
    var n = slides.findIndex(function(s){ return s.id === h; });
    return n < 0 ? 0 : n;
  }
  function show(n, push){
    n = Math.max(0, Math.min(slides.length - 1, n));
    i = n;
    slides.forEach(function(s, k){ s.classList.toggle('active', k === n); });
    links.forEach(function(a, k){ a.classList.toggle('active', k === n); });
    progress.textContent = (n + 1) + ' / ' + slides.length;
    prev.style.visibility = n === 0 ? 'hidden' : 'visible';
    next.style.visibility = n === slides.length - 1 ? 'hidden' : 'visible';
    prev.href = '#' + slides[Math.max(0, n - 1)].id;
    next.href = '#' + slides[Math.min(slides.length - 1, n + 1)].id;
    if (push) history.replaceState(null, '', '#' + slides[n].id);
    window.scrollTo(0, 0);
  }
  prev.addEventListener('click', function(e){ e.preventDefault(); show(i - 1, true); });
  next.addEventListener('click', function(e){ e.preventDefault(); show(i + 1, true); });
  window.addEventListener('hashchange', function(){ show(fromHash(), false); });
  document.addEventListener('keydown', function(e){
    if (e.target && /INPUT|TEXTAREA|SELECT/.test(e.target.tagName)) return;
    if (e.key === 'ArrowLeft') { e.preventDefault(); show(i - 1, true); }
    if (e.key === 'ArrowRight') { e.preventDefault(); show(i + 1, true); }
  });
  show(fromHash(), false);
})();
</script>"""
    (DOCS / "final-book.html").write_text(page("Think You Know History? — final book", body, root=".", desc="The final book reading order."), encoding="utf-8")


    theme_cols = [c for c in collections if c["kind"] == "Theme"]
    cards = "".join(f'<a class="card" href="collections/{c["slug"]}.html"><span class="t">{html.escape(c["title"])}</span><span class="c">{len(c["facts"])} facts</span></a>' for c in theme_cols)
    body = '<h1>Think You Know History</h1><p class="lede">A corpus of facts, organised by theme. Read by interest, by book, or by tempo.</p>'
    body += f'<h2>Themes</h2><div class="grid">{cards}</div>'
    body += '<h2>Reading paths</h2><div class="grid">'
    body += f'<a class="card" href="book.html"><span class="t">The Light Book</span><span class="c">{len(light)} facts in reading order</span></a>'
    body += f'<a class="card" href="final-book.html"><span class="t">Final Book</span><span class="c">{len(light)} facts, arrow-key reading</span></a>'
    body += '<a class="card" href="editor.html"><span class="t">Edit facts</span><span class="c">browser editor · GitHub token</span></a>'
    body += '<a class="card" href="collections/fork.html"><span class="t">The Fork</span><span class="c">3 facts</span></a>'
    body += '<a class="card" href="tempo.html"><span class="t">Tempo</span><span class="c">long / short alternation</span></a>'
    body += '<a class="card" href="collections/buffett.html"><span class="t">Warren Buffett</span><span class="c">collection</span></a>'
    body += '<a class="card" href="collections/egypt.html"><span class="t">Ancient Egypt</span><span class="c">collection</span></a>'
    body += '</div>'
    body += '<h2 id="all">All facts</h2>'
    for slug, title, desc, keys in THEMES:
        fs = [f for f in all_facts if slug in f["tags"]]
        if not fs: continue
        body += f'<h3>{html.escape(title)} <span style="color:var(--muted);font-size:14px">{len(fs)}</span></h3><ul class="list">'
        for f in fs:
            body += f'<li><span class="c">{f["code"]}</span><a href="facts/{f["slug"]}.html">{html.escape(f["title"])}</a></li>'
        body += '</ul>'
    body += f'<h3>Every fact, by code <span style="color:var(--muted);font-size:14px">{len(all_facts)}</span></h3><ul class="list">'
    for f in sorted(all_facts, key=lambda x: x["code"]):
        body += f'<li><span class="c">{f["code"]}</span><a href="facts/{f["slug"]}.html">{html.escape(f["title"])}</a></li>'
    body += '</ul>'
    (DOCS / "index.html").write_text(page("Think You Know History — facts", body, root=".", desc="A fact repository."), encoding="utf-8")

if __name__ == "__main__":
    main()
