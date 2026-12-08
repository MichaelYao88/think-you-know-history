#!/usr/bin/env python3
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MS = ROOT / "manuscript"

# ---------- F162 text ----------
p = MS / "08-unplaced.md"
s = p.read_text(encoding="utf-8")
old = """The UN's medium variant puts China at about 770 million by 2100, down from about 1.4 billion. The low variant goes below half. Japan is projected at about 74 million, down from about 125 million.

The cause is a fertility rate well below replacement, a legacy of the one-child policy, and rising living costs. India has already passed China as the most populous country. The projection is not a forecast of collapse; it is a forecast of ageing and shrinkage."""
new = """The UN's medium variant puts China at about 770 million by 2100, down from about 1.4 billion. The low variant goes below half. Japan is projected at about 74 million, down from about 125 million.

The cause is a fertility rate well below replacement, a legacy of the one-child policy, and rising living costs. India has already passed China as the most populous country. The projection is not a forecast of collapse; it is a forecast of ageing and shrinkage.

The other half of the story is Africa. The same UN projection has Africa rising from about 1.5 billion people in 2024 to about 3.8 billion in 2100. By then Africa could hold more than a third of humanity, up from about one in five today. China's share falls; Africa's rises. The demographic centre of gravity moves south.

![China shrinks, Africa grows](../assets/charts/population-2100.svg)

*Receipt: UN World Population Prospects, 2024; Our World in Data.*"""
assert old in s
s = s.replace(old, new, 1)
p.write_text(s, encoding="utf-8")
print("F162 updated")

# ---------- chart ----------
svg = """<svg xmlns="http://www.w3.org/2000/svg" width="760" height="430" viewBox="0 0 760 430" font-family="Georgia, serif">
  <rect width="760" height="430" fill="#fbf9f4"/>
  <text x="24" y="32" font-size="20" font-weight="bold" fill="#1a1a1a">China shrinks, Africa grows</text>
  <text x="24" y="54" font-size="13" fill="#666">Population, billions, UN medium variant</text>

  <g stroke="#e3ddd0" stroke-width="1">
    <line x1="90" y1="340" x2="650" y2="340"/>
    <line x1="90" y1="275" x2="650" y2="275"/>
    <line x1="90" y1="210" x2="650" y2="210"/>
    <line x1="90" y1="145" x2="650" y2="145"/>
    <line x1="90" y1="80"  x2="650" y2="80"/>
  </g>
  <g font-size="12" fill="#777" text-anchor="end">
    <text x="80" y="345">0</text>
    <text x="80" y="280">1</text>
    <text x="80" y="215">2</text>
    <text x="80" y="150">3</text>
    <text x="80" y="85">4</text>
  </g>

  <g font-size="13" fill="#444">
    <text x="170" y="370">2024</text>
    <text x="570" y="370">2100</text>
  </g>

  <line x1="190" y1="248" x2="590" y2="290" stroke="#c9353a" stroke-width="3"/>
  <circle cx="190" cy="248" r="5" fill="#c9353a"/>
  <circle cx="590" cy="290" r="5" fill="#c9353a"/>

  <line x1="190" y1="241" x2="590" y2="92" stroke="#3d6b8e" stroke-width="3"/>
  <circle cx="190" cy="241" r="5" fill="#3d6b8e"/>
  <circle cx="590" cy="92" r="5" fill="#3d6b8e"/>

  <g font-size="13" fill="#333">
    <text x="205" y="238" fill="#c9353a">China 1.41B</text>
    <text x="205" y="226" fill="#3d6b8e">Africa 1.52B</text>
    <text x="600" y="295" fill="#c9353a" font-weight="bold">0.77B</text>
    <text x="600" y="97" fill="#3d6b8e" font-weight="bold">3.81B</text>
  </g>

  <text x="24" y="404" font-size="10.5" fill="#777">Source: UN World Population Prospects, 2024 (medium variant).</text>
  <text x="24" y="420" font-size="10.5" fill="#777">Africa's share of world population rises from about 18% to about 37%.</text>
</svg>
"""
(ROOT / "assets" / "charts" / "population-2100.svg").write_text(svg, encoding="utf-8")
print("chart written")

# ---------- BOOK_ORDER: F162 and F163 to the front ----------
p = ROOT / "tools" / "build_site.py"
s = p.read_text(encoding="utf-8")
m = re.search(r"BOOK_ORDER = \[(.*?)\n\]", s, re.S)
assert m
order = re.findall(r'"(F\d+)"', m.group(1))
for c in ["F162", "F163"]:
    order.remove(c)
order = ["F162", "F163"] + order
assert len(order) == len(set(order))
block = "BOOK_ORDER = [\n" + "".join(f'    "{c}",\n' for c in order) + "]"
s = s[:m.start()] + block + s[m.end():]
p.write_text(s, encoding="utf-8")
print("F162/F163 moved to front; count", len(order))
