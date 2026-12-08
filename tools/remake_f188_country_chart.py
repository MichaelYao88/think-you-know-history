#!/usr/bin/env python3
"""Horizontal bar chart for F188: the parenthood happiness gap by country.

Values are the combined happiness coefficients from Glass, Simon &
Andersson (2016), Table 3, multiplied by 100. Positive means parents were
happier than non-parents; negative means they were less happy.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "charts" / "parenthood-gap-by-country.svg"

# (country, adjusted happiness gap, coefficient x 100)
data = [
    ("Portugal", 7.7),
    ("Hungary", 4.6),
    ("Spain", 3.1),
    ("Norway", 2.0),
    ("Sweden", 1.9),
    ("Finland", 1.5),
    ("France", 1.1),
    ("Russia", 0.7),
    ("Belgium", -0.1),
    ("Germany", -0.6),
    ("Czech Republic", -0.9),
    ("Israel", -1.2),
    ("Netherlands", -2.2),
    ("Denmark", -2.8),
    ("Australia", -4.1),
    ("Poland", -5.0),
    ("Switzerland", -7.0),
    ("New Zealand", -8.2),
    ("UK", -8.3),
    ("Greece", -8.7),
    ("Ireland", -10.0),
    ("USA", -12.7),
]

W, H = 860, 760
LEFT, RIGHT = 180, 800
ZERO_MIN, ZERO_MAX = -14.0, 10.0
ROW_TOP = 106
ROW_H = 24.0
BAR_H = 16.0

zero_x = LEFT + (0 - ZERO_MIN) / (ZERO_MAX - ZERO_MIN) * (RIGHT - LEFT)

def xval(v):
    return LEFT + (v - ZERO_MIN) / (ZERO_MAX - ZERO_MIN) * (RIGHT - LEFT)

svg = [
    '<svg xmlns="http://www.w3.org/2000/svg" width="860" height="760" viewBox="0 0 860 760" font-family="Georgia, serif">',
    '  <rect width="860" height="760" fill="#fbf9f4"/>',
    '  <text x="24" y="32" font-size="21" font-weight="bold" fill="#1a1a1a">The parenthood happiness gap, 22 countries</text>',
    '  <text x="24" y="54" font-size="13" fill="#666">Parents vs. non-parents, adjusted happiness difference (percentage points, approx.)</text>',
    '  <rect x="180" y="72" width="12" height="4" fill="#3d6b8e"/>',
    '  <text x="198" y="77" font-size="11.5" fill="#444">Parents happier</text>',
    '  <rect x="330" y="72" width="12" height="4" fill="#c9353a"/>',
    '  <text x="348" y="77" font-size="11.5" fill="#444">Parents less happy</text>',
]

# Vertical gridlines at readable intervals.
for tick in (-12, -8, -4, 0, 4, 8):
    x = xval(tick)
    color = "#b9b2a3" if tick == 0 else "#e3ddd0"
    width = "1.3" if tick == 0 else "1"
    svg.append(f'  <line x1="{x:.1f}" y1="94" x2="{x:.1f}" y2="650" stroke="{color}" stroke-width="{width}"/>')

# Bars and labels.
for i, (country, value) in enumerate(data):
    cy = ROW_TOP + i * ROW_H
    top = cy - BAR_H / 2
    x = xval(value)
    if value >= 0:
        x0, w = zero_x, x - zero_x
        color = "#3d6b8e"
    else:
        x0, w = x, zero_x - x
        color = "#c9353a"
    svg.append(f'  <rect x="{x0:.1f}" y="{top:.1f}" width="{max(w, 1):.1f}" height="{BAR_H}" fill="{color}" opacity="0.9"/>')
    name_weight = ' font-weight="bold"' if country == "USA" else ""
    name_fill = "#c9353a" if country == "USA" else "#333"
    svg.append(f'  <text x="170" y="{cy+4:.1f}" font-size="11" fill="{name_fill}" text-anchor="end"{name_weight}>{country}</text>')
    if value >= 0:
        lx, anchor = x + 6, "start"
    else:
        lx, anchor = x - 6, "end"
    svg.append(f'  <text x="{lx:.1f}" y="{cy+4:.1f}" font-size="10.5" fill="{color}" text-anchor="{anchor}">{value:+.1f}</text>')

# Axis ticks and labels.
for tick in (-12, -8, -4, 0, 4, 8):
    x = xval(tick)
    label = "0" if tick == 0 else f"{tick:+d}"
    svg.append(f'  <text x="{x:.1f}" y="670" font-size="10.5" fill="#666" text-anchor="middle">{label}</text>')
svg.append('  <text x="490" y="692" font-size="11" fill="#555" text-anchor="middle">Happiness gap (percentage points, approx.)</text>')

# Notes.
svg.append('  <text x="24" y="720" font-size="10.5" fill="#777">Adjusted for sex, age, income, partnership, work, education and occupation. Positive = parents happier than non-parents.</text>')
svg.append('  <text x="24" y="736" font-size="10.5" fill="#777">Source: Glass, Simon &amp; Andersson, American Journal of Sociology, 2016 (22 OECD countries). Coefficients ×100.</text>')
svg.append('  <text x="24" y="752" font-size="10.5" fill="#777">The underlying happiness scale is logged; the bars are approximate percentage-point differences.</text>')
svg.append('</svg>')

OUT.write_text("\n".join(svg) + "\n", encoding="utf-8")
print("wrote", OUT)
