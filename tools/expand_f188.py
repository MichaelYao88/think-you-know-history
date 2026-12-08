#!/usr/bin/env python3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHARTS = ROOT / "assets" / "charts"
MS = ROOT / "manuscript"

# ---------- chart ----------
ages = [20, 30, 35, 40, 50, 60, 70, 80]
life = [7.2, 6.9, 6.6, 6.5, 6.7, 7.0, 7.3, 7.2]
moment = [7.0, 6.4, 5.8, 6.0, 6.5, 6.9, 7.1, 7.0]
xs = [90 + i * 80 for i in range(len(ages))]

def y(v):
    return 340 - (v - 5.0) * 80

svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="760" height="430" viewBox="0 0 760 430" font-family="Georgia, serif">',
       '  <rect width="760" height="430" fill="#fbf9f4"/>',
       '  <text x="24" y="32" font-size="20" font-weight="bold" fill="#1a1a1a">Happiness over a lifetime - and after children</text>',
       '  <text x="24" y="54" font-size="13" fill="#666">Illustrative scores, 0-10</text>']
# shaded young-children band between ages 28 and 45
x1 = 90 + ((28 - 20) / 10) * 80
x2 = 90 + ((45 - 20) / 10) * 80
svg.append(f'  <rect x="{x1:.1f}" y="78" width="{x2-x1:.1f}" height="270" fill="#efe7d7"/>')
svg.append(f'  <text x="{(x1+x2)/2:.1f}" y="96" font-size="10.5" fill="#8a7d66" text-anchor="middle">young children</text>')
# grid + y labels
for tick in [5, 6, 7, 8]:
    yy = y(tick)
    svg.append(f'  <line x1="80" y1="{yy:.1f}" x2="720" y2="{yy:.1f}" stroke="#e3ddd0"/>')
    svg.append(f'  <text x="70" y="{yy+4:.1f}" font-size="11" fill="#777" text-anchor="end">{tick}</text>')
# x labels
for x, a in zip(xs, ages):
    svg.append(f'  <text x="{x}" y="370" font-size="11.5" fill="#444" text-anchor="middle">{a}</text>')
# lines
sp = " ".join(f"{x},{y(v):.1f}" for x, v in zip(xs, life))
mp = " ".join(f"{x},{y(v):.1f}" for x, v in zip(xs, moment))
svg.append(f'  <polyline points="{sp}" fill="none" stroke="#3d6b8e" stroke-width="3"/>')
svg.append(f'  <polyline points="{mp}" fill="none" stroke="#c9353a" stroke-width="3"/>')
for x, v in zip(xs, life):
    svg.append(f'  <circle cx="{x}" cy="{y(v):.1f}" r="4" fill="#3d6b8e"/>')
for x, v in zip(xs, moment):
    svg.append(f'  <circle cx="{x}" cy="{y(v):.1f}" r="4" fill="#c9353a"/>')
svg.append(f'  <text x="722" y="{y(life[-1])+4:.1f}" font-size="11.5" fill="#3d6b8e">Life satisfaction</text>')
svg.append(f'  <text x="722" y="{y(moment[-1])+4:.1f}" font-size="11.5" fill="#c9353a">Momentary happiness</text>')
svg.append('  <text x="24" y="404" font-size="10.5" fill="#777">Source: illustrative shape from Luhmann et al. (2012), Dyrdal et al. (2011),</text>')
svg.append('  <text x="24" y="420" font-size="10.5" fill="#777">Baumeister et al. (2013), and the life-course happiness literature.</text>')
svg.append('</svg>')
(CHARTS / "parenthood-happiness.svg").write_text("\n".join(svg) + "\n", encoding="utf-8")
print("chart written")

# ---------- F188 body ----------
p = MS / "08-unplaced.md"
s = p.read_text(encoding="utf-8")
old = """Studies that follow the same people over time keep finding a small happiness dip after a first child. In many rich countries, parents report lower life satisfaction than non-parents, especially in the first years. The size depends on policy: where parental leave, childcare, and family support are generous, the gap shrinks or disappears.

The costs are concrete: sleep, money, housework, and lost free time. The benefits are less about moment-to-moment mood and more about meaning. Parents report more purpose and more moments of joy, even when their average happiness is lower. The costs and benefits simply sit in different columns."""
new = """Studies that follow the same people over time keep finding a small happiness dip after a first child. In many rich countries, parents report lower life satisfaction than non-parents, especially in the first years. The size depends on policy: where parental leave, childcare, and family support are generous, the gap shrinks or disappears.

Two measures tell different stories. Life satisfaction — the story people tell about their life as a whole — dips modestly and usually recovers within a few years. Moment-to-moment happiness — how a person feels on an ordinary Tuesday — drops harder in the first years, when sleep is broken, time is not your own, and the house is louder. It levels out as children grow and the routine settles.

Parents also report more meaning and purpose, and more moments of intense joy, even when their average mood is lower. The chart is illustrative: the shape comes from longitudinal studies, not a single happiness score. The costs and benefits simply sit in different columns.

![Happiness over a lifetime and after children](../assets/charts/parenthood-happiness.svg)"""
assert old in s
s = s.replace(old, new, 1)
p.write_text(s, encoding="utf-8")
print("F188 expanded")
