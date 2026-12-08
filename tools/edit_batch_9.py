#!/usr/bin/env python3
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MS = ROOT / "manuscript"
CHARTS = ROOT / "assets" / "charts"

# ---------- F190 chart: 1960-2024, real USD, log scale ----------
years = [1960, 1980, 1990, 2000, 2010, 2020, 2024]
richest = [10.6e9, 7.4e9, 30e9, 113e9, 78e9, 218e9, 244e9]
median = [53e3, 92.5e3, 113e3, 99e3, 111e3, 148e3, 193e3]
xs = [90 + i * 100 for i in range(len(years))]

def y(v):
    return 340 - (__import__("math").log10(v) - 4) * 32.5

svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="760" height="430" viewBox="0 0 760 430" font-family="Georgia, serif">',
       '  <rect width="760" height="430" fill="#fbf9f4"/>',
       '  <text x="24" y="32" font-size="20" font-weight="bold" fill="#1a1a1a">The richest American vs the median household, 1960-2024</text>',
       '  <text x="24" y="54" font-size="13" fill="#666">Wealth in 2024 dollars, log scale</text>']
ticks = [(4, "10k"), (5, "100k"), (6, "1M"), (7, "10M"), (8, "100M"), (9, "1B"), (10, "10B"), (11, "100B"), (12, "1T")]
for log, label in ticks:
    yy = y(10 ** log)
    svg.append(f'  <line x1="80" y1="{yy:.1f}" x2="720" y2="{yy:.1f}" stroke="#e3ddd0"/>')
    svg.append(f'  <text x="70" y="{yy+4:.1f}" font-size="10.5" fill="#777" text-anchor="end">{label}</text>')
for x, yr in zip(xs, years):
    svg.append(f'  <text x="{x}" y="370" font-size="11" fill="#444" text-anchor="middle">{yr}</text>')
sp = " ".join(f"{x},{y(v):.1f}" for x, v in zip(xs, richest))
mp = " ".join(f"{x},{y(v):.1f}" for x, v in zip(xs, median))
svg.append(f'  <polyline points="{sp}" fill="none" stroke="#c9353a" stroke-width="3"/>')
svg.append(f'  <polyline points="{mp}" fill="none" stroke="#3d6b8e" stroke-width="3"/>')
for x, v in zip(xs, richest):
    svg.append(f'  <circle cx="{x}" cy="{y(v):.1f}" r="4" fill="#c9353a"/>')
for x, v in zip(xs, median):
    svg.append(f'  <circle cx="{x}" cy="{y(v):.1f}" r="4" fill="#3d6b8e"/>')
svg.append(f'  <text x="680" y="{y(richest[-1])-10:.1f}" font-size="11.5" fill="#c9353a" text-anchor="end" font-weight="bold">Richest $244B</text>')
svg.append(f'  <text x="680" y="{y(median[-1])-10:.1f}" font-size="11.5" fill="#3d6b8e" text-anchor="end" font-weight="bold">Median $193k</text>')
svg.append('  <text x="24" y="404" font-size="10.5" fill="#777">Source: Forbes; Federal Reserve Survey of Consumer Finances; CPI inflation adjustment.</text>')
svg.append('  <text x="24" y="420" font-size="10.5" fill="#777">Historical values are estimates; the direction is robust.</text>')
svg.append('</svg>')
(CHARTS / "richest-vs-median.svg").write_text("\n".join(svg) + "\n", encoding="utf-8")
print("F190 chart rewritten")

# ---------- F190 body ----------
p = MS / "08-unplaced.md"
s = p.read_text(encoding="utf-8")
old = """Since 1990, the richest American's fortune has grown from about $12.5 billion (Sam Walton) to about $244 billion (Elon Musk) — roughly 20 times. Over the same period, median household net worth rose from about $47,000 to about $193,000 — roughly four times. The richest American's wealth grew about five times faster than the typical household's.

The chart indexes both to 1990 = 100. The top line is the richest American; the bottom line is the median household. The gap is the story: the richest person's wealth is now about 1,300 times the median household's, up from about 270 times in 1990.

These are estimates. The richest person changes; Forbes valuations move with markets; SCF medians are survey-based. The direction is robust.

![Richest American vs median household wealth, indexed](../assets/charts/richest-vs-median.svg)"""
new = """Since 1960, the richest American's fortune has grown from about $1 billion (J. Paul Getty) to about $244 billion (Elon Musk) — roughly 24 times in inflation-adjusted dollars. Median household net worth rose from about $53,000 to about $193,000 — roughly four times. The richest American's wealth grew about five to six times faster than the typical household's.

The chart plots both in 2024 dollars on a log scale, because the richest line is measured in billions and the median in thousands. The gap is the story: the richest person's wealth is now about 1,300 times the median household's, up from about 200 times in 1960.

These are estimates. The richest person changes; Forbes valuations move with markets; SCF medians are survey-based; the early figures are reconstructed. The direction is robust.

![Richest American vs median household wealth, 1960-2024](../assets/charts/richest-vs-median.svg)"""
assert old in s
s = s.replace(old, new, 1)
p.write_text(s, encoding="utf-8")
print("F190 body updated")

# ---------- F147 ----------
p = MS / "07-receipts.md"
s = p.read_text(encoding="utf-8")
s = s.replace(
    "### R? Pocahontas was kidnapped, held for ransom, and never returned",
    "### R? The real story of Pocahontas",
    1,
)
# heading may have a different R number; replace by title text only
s = s.replace(
    "Pocahontas was kidnapped, held for ransom, and never returned",
    "The real story of Pocahontas",
    1,
)
old2 = "Her real name was Matoaka; \"Pocahontas\" was a childhood nickname. She was the daughter of Wahunsenaca, the paramount chief the English called Powhatan."
new2 = "The real story of Pocahontas begins with her name: Matoaka. \"Pocahontas\" was a childhood nickname. She was the daughter of Wahunsenaca, the paramount chief the English called Powhatan."
assert old2 in s
s = s.replace(old2, new2, 1)
p.write_text(s, encoding="utf-8")
print("F147 retitled and opening updated")

# ---------- F146 ----------
p = MS / "07-receipts.md"
s = p.read_text(encoding="utf-8")
old3 = """The image hardened in the nineteenth and twentieth centuries. Warner Sallman's *Head of Christ* (1940) was printed in hundreds of millions of copies and became the default American Jesus. Missionaries carried European images around the world.

The image is a European self-portrait."""
new3 = """The beard is older than the whiteness. A bearded Jesus appears in early Christian art as a sign of adulthood, wisdom, and Jewish identity; the clean-shaven Good Shepherd was the youthful alternative. The beard became standard in the Byzantine *Christ Pantocrator* and survived the Renaissance. The skin colour changed with the artists, not the theology.

The image hardened in the nineteenth and twentieth centuries. Warner Sallman's *Head of Christ* (1940) was printed in hundreds of millions of copies and became the default American Jesus. Missionaries carried European prints and statues to Africa, Asia, and the Americas, and the white Jesus became the default in many mission churches. Local Christian art often made Jesus look local — Ethiopian icons, Japanese images, Latin American mestizo Christs — but the European image travelled with empire and then with American mass culture.

The image is a European self-portrait that went global."""
assert old3 in s
s = s.replace(old3, new3, 1)
p.write_text(s, encoding="utf-8")
print("F146 expanded")
