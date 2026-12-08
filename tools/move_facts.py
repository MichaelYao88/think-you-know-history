#!/usr/bin/env python3
"""Move facts without changing their F-codes."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MS = ROOT / "manuscript"

def read(fn):
    return (MS / fn).read_text(encoding="utf-8")

def write(fn, s):
    (MS / fn).write_text(s, encoding="utf-8")

def block(s, code, level):
    pat = re.compile(rf"(?ms)^{'#'*level} [^\n]*\n<!-- code: {code} -->\n.*?(?=^{'#'*level} |\Z)")
    m = pat.search(s)
    if not m:
        raise SystemExit(f"MISS block {code}")
    assert f"<!-- code: {code} -->" in m.group(0)[:300], f"WRONG START {code}"
    return m

def cut(s, code, level):
    m = block(s, code, level)
    return s[:m.start()] + s[m.end():], m.group(0).strip()

# ---------- F084 to the back of the stocking book ----------
s = read("04-ch8-9.md")
s, b84 = cut(s, "F084", 2)
write("04-ch8-9.md", s)

f = read("04b-filler.md").rstrip()
f += "\n\n" + b84 + "\n"
write("04b-filler.md", f)
print("F084 moved to filler")

# ---------- receipts moves ----------
s = read("07-receipts.md")
blocks = {}
for code in ["F118", "F119", "F120", "F121", "F130", "F131"]:
    s, blocks[code] = cut(s, code, 3)

# F118 to the front of Part I
part1 = "## Part I - Empire and the Ledger"
assert part1 in s
s = s.replace(part1, part1 + "\n\n" + blocks["F118"] + "\n", 1)

# the rest to a Filler section at the end
filler_order = ["F119", "F120", "F121", "F130", "F131"]
s = s.rstrip() + "\n\n## Filler\n\n" + "\n\n".join(blocks[c] for c in filler_order) + "\n"
write("07-receipts.md", s)
print("receipts moves done")
