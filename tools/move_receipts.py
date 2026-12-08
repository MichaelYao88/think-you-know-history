#!/usr/bin/env python3
"""Move receipts facts to the front/back without changing F-codes."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MS = ROOT / "manuscript"
p = MS / "07-receipts.md"
s = p.read_text(encoding="utf-8")

# Restore the Part III heading if an earlier edit swallowed it.
if "## Part III" not in s:
    s = s.replace(
        "### R17. The Philippine-American War killed about 200,000 civilians",
        "## Part III — War and What It Leaves\n\n### R17. The Philippine-American War killed about 200,000 civilians",
        1,
    )

def block(s, code, level=3):
    # stop at any heading of the same or a higher level, so chapter headings survive
    pat = re.compile(rf"(?ms)^{'#'*level} [^\n]*\n<!-- code: {code} -->\n.*?(?=^#{{1,{level}}} |\Z)")
    m = pat.search(s)
    if not m:
        raise SystemExit(f"MISS block {code}")
    assert f"<!-- code: {code} -->" in m.group(0)[:300], f"WRONG START {code}"
    return m

def cut(s, code, level=3):
    m = block(s, code, level)
    return s[:m.start()] + s[m.end():], m.group(0).strip()

blocks = {}
for code in ["F118", "F119", "F120", "F121", "F130", "F131"]:
    s, blocks[code] = cut(s, code)

# F118 to the front of Part I
part1 = "## Part I — Empire and the Ledger"
if part1 not in s:
    raise SystemExit("MISS Part I heading")
s = s.replace(part1, part1 + "\n\n" + blocks["F118"] + "\n", 1)

# The rest to a Filler section at the end
filler_order = ["F119", "F120", "F121", "F130", "F131"]
s = s.rstrip() + "\n\n## Filler\n\n" + "\n\n".join(blocks[c] for c in filler_order) + "\n"
p.write_text(s, encoding="utf-8")
print("receipts moves done")
