#!/usr/bin/env python3
import re
from pathlib import Path
s = Path("tools/build_site.py").read_text(encoding="utf-8")
m = re.search(r"BOOK_ORDER = \[(.*?)\]", s, re.S)
order = re.findall(r'"(F\d+)"', m.group(1))
titles = {}
for c in order:
    p = next(Path("facts").glob(c + "-*.md"), None)
    if p:
        t = re.search(r"^title: (.*)$", p.read_text(encoding="utf-8"), re.M).group(1)
        titles[c] = t
for i, c in enumerate(order, 1):
    print(f"{i:3}. {c} — {titles.get(c, '?')}")
