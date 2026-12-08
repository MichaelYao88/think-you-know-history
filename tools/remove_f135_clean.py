#!/usr/bin/env python3
import re
from pathlib import Path
p = Path("manuscript/07-receipts.md")
s = p.read_text(encoding="utf-8")
pat = re.compile(r"(?ms)^### [^\n]*\n<!-- code: F135 -->\n.*?(?=^#{1,3} |\Z)")
m = pat.search(s)
if not m:
    raise SystemExit("MISS F135")
assert "<!-- code: F135 -->" in m.group(0)[:300]
s = s[:m.start()] + s[m.end():]
p.write_text(s, encoding="utf-8")
print("F135 removed cleanly")
