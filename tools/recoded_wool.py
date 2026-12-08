#!/usr/bin/env python3
from pathlib import Path

# 1. Recode the wool fact from F188 to F193 so the user's F188 happiness fact
#    keeps its intended code.
p = Path("manuscript/02-ch3-5.md")
s = p.read_text(encoding="utf-8")
old = "## Indigenous Americans got wool from a dog, not a sheep\n<!-- code: F188 -->"
new = "## Indigenous Americans got wool from a dog, not a sheep\n<!-- code: F193 -->"
assert old in s
s = s.replace(old, new, 1)
p.write_text(s, encoding="utf-8")

# 2. In BOOK_ORDER, change only the F188 that follows F055 (the wool slot).
p = Path("tools/build_site.py")
s = p.read_text(encoding="utf-8")
old = '    "F055",\n    "F188",'
new = '    "F055",\n    "F193",'
assert old in s
s = s.replace(old, new, 1)
p.write_text(s, encoding="utf-8")
print("wool fact now F193")
