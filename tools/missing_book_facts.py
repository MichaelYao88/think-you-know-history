#!/usr/bin/env python3
import re
from pathlib import Path
s = Path("tools/build_site.py").read_text(encoding="utf-8")
m = re.search(r"BOOK_ORDER = \[(.*?)\]", s, re.S)
order = re.findall(r'"(F\d+)"', m.group(1))
have = set(order)
missing = []
for p in sorted(Path("facts").glob("F*.md")):
    code = p.name.split("-")[0]
    text = p.read_text(encoding="utf-8")
    if code in have:
        continue
    tags = re.search(r"^tags:\n((?:- .*\n)+)", text, re.M)
    tagset = set(re.findall(r"^- (.*)$", tags.group(1), re.M)) if tags else set()
    if "filler" in tagset:
        continue
    title = re.search(r"^title: (.*)$", text, re.M).group(1)
    book = re.search(r"^book: (.*)$", text, re.M).group(1)
    missing.append((code, book, title))
print(len(order), "in order;", len(missing), "non-filler facts missing")
for row in missing:
    print("|".join(row))
