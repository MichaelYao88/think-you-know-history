#!/usr/bin/env python3
import re
from pathlib import Path

p = Path("tools/build_site.py")
s = p.read_text(encoding="utf-8")
m = re.search(r"BOOK_ORDER = \[(.*?)\n\]", s, re.S)
order = re.findall(r'"(F\d+)"', m.group(1))

for c in ["F007", "F177"]:
    order.remove(c)

idx = order.index("F161")
order.insert(idx + 1, "F007")

idx = order.index("F070")
order.insert(idx + 1, "F177")

assert len(order) == len(set(order))
block = "BOOK_ORDER = [\n" + "".join(f'    "{c}",\n' for c in order) + "]"
s = s[:m.start()] + block + s[m.end():]
p.write_text(s, encoding="utf-8")
print("moved; count", len(order))
