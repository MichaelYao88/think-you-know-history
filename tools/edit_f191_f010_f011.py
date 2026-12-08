#!/usr/bin/env python3
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MS = ROOT / "manuscript"

# Remove the period from the fork fact title.
p = MS / "08-unplaced.md"
s = p.read_text(encoding="utf-8")
old = "### S21. Forks were invented in China."
new = "### S21. Forks were invented in China"
assert old in s
s = s.replace(old, new, 1)
p.write_text(s, encoding="utf-8")
print("F191 title punctuation fixed")

# Keep F010 and F011 as standalone facts, but remove them from the book.
p = ROOT / "tools" / "build_site.py"
s = p.read_text(encoding="utf-8")
m = re.search(r"BOOK_ORDER = \[(.*?)\n\]", s, re.S)
order = re.findall(r'"(F\d+)"', m.group(1))
for code in ("F010", "F011"):
    assert code in order
    order.remove(code)
assert len(order) == len(set(order))
block = "BOOK_ORDER = [\n" + "".join(f'    "{c}",\n' for c in order) + "]"
s = s[:m.start()] + block + s[m.end():]
p.write_text(s, encoding="utf-8")
print("F010/F011 removed from book; count", len(order))
