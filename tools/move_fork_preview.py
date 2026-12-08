#!/usr/bin/env python3
import re
from pathlib import Path

# F192 wording
p = Path("manuscript/08-unplaced.md")
s = p.read_text(encoding="utf-8")
old = "A fork implied that a man was too delicate to touch his food, or too eager to copy Italian manners."
new = "A fork implied a man was too delicate to touch his own meat, or too eager to copy Italian manners."
assert old in s
s = s.replace(old, new, 1)
p.write_text(s, encoding="utf-8")
print("F192 wording updated")

# Move fork corpus after F163
p = Path("tools/build_site.py")
s = p.read_text(encoding="utf-8")
m = re.search(r"BOOK_ORDER = \[(.*?)\n\]", s, re.S)
order = re.findall(r'"(F\d+)"', m.group(1))
fork = ["F191", "F198", "F192", "F197"]
order = [c for c in order if c not in fork]
idx = order.index("F163")
order = order[:idx+1] + fork + order[idx+1:]
assert len(order) == len(set(order))
block = "BOOK_ORDER = [\n" + "".join(f'    "{c}",\n' for c in order) + "]"
s = s[:m.start()] + block + s[m.end():]
p.write_text(s, encoding="utf-8")
print("fork corpus moved after F163; count", len(order))
