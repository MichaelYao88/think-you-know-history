#!/usr/bin/env python3
from pathlib import Path
p = Path("tools/build_site.py")
s = p.read_text(encoding="utf-8")
old = '    "F191": "money",  # wealth growth\n}'
new = '    "F191": "money",  # wealth growth\n    "F199": "food",   # Haagen-Dazs marketing history\n}'
assert old in s
s = s.replace(old, new, 1)
p.write_text(s, encoding="utf-8")
print("F199 theme override added")
