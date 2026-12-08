#!/usr/bin/env python3
import re
from collections import Counter
from pathlib import Path
files = ["01-ch1-2.md","01b-words.md","02-ch3-5.md","03-ch6-7.md","04-ch8-9.md","04b-filler.md","07-receipts.md","08-unplaced.md","09-extras-quarantine.md"]
counts = Counter()
where = {}
for fn in files:
    s = Path("manuscript", fn).read_text(encoding="utf-8")
    for m in re.finditer(r"<!-- code: (F\d+) -->", s):
        c = m.group(1)
        counts[c] += 1
        where.setdefault(c, []).append(fn)
dups = {c: n for c, n in counts.items() if n > 1}
print("duplicates", dups)
for c in sorted(dups):
    print(c, where[c])
print("total markers", sum(counts.values()))
