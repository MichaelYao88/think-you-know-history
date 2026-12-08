#!/usr/bin/env python3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHARTS = ROOT / "assets" / "charts"
MS = ROOT / "manuscript"

years = [1960, 1980, 1990, 2000, 2010, 2020, 2024]
richest = [10.6, 7.4, 30, 113, 78, 218, 244]  # billions, 2024 dollars
median = [53, 92.5, 113, 99, 111, 148, 193]  # thousands, 2024 dollars
xs = [120 + i * (580 / 6) for i in range(len(years))]

def yt(v):  # top panel: 0-250B, y 220 -> 100
    return 220 - v * 0.48

def yb(v):  # bottom panel: 0-200k, y 380 -> 280
    return 380 - v * 0.5

svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="760" height="500" viewBox="0 0 760 500" font-family="Georgia, serif">',
       '  <rect width="760" height="500" fill="#fbf9f4"/>',
       '  <text x="24" y="32" font-size="20" font-weight="bold" fill="#1a1a1a">The richest American vs the median household, 1960-2024</text>',
       '  <text x="24" y="54" font-size="13" fill="#666">Wealth in 2024 dollars, linear scales (separate panels)</text>',
       '  <text x="24" y="84" font-size="13" font-weight="bold" fill="#c9353a">Richest American</text>']
# top panel grid/ticks
for val, label in [(0, "$0"), (100, "$100B"), (200, "$200B"), (250, "$250B")]:
    yy = yt(val)
    svg.append(f'  <line x1="120" y1="{yy:.1f}" x2="700" y2="{yy:.1f}" stroke="#e3ddd0"/>')
    svg.append(f'  <text x="110" y="{yy+4:.1f}" font-size="10.5" fill="#777" text-anchor="end">{label}</text>')
# top line
pts = " ".join(f"{x:.1f},{yt(v):.1f}" for x, v in zip(xs, richest))
svg.append(f'  <polyline points="{pts}" fill="none" stroke="#c9353a" stroke-width="3"/>')
for x, v in zip(xs, richest):
    svg.append(f'  <circle cx="{x:.1f}" cy="{yt(v):.1f}" r="3.5" fill="#c9353a"/>')
svg.append(f'  <text x="{xs[-1]:.1f}" y="{yt(richest[-1])-10:.1f}" font-size="11" fill="#c9353a" text-anchor="end">$244B</text>')

# bottom panel
svg.append('  <text x="24" y="260" font-size="13" font-weight="bold" fill="#3d6b8e">Median household</text>')
for val, label in [(0, "$0"), (100, "$100k"), (200, "$200k")]:
    yy = yb(val)
    svg.append(f'  <line x1="120" y1="{yy:.1f}" x2="700" y2="{yy:.1f}" stroke="#e3ddd0"/>')
    svg.append(f'  <text x="110" y="{yy+4:.1f}" font-size="10.5" fill="#777" text-anchor="end">{label}</text>')
pts = " ".join(f"{x:.1f},{yb(v):.1f}" for x, v in zip(xs, median))
svg.append(f'  <polyline points="{pts}" fill="none" stroke="#3d6b8e" stroke-width="3"/>')
for x, v in zip(xs, median):
    svg.append(f'  <circle cx="{x:.1f}" cy="{yb(v):.1f}" r="3.5" fill="#3d6b8e"/>')
svg.append(f'  <text x="{xs[-1]:.1f}" y="{yb(median[-1])-10:.1f}" font-size="11" fill="#3d6b8e" text-anchor="end">$193k</text>')

for x, yr in zip(xs, years):
    svg.append(f'  <text x="{x:.1f}" y="410" font-size="11" fill="#444" text-anchor="middle">{yr}</text>')
svg.append('  <text x="24" y="446" font-size="10.5" fill="#777">Source: Forbes; Federal Reserve Survey of Consumer Finances; CPI inflation adjustment.</text>')
svg.append('  <text x="24" y="462" font-size="10.5" fill="#777">Historical values are estimates; the direction is robust.</text>')
svg.append('</svg>')
(CHARTS / "richest-vs-median.svg").write_text("\n".join(svg) + "\n", encoding="utf-8")
print("linear two-panel chart written")

p = MS / "08-unplaced.md"
s = p.read_text(encoding="utf-8")
old = "The chart plots both in 2024 dollars on a log scale, because the richest line is measured in billions and the median in thousands."
new = "The chart plots both in 2024 dollars with separate linear scales — billions for the richest, thousands for the median — because a single linear axis would flatten the median line to zero."
assert old in s
s = s.replace(old, new, 1)
p.write_text(s, encoding="utf-8")
print("F190 text updated")
