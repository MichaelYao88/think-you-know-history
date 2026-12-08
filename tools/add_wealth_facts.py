#!/usr/bin/env python3
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MS = ROOT / "manuscript"
CHARTS = ROOT / "assets" / "charts"

# ---------- F189 ----------
f189 = """### S19. If America's wealth were $10, the bottom 50% would own 2 cents
<!-- code: F189 -->

The top 1% of American adults own about 34.9% of the country's wealth. The bottom 50% own about 0.2%.

Scale the country's wealth to $10. The top 1% hold about $3.49 of that $10. The bottom half hold about 2 cents.

That is one of the widest gaps in the rich world, though not the widest at the top. Brazil's top 1% own 39.5% of wealth, and its bottom 50% own 2.0%. The UK's top 1% own 21.3% and its bottom 50% 4.6%; Germany 27.9% and 3.4%; Japan 24.6% and 4.6%; China 30.4% and 6.3%.

The American combination is distinctive: a high top share and a bottom half with almost nothing. Wealth is not just unequal; at the bottom it is close to absent.

![Top 1% and bottom 50% wealth shares](../assets/charts/wealth-top1-bottom50.svg)

*Receipt: World Inequality Database, 2026 (US 2019; others 2024).*"""

# ---------- F190 ----------
f190 = """### S20. The richest American's wealth grew about five times faster than the median household's
<!-- code: F190 -->

Since 1990, the richest American's fortune has grown from about $12.5 billion (Sam Walton) to about $244 billion (Elon Musk) — roughly 20 times. Over the same period, median household net worth rose from about $47,000 to about $193,000 — roughly four times. The richest American's wealth grew about five times faster than the typical household's.

The chart indexes both to 1990 = 100. The top line is the richest American; the bottom line is the median household. The gap is the story: the richest person's wealth is now about 1,300 times the median household's, up from about 270 times in 1990.

These are estimates. The richest person changes; Forbes valuations move with markets; SCF medians are survey-based. The direction is robust.

![Richest American vs median household wealth, indexed](../assets/charts/richest-vs-median.svg)

*Receipt: Forbes; Federal Reserve Survey of Consumer Finances; historical net-worth series.*"""

p = MS / "08-unplaced.md"
s = p.read_text(encoding="utf-8").rstrip()
s += "\n\n" + f189 + "\n\n" + f190 + "\n"
p.write_text(s, encoding="utf-8")
print("F189/F190 added")

# ---------- chart 1: dumbbell ----------
rows = [
    ("Brazil", 39.46, 2.03),
    ("United States", 34.88, 0.22),
    ("China", 30.42, 6.32),
    ("Germany", 27.85, 3.43),
    ("Japan", 24.62, 4.62),
    ("United Kingdom", 21.30, 4.64),
]
svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="760" height="430" viewBox="0 0 760 430" font-family="Georgia, serif">',
       '  <rect width="760" height="430" fill="#fbf9f4"/>',
       '  <text x="24" y="32" font-size="20" font-weight="bold" fill="#1a1a1a">Wealth share: top 1% vs bottom 50%</text>',
       '  <text x="24" y="54" font-size="13" fill="#666">Share of total household wealth, latest available year</text>']
# axis 0-40%, x 220-700
for tick in [0, 10, 20, 30, 40]:
    x = 220 + tick * 12
    svg.append(f'  <line x1="{x}" y1="78" x2="{x}" y2="360" stroke="#e3ddd0"/>')
    svg.append(f'  <text x="{x}" y="380" font-size="11" fill="#777" text-anchor="middle">{tick}%</text>')
y = 110
for name, top, bottom in rows:
    ty = y
    by = y
    tx = 220 + top * 12
    bx = 220 + bottom * 12
    svg.append(f'  <text x="24" y="{y+5}" font-size="14" fill="#222">{name}</text>')
    svg.append(f'  <line x1="{bx}" y1="{by}" x2="{tx}" y2="{ty}" stroke="#c9c2b4" stroke-width="2"/>')
    svg.append(f'  <circle cx="{bx}" cy="{by}" r="5" fill="#3d6b8e"/>')
    svg.append(f'  <circle cx="{tx}" cy="{ty}" r="5" fill="#c9353a"/>')
    svg.append(f'  <text x="{bx-8}" y="{by+4}" font-size="11" fill="#3d6b8e" text-anchor="end">{bottom:.1f}%</text>')
    svg.append(f'  <text x="{tx+8}" y="{ty+4}" font-size="11" fill="#c9353a">{top:.1f}%</text>')
    y += 42
svg.append('  <circle cx="520" cy="398" r="5" fill="#c9353a"/><text x="532" y="402" font-size="11.5" fill="#333">Top 1%</text>')
svg.append('  <circle cx="610" cy="398" r="5" fill="#3d6b8e"/><text x="622" y="402" font-size="11.5" fill="#333">Bottom 50%</text>')
svg.append('  <text x="24" y="422" font-size="10.5" fill="#777">Source: World Inequality Database, 2026. US 2019; others 2024.</text>')
svg.append('</svg>')
(CHARTS / "wealth-top1-bottom50.svg").write_text("\n".join(svg) + "\n", encoding="utf-8")
print("chart 1 written")

# ---------- chart 2: indexed lines ----------
years = [1990, 2000, 2010, 2020, 2024]
richest = [12.5, 63, 54, 179, 244]
median = [47, 55, 77.3, 121.7, 192.7]
ri = [v / richest[0] * 100 for v in richest]
mi = [v / median[0] * 100 for v in median]
xs = [100, 250, 400, 550, 700]
def ypos(v):
    return 340 - v * 0.13
svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="760" height="430" viewBox="0 0 760 430" font-family="Georgia, serif">',
       '  <rect width="760" height="430" fill="#fbf9f4"/>',
       '  <text x="24" y="32" font-size="20" font-weight="bold" fill="#1a1a1a">The richest American vs the median household</text>',
       '  <text x="24" y="54" font-size="13" fill="#666">Wealth, indexed to 1990 = 100</text>']
for tick in [0, 500, 1000, 1500, 2000]:
    yy = ypos(tick)
    svg.append(f'  <line x1="90" y1="{yy}" x2="700" y2="{yy}" stroke="#e3ddd0"/>')
    svg.append(f'  <text x="80" y="{yy+4}" font-size="11" fill="#777" text-anchor="end">{tick}</text>')
for x, yr in zip(xs, years):
    svg.append(f'  <text x="{x}" y="370" font-size="12" fill="#444" text-anchor="middle">{yr}</text>')
sp = " ".join(f"{x},{ypos(v):.1f}" for x, v in zip(xs, ri))
mp = " ".join(f"{x},{ypos(v):.1f}" for x, v in zip(xs, mi))
svg.append(f'  <polyline points="{sp}" fill="none" stroke="#c9353a" stroke-width="3"/>')
svg.append(f'  <polyline points="{mp}" fill="none" stroke="#3d6b8e" stroke-width="3"/>')
for x, v in zip(xs, ri):
    svg.append(f'  <circle cx="{x}" cy="{ypos(v):.1f}" r="4" fill="#c9353a"/>')
for x, v in zip(xs, mi):
    svg.append(f'  <circle cx="{x}" cy="{ypos(v):.1f}" r="4" fill="#3d6b8e"/>')
svg.append(f'  <text x="690" y="{ypos(ri[-1])-10:.1f}" font-size="12" fill="#c9353a" text-anchor="end" font-weight="bold">Richest 1,952</text>')
svg.append(f'  <text x="690" y="{ypos(mi[-1])-10:.1f}" font-size="12" fill="#3d6b8e" text-anchor="end" font-weight="bold">Median 410</text>')
svg.append('  <text x="24" y="404" font-size="10.5" fill="#777">Source: Forbes; Federal Reserve Survey of Consumer Finances.</text>')
svg.append('  <text x="24" y="420" font-size="10.5" fill="#777">Richest: $12.5B to $244B. Median household: $47k to $193k.</text>')
svg.append('</svg>')
(CHARTS / "richest-vs-median.svg").write_text("\n".join(svg) + "\n", encoding="utf-8")
print("chart 2 written")

# ---------- BOOK_ORDER: after F034 ----------
p = ROOT / "tools" / "build_site.py"
s = p.read_text(encoding="utf-8")
m = re.search(r"BOOK_ORDER = \[(.*?)\n\]", s, re.S)
order = re.findall(r'"(F\d+)"', m.group(1))
for c in ["F189", "F190"]:
    if c in order:
        order.remove(c)
idx = order.index("F034")
order = order[:idx+1] + ["F189", "F190"] + order[idx+1:]
assert len(order) == len(set(order))
block = "BOOK_ORDER = [\n" + "".join(f'    "{c}",\n' for c in order) + "]"
s = s[:m.start()] + block + s[m.end():]

# theme override money
old = '"F188": "body",   # happiness/parenthood'
new = '"F188": "body",   # happiness/parenthood\n    "F189": "money",  # wealth inequality\n    "F190": "money",  # wealth growth'
assert old in s
s = s.replace(old, new, 1)
p.write_text(s, encoding="utf-8")
print("BOOK_ORDER updated; count", len(order))
