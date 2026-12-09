#!/usr/bin/env python3
from pathlib import Path

# PDF page background: white instead of eggshell
p = Path("tools/build_book_pdf.py")
s = p.read_text(encoding="utf-8")
old = "  --paper: #fbf9f4;"
new = "  --paper: #ffffff;"
assert old in s
s = s.replace(old, new, 1)
p.write_text(s, encoding="utf-8")

# Chart backgrounds: transparent so they take the page colour
changed = 0
for svg in Path("assets/charts").glob("*.svg"):
    t = svg.read_text(encoding="utf-8")
    if 'fill="#fbf9f4"' in t:
        t = t.replace('fill="#fbf9f4"', 'fill="none"')
        svg.write_text(t, encoding="utf-8")
        changed += 1
print("paper white; chart backgrounds transparent:", changed)
