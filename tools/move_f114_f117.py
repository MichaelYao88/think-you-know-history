#!/usr/bin/env python3
"""Move F114-F117 to the receipts Filler section, leaving F118 as the opener."""
import re
from pathlib import Path

p = Path(__file__).resolve().parent.parent / "manuscript" / "07-receipts.md"
s = p.read_text(encoding="utf-8")

def block(s, code, level=3):
    pat = re.compile(rf"(?ms)^{'#'*level} [^\n]*\n<!-- code: {code} -->\n.*?(?=^#{{1,{level}}} |\Z)")
    m = pat.search(s)
    if not m:
        raise SystemExit(f"MISS {code}")
    assert f"<!-- code: {code} -->" in m.group(0)[:300], f"WRONG START {code}"
    return m

blocks = []
for code in ["F114", "F115", "F116", "F117"]:
    m = block(s, code)
    blocks.append(m.group(0).strip())
    s = s[:m.start()] + s[m.end():]

anchor = "## Filler\n\n"
if anchor not in s:
    raise SystemExit("MISS Filler section")
s = s.replace(anchor, anchor + "\n\n".join(blocks) + "\n\n", 1)
p.write_text(s, encoding="utf-8")
print("F114-F117 moved to Filler")
