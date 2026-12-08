#!/usr/bin/env python3
"""Add explicit F-code markers to every manuscript fact block.

Codes are assigned in the current reading order, matching facts/ORDER.md.
Once present, codes stay stable when blocks are moved, merged, or retitled.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MS = ROOT / "manuscript"
SOURCES = [
    "01-ch1-2.md", "01b-words.md", "02-ch3-5.md", "03-ch6-7.md",
    "04-ch8-9.md", "04b-filler.md", "07-receipts.md",
    "08-unplaced.md", "09-extras-quarantine.md",
]

n = 0
for fn in SOURCES:
    p = MS / fn
    lines = p.read_text(encoding="utf-8").splitlines()
    has3 = any(l.startswith("### ") for l in lines)
    lvl = 3 if has3 else 2
    out = []
    for line in lines:
        out.append(line)
        m = re.match(r"^(#{1,4})\s+(.*)$", line)
        if m and len(m.group(1)) == lvl:
            n += 1
            out.append(f"<!-- code: F{n:03d} -->")
    p.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(fn, "ok")
print("marked", n)
