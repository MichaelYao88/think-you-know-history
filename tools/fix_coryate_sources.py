#!/usr/bin/env python3
import re
from pathlib import Path

p = Path("manuscript/08-unplaced.md")
s = p.read_text(encoding="utf-8")

def block(text, code):
    level = 3 if any(l.startswith("### ") for l in text.splitlines()) else 2
    pat = re.compile(rf"(?ms)^{'#'*level} [^\n]*\n<!-- code: {code} -->\n.*?(?=^#{{1,{level}}} |\Z)")
    return pat.search(text)

def edit_block(code, fn):
    global s
    m = block(s, code)
    if not m:
        raise SystemExit(f"MISS {code}")
    b = m.group(0)
    b2 = fn(b)
    s = s[:m.start()] + b2 + s[m.end():]

def f191(b):
    b = re.sub(r";\s*Thomas Coryate,\s*Coryats Crudities \(1611\)\.", ".", b)
    return b

def f198(b):
    b = re.sub(r";\s*Coryate's Crudities\s*\(1611\)", "", b)
    return b

edit_block("F191", f191)
edit_block("F198", f198)
p.write_text(s, encoding="utf-8")
print("source lines cleaned")
