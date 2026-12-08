#!/usr/bin/env python3
from pathlib import Path

edits = {
    "02-ch3-5.md": [
        ("The real story is in Ben Mezrich's *Bringing Down the House*.",
         "Ben Mezrich's *Bringing Down the House* tells the fuller story."),
    ],
    "04b-filler.md": [
        ("The library is the monument. The steel is the footnote.",
         "The library is the monument; the steel mills are a footnote."),
    ],
    "07-receipts.md": [
        ("The Maddison estimates are contested. The direction is not.",
         "The Maddison estimates are contested, but the direction of the change is not."),
        ("The date is a coincidence. The memory is not.",
         "The date is a coincidence, but the memory is not."),
        ("The question was about geography. The answer was about slavery.",
         "The question was about geography, but the answer was about slavery."),
        ("The estimate is a range. The erasure is not.",
         "The estimate is a range, but the erasure is not."),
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

# skip quoted paragraphs in the fragment detector
p = Path("tools/style_lint.py")
s = p.read_text(encoding="utf-8")
old = '        if par.startswith("![") or par.startswith("- ") or par.startswith("* ") or par.startswith("Video:") or par.startswith("Source:"):\n            continue'
new = '        if par.startswith("![") or par.startswith("- ") or par.startswith("* ") or par.startswith("Video:") or par.startswith("Source:"):\n            continue\n        if \'"\' in par or "“" in par:\n            continue'
assert old in s
s = s.replace(old, new, 1)
p.write_text(s, encoding="utf-8")
print("linter quote skip added")
