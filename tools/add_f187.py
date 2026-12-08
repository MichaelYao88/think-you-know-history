#!/usr/bin/env python3
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MS = ROOT / "manuscript"

p = MS / "02-ch3-5.md"
s = p.read_text(encoding="utf-8")

fact = """## Diseases from Columbus wiped out 96% of the population
<!-- code: F187 -->

It is estimated that diseases brought by Columbus and the Europeans who followed wiped out about 96% of the Indigenous population of the Americas. Estimates vary, and 96% is at the high end, but the direction is not in doubt: the die-off was catastrophic.

Smallpox, measles, influenza, and other infections did most of the killing. They often arrived before the Europeans themselves, spreading along trade routes and killing whole towns. The first wave came with Columbus's men; later waves came with every ship.

The reason was immunological, not racial. Eurasians had lived for millennia alongside domesticated animals — cattle, pigs, sheep, chickens — and in dense cities. Many of the worst diseases crossed over from those animals and became childhood illnesses that most people survived. Native Americans had few domesticated animals and no long exposure to those pathogens. When the diseases arrived, they hit populations with no acquired immunity. That is why the mortality was so extreme.

*Receipt: Alfred Crosby, The Columbian Exchange; William McNeill, Plagues and Peoples; estimates of pre-Columbian population.*"""

m = re.search(r"(?ms)^## .*?\n<!-- code: F040 -->\n.*?(?=^## |\Z)", s)
assert m
s = s[:m.end()] + "\n\n" + fact + "\n" + s[m.end():]
p.write_text(s, encoding="utf-8")
print("F187 added after F040")

p = ROOT / "tools" / "build_site.py"
s = p.read_text(encoding="utf-8")
old = '    "F040",\n    "F041",'
new = '    "F040",\n    "F187",\n    "F041",'
assert old in s
s = s.replace(old, new, 1)
p.write_text(s, encoding="utf-8")
print("BOOK_ORDER updated")
