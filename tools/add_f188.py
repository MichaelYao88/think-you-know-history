#!/usr/bin/env python3
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MS = ROOT / "manuscript"

# ---------- new fact ----------
p = MS / "08-unplaced.md"
s = p.read_text(encoding="utf-8").rstrip()
fact = """### S18. Having kids makes you less happy... in some ways
<!-- code: F188 -->

Studies that follow the same people over time keep finding a small happiness dip after a first child. In many rich countries, parents report lower life satisfaction than non-parents, especially in the first years. The size depends on policy: where parental leave, childcare, and family support are generous, the gap shrinks or disappears.

The costs are concrete: sleep, money, housework, and lost free time. The benefits are less about moment-to-moment mood and more about meaning. Parents report more purpose and more moments of joy, even when their average happiness is lower. It is not that children are bad. It is that the ledger has different columns.

*Receipt: Glass, Simon, and Andersson, 2016; Baumeister et al., 2013; OECD family database.*"""
s += "\n\n" + fact + "\n"
p.write_text(s, encoding="utf-8")
print("F188 added")

# ---------- front of book ----------
p = ROOT / "tools" / "build_site.py"
s = p.read_text(encoding="utf-8")
m = re.search(r"BOOK_ORDER = \[(.*?)\n\]", s, re.S)
assert m
order = re.findall(r'"(F\d+)"', m.group(1))
order.remove("F188") if "F188" in order else None
order = ["F188"] + order
assert len(order) == len(set(order))
block = "BOOK_ORDER = [\n" + "".join(f'    "{c}",\n' for c in order) + "]"
s = s[:m.start()] + block + s[m.end():]

# theme override: body
old = '"F007": "money",  # AAirpass story is about money, not food/words'
new = '"F007": "money",  # AAirpass story is about money, not food/words\n    "F188": "body",   # happiness/parenthood'
assert old in s
s = s.replace(old, new, 1)
p.write_text(s, encoding="utf-8")
print("F188 placed first; theme body")
