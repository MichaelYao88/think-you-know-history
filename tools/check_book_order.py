#!/usr/bin/env python3
import re
from pathlib import Path
s = Path("tools/build_site.py").read_text(encoding="utf-8")
m = re.search(r"BOOK_ORDER = \[(.*?)\]", s, re.S)
codes = re.findall(r'"(F\d+)"', m.group(1))
print("count", len(codes), "unique", len(set(codes)))
from collections import Counter
dups = [c for c, n in Counter(codes).items() if n > 1]
print("duplicates", dups)
have = {p.name.split("-")[0] for p in Path("facts").glob("F*.md")}
print("missing files", [c for c in codes if c not in have])
order = Path("facts/ORDER.md").read_text(encoding="utf-8").splitlines()
for l in order[113:125]:
    print(l)
