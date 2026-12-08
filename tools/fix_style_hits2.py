#!/usr/bin/env python3
from pathlib import Path
edits = {
    "04-ch8-9.md": [
        ("Why the US? Several factors, and they are hard to separate:",
         "Several factors help explain the US lead, and they are hard to separate:"),
    ],
    "08-unplaced.md": [
        ("Why? Several mechanisms, and they overlap:",
         "Several mechanisms help explain the pattern, and they overlap:"),
    ],
}
for fn, pairs in edits.items():
    p = Path("manuscript") / fn
    s = p.read_text(encoding="utf-8")
    for old, new in pairs:
        if old not in s:
            raise SystemExit(f"MISS in {fn}: {old}")
        s = s.replace(old, new, 1)
    p.write_text(s, encoding="utf-8")
    print(fn, "updated")
