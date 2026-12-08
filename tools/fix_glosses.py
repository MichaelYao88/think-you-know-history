#!/usr/bin/env python3
import re
from pathlib import Path

MS = Path("manuscript")
FILES = [
    "01-ch1-2.md", "01b-words.md", "02-ch3-5.md", "03-ch6-7.md",
    "04-ch8-9.md", "04b-filler.md", "07-receipts.md",
    "08-unplaced.md", "09-extras-quarantine.md",
]

EDITS = [
    ("F021", "During the Reign of Terror, 1793–94",
     "During the Reign of Terror (the 1793–94 mass-execution phase of the French Revolution)"),
    ("F024", "Hokkien Chinese *kê-tsiap*",
     "Hokkien (a southern Chinese dialect) *kê-tsiap*"),
    ("F146", "The Byzantine *Christ Pantocrator*",
     "The Byzantine *Christ Pantocrator* (\"Ruler of All,\" the stern bearded icon type)"),
    ("F180", "the Taíno *hurakán*",
     "the Taíno (pre-Columbian Caribbean people) *hurakán*"),
    ("F004", "Mansa (king of Mali) Musa's wealth came from",
     "Mansa Musa, king of Mali, drew his wealth from"),
    ("F015", "a Japanese senbei (rice cracker)-style cracker, not a Chinese pastry",
     "a Japanese senbei (rice cracker), not a Chinese pastry"),
]

def block(text, code):
    level = 3 if any(l.startswith("### ") for l in text.splitlines()) else 2
    pat = re.compile(rf"(?ms)^{'#'*level} [^\n]*\n<!-- code: {code} -->\n.*?(?=^#{{1,{level}}} |\Z)")
    return pat.search(text)

missing = []
for code, old, new in EDITS:
    done = False
    for fn in FILES:
        p = MS / fn
        s = p.read_text(encoding="utf-8")
        m = block(s, code)
        if not m:
            continue
        b = m.group(0)
        if old not in b:
            continue
        p.write_text(s[:m.start()] + b.replace(old, new, 1) + s[m.end():], encoding="utf-8")
        done = True
        break
    if not done:
        missing.append((code, old))

print("applied", len(EDITS) - len(missing), "of", len(EDITS))
for c, o in missing:
    print("MISS", c, "::", o)
