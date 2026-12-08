#!/usr/bin/env python3
from pathlib import Path
p = Path("manuscript/08-unplaced.md")
s = p.read_text(encoding="utf-8")
old = """Parents also report more meaning and purpose, and more moments of intense joy, even when their average mood is lower. The chart is illustrative: the shape comes from longitudinal studies, not a single happiness score. The costs and benefits simply sit in different columns.

![Happiness over a lifetime and after children](../assets/charts/parenthood-happiness.svg)"""
new = """Parents also report more meaning and purpose, and more moments of intense joy, even when their average mood is lower. The chart compares parents with childless adults on three measures: life satisfaction, moment-to-moment happiness, and meaning. The bars are illustrative; the direction comes from longitudinal studies, and the size of the gap depends on policy and the child's age.

![Parents vs childless adults on happiness and meaning](../assets/charts/parenthood-happiness.svg)"""
assert old in s
s = s.replace(old, new, 1)
p.write_text(s, encoding="utf-8")
print("F188 chart text updated")
