#!/usr/bin/env python3
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Columbus -> F196
p = ROOT / "manuscript" / "02-ch3-5.md"
s = p.read_text(encoding="utf-8")
old = "## Diseases from Columbus wiped out 96% of the population\n<!-- code: F187 -->"
new = "## Diseases from Columbus wiped out 96% of the population\n<!-- code: F196 -->"
assert old in s
s = s.replace(old, new, 1)
p.write_text(s, encoding="utf-8")

# Spaghetti -> F197
p = ROOT / "manuscript" / "08-unplaced.md"
s = p.read_text(encoding="utf-8")
old = "### S23. Italians used to eat spaghetti with their hands\n<!-- code: F193 -->"
new = "### S23. Italians used to eat spaghetti with their hands\n<!-- code: F197 -->"
assert old in s
s = s.replace(old, new, 1)
p.write_text(s, encoding="utf-8")

# BOOK_ORDER replacements
p = ROOT / "tools" / "build_site.py"
s = p.read_text(encoding="utf-8")
s = s.replace('"F187",', '"F196",', 1)
s = s.replace('"F193",', '"F197",', 1)
p.write_text(s, encoding="utf-8")
print("codes remapped")
