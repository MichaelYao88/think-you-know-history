#!/usr/bin/env python3
import re
from pathlib import Path

MS = Path("manuscript")
FILES = [
    "01-ch1-2.md", "01b-words.md", "02-ch3-5.md", "03-ch6-7.md",
    "04-ch8-9.md", "04b-filler.md", "07-receipts.md",
    "08-unplaced.md", "09-extras-quarantine.md",
]

def block(text, code):
    level = 3 if any(l.startswith("### ") for l in text.splitlines()) else 2
    pat = re.compile(rf"(?ms)^{'#'*level} [^\n]*\n<!-- code: {code} -->\n.*?(?=^#{{1,{level}}} |\Z)")
    return pat.search(text)

def edit(code, fn_edit):
    for fn in FILES:
        p = MS / fn
        s = p.read_text(encoding="utf-8")
        m = block(s, code)
        if not m:
            continue
        b = m.group(0)
        b2 = fn_edit(b)
        if b2 == b:
            continue
        p.write_text(s[:m.start()] + b2 + s[m.end():], encoding="utf-8")
        return True
    return False

def f004(b):
    b = b.replace(
        "## Mansa Musa, king of Mali, drew his wealth from gold, salt, and the trade routes between them",
        "## Mansa Musa's wealth came from gold, salt, and the trade routes between them",
        1,
    )
    b = b.replace(
        "Musa also owned gold directly",
        "Mansa Musa, the king of Mali, also owned gold directly",
        1,
    )
    return b

def f146(b):
    b = re.sub(r"\s*[—–-]\s*the stern, bearded figure\s*[—–-]\s*", " ", b)
    return b

def f154(b):
    return b.replace(
        "after a campaign by the Knights of Columbus.",
        "after a campaign by the Knights of Columbus (a Catholic fraternal-benefit society).",
        1,
    )

print("F004", edit("F004", f004))
print("F146", edit("F146", f146))
print("F154", edit("F154", f154))
