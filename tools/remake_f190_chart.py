#!/usr/bin/env python3
"""Rebuild F190 as a single linear-scale chart.

The richest American is measured in billions; the median household in
thousands. On one honest linear axis, the median line sits on the x-axis.
That is the point of the chart, not a rendering accident.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "charts" / "richest-vs-median.svg"

years = [1960, 1980, 1990, 2000, 2010, 2020, 2024]
richest = [10.6, 7.4, 30.0, 113.0, 78.0, 218.0, 244.0]  # billions, 2024 dollars
median = [53e3, 92.5e3, 113e3, 99e3, 111e3, 148e3, 193e3]  # dollars, 2024 dollars

W, H = 760, 500
LEFT, RIGHT = 110, 710
TOP, BOTTOM = 100, 385
YMAX = 250.0  # billions

xs = [LEFT + i * (RIGHT - LEFT) / (len(years) - 1) for i in range(len(years))]

def y_billions(v):
    return BOTTOM - (v / YMAX) * (BOTTOM - TOP)

def y_dollars(v):
    return y_billions(v / 1e9)

svg = [
    '<svg xmlns="http://www.w3.org/2000/svg" width="760" height="500" viewBox="0 0 760 500" font-family="Georgia, serif">',
    '  <rect width="760" height="500" fill="#fbf9f4"/>',
    '  <text x="24" y="32" font-size="20" font-weight="bold" fill="#1a1a1a">The richest American vs the median household, 1960–2024</text>',
    '  <text x="24" y="54" font-size="13" fill="#666">Wealth in 2024 dollars, one linear scale (0–$250B), not log</text>',
    '  <rect x="110" y="70" width="14" height="4" fill="#c9353a"/>',
    '  <text x="132" y="75" font-size="12" fill="#444">Richest American</text>',
    '  <rect x="280" y="70" width="14" height="4" fill="#3d6b8e"/>',
    '  <text x="302" y="75" font-size="12" fill="#444">Median household net worth</text>',
]

# Horizontal grid and y-axis labels.
for v in range(0, 251, 50):
    y = y_billions(v)
    svg.append(f'  <line x1="{LEFT}" y1="{y:.1f}" x2="{RIGHT}" y2="{y:.1f}" stroke="#e3ddd0"/>')
    label = "$0" if v == 0 else f"${v}B"
    svg.append(f'  <text x="{LEFT-10}" y="{y+4:.1f}" font-size="10.5" fill="#777" text-anchor="end">{label}</text>')

# Year labels.
for x, year in zip(xs, years):
    svg.append(f'  <text x="{x:.1f}" y="410" font-size="11" fill="#444" text-anchor="middle">{year}</text>')

# Richest line.
pts = " ".join(f"{x:.1f},{y_billions(v):.1f}" for x, v in zip(xs, richest))
svg.append(f'  <polyline points="{pts}" fill="none" stroke="#c9353a" stroke-width="3"/>')
for x, v in zip(xs, richest):
    svg.append(f'  <circle cx="{x:.1f}" cy="{y_billions(v):.1f}" r="3.5" fill="#c9353a"/>')
svg.append(f'  <text x="{xs[0]+8:.1f}" y="{y_billions(richest[0])-9:.1f}" font-size="10.5" fill="#c9353a">$10.6B</text>')
svg.append(f'  <text x="{xs[-1]-4:.1f}" y="{y_billions(richest[-1])-10:.1f}" font-size="11" fill="#c9353a" text-anchor="end">$244B</text>')

# Median line. These values are in dollars; at this scale the line is
# essentially on the zero axis, which is exactly what the chart should show.
mpts = " ".join(f"{x:.1f},{y_dollars(v):.1f}" for x, v in zip(xs, median))
svg.append(f'  <polyline points="{mpts}" fill="none" stroke="#3d6b8e" stroke-width="5" stroke-linecap="round"/>')
for x, v in zip(xs, median):
    svg.append(f'  <circle cx="{x:.1f}" cy="{y_dollars(v):.1f}" r="2.2" fill="#3d6b8e"/>')

svg.append('  <text x="24" y="430" font-size="10.5" fill="#3d6b8e">Blue line: median household net worth, $53k in 1960 to $193k in 2024.</text>')
svg.append('  <text x="24" y="446" font-size="10.5" fill="#3d6b8e">It is not zero; at this scale it is almost flat on the x-axis.</text>')
svg.append('  <text x="24" y="466" font-size="10.5" fill="#777">Source: Forbes; Federal Reserve Survey of Consumer Finances; CPI inflation adjustment.</text>')
svg.append('  <text x="24" y="482" font-size="10.5" fill="#777">Historical values are estimates; the direction is robust.</text>')
svg.append('</svg>')

OUT.write_text("\n".join(svg) + "\n", encoding="utf-8")
print("wrote", OUT)
