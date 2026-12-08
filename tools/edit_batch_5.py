#!/usr/bin/env python3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MS = ROOT / "manuscript"

# ---------- F051 ----------
p = MS / "02-ch3-5.md"
s = p.read_text(encoding="utf-8")
old = """The Achaemenid Empire allowed local religions, local elites, and local customs to continue. The Cyrus Cylinder records the return of exiled peoples to their homes.

The empire was run through satraps — provincial governors — who collected tribute and kept order while local life went on. Persian kings presented themselves as chosen by the god Ahura Mazda, but they did not usually force their religion on subject peoples."""
new = """The Achaemenid Empire allowed local religions, local elites, and local customs to continue. The Cyrus Cylinder records the return of exiled peoples to their homes.

The dynasty Xerxes inherited had rebuilt the Jewish Temple in Jerusalem. Cyrus allowed the exiles to return; Darius funded the construction; the temple was completed around 516 BCE. Xerxes ruled an empire where subject temples were part of the political order, not a threat to it. The Book of Esther, set in his court, is a later Jewish story about a Persian king who protects his Jewish subjects.

The empire was run through satraps — provincial governors — who collected tribute and kept order while local life went on. Persian kings presented themselves as chosen by the god Ahura Mazda, but they did not usually force their religion on subject peoples."""
assert old in s
s = s.replace(old, new, 1)
p.write_text(s, encoding="utf-8")
print("F051 updated")

# ---------- F017/F018 ----------
p = MS / "01-ch1-2.md"
s = p.read_text(encoding="utf-8")
s = s.replace(
    "## Orange chicken was invented in Hawaii in 1987, for American mouths",
    "## Orange Chicken is Hawaiian",
    1,
)
s = s.replace(
    "## Mongolian beef is from Taiwan, not Mongolia",
    "## Mongolian beef is not Mongolian",
    1,
)
p.write_text(s, encoding="utf-8")
print("F017/F018 retitled")

# ---------- F185 ----------
p = MS / "01b-words.md"
s = p.read_text(encoding="utf-8")
s = s.replace(
    "## The jukebox is named after the juke joint",
    "## The Juke in Jukebox comes from an African word.",
    1,
)
p.write_text(s, encoding="utf-8")
print("F185 retitled")

# ---------- F081 text ----------
p = MS / "04-ch8-9.md"
s = p.read_text(encoding="utf-8")
old = """For a rich country, unusually.

The US child homicide rate is about 3 to 5 per 100,000 children aged 0–19 — roughly six to twenty times Western Europe's, and about three times Russia's or China's. But the hemisphere matters more: El Salvador's rate is about 38, and Venezuela's and Brazil's are about 17. America is an outlier among rich countries and unremarkable next to its neighbours."""
new = """For a rich country, unusually.

The US child homicide rate is about 4.8 per 100,000 children aged 0–19 in the latest data — roughly ten to thirty times Western Europe's, and about five to ten times Russia's or China's. But the hemisphere matters more: Venezuela's rate is about 21, El Salvador's about 15, and Brazil's about 9. America is an outlier among rich countries and unremarkable next to its neighbours."""
assert old in s
s = s.replace(old, new, 1)
s = s.replace(
    "*Receipt: UNICEF, A Familiar Face, 2017; WHO Mortality Database, 2026; Our World in Data.*",
    "*Receipt: WHO Mortality Database via Our World in Data, 2026 (latest year, 2015–2023); UNICEF estimates for India, China, and Nigeria.*",
    1,
)
p.write_text(s, encoding="utf-8")
print("F081 text updated")

# ---------- F081 chart ----------
rows = [
    ("Venezuela", 20.7, 453, False),
    ("El Salvador", 14.6, 320, False),
    ("Nigeria *", 14.0, 307, False),
    ("Brazil", 9.2, 202, False),
    ("Colombia", 9.0, 197, False),
    ("Mexico", 6.0, 131, False),
    ("United States", 4.8, 105, True),
    ("Guatemala", 4.2, 92, False),
    ("South Africa", 2.0, 44, False),
    ("India *", 2.0, 44, False),
    ("China *", 1.0, 22, False),
    ("France", 0.47, 10, False),
    ("Russia", 0.45, 10, False),
    ("Canada", 0.44, 10, False),
    ("Germany", 0.31, 7, False),
    ("United Kingdom", 0.18, 4, False),
    ("Italy", 0.13, 3, False),
    ("Japan", 0.09, 2, False),
]
parts = []
parts.append('<svg xmlns="http://www.w3.org/2000/svg" width="780" height="690" viewBox="0 0 780 690" font-family="Georgia, serif">')
parts.append('  <rect width="780" height="690" fill="#fbf9f4"/>')
parts.append('  <text x="24" y="32" font-size="20" font-weight="bold" fill="#1a1a1a">Child homicide rate by country</text>')
parts.append('  <text x="24" y="54" font-size="13" fill="#666">Deaths per 100,000 children aged 0–19, latest available year</text>')
y = 86
for name, val, width, highlight in rows:
    weight = ' font-weight="bold"' if highlight else ''
    parts.append(f'  <text x="24" y="{y+14}" font-size="13.5" fill="#222"{weight}>{name}</text>')
    color = "#c9353a" if highlight else "#9aa7b8"
    parts.append(f'  <rect x="250" y="{y}" width="{width}" height="18" fill="{color}"/>')
    vx = 250 + width + 8
    parts.append(f'  <text x="{vx}" y="{y+14}" font-size="11.5" fill="#333" font-variant-numeric="tabular-nums">{val}</text>')
    y += 30
parts.append('  <line x1="250" y1="78" x2="250" y2="626" stroke="#ccc" stroke-width="1"/>')
parts.append('  <text x="24" y="648" font-size="10.5" fill="#777">Source: WHO Mortality Database via Our World in Data, 2015–2023.</text>')
parts.append('  <text x="24" y="664" font-size="10.5" fill="#777">*UNICEF estimate (2015). The US is 4.8 per 100,000 in 2022.</text>')
parts.append('</svg>')
(ROOT / "assets" / "charts" / "child-homicide.svg").write_text("\n".join(parts) + "\n", encoding="utf-8")
print("F081 chart updated")

# ---------- BOOK_ORDER: all non-filler facts ----------
p = ROOT / "tools" / "build_site.py"
s = p.read_text(encoding="utf-8")
old = '''    "F063",
    "F064",
    # The body'''
new = '''    "F063",
    "F064",
    "F169",
    "F170",
    # The body'''
assert old in s
s = s.replace(old, new, 1)

old = '''    "F160",
    "F161",
    "F138",'''
new = '''    "F160",
    "F161",
    "F118",
    "F122",
    "F124",
    "F126",
    "F127",
    "F129",
    "F132",
    "F133",
    "F134",
    "F135",
    "F136",
    "F137",
    "F138",'''
assert old in s
s = s.replace(old, new, 1)
p.write_text(s, encoding="utf-8")
print("BOOK_ORDER expanded")
