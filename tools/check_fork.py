#!/usr/bin/env python3
import re
from pathlib import Path
for c in ["F191", "F192", "F193", "F194", "F195", "F197"]:
    p = next(Path("facts").glob(c + "-*.md"))
    s = p.read_text(encoding="utf-8")
    t = re.search(r"^title: (.*)$", s, re.M).group(1)
    th = re.search(r"^theme: (.*)$", s, re.M).group(1)
    tags = re.search(r"^tags:\n((?:- .*\n)+)", s, re.M).group(1).replace("\n", " ")
    print(c, "|", th, "|", tags, "|", t)
print("fork page", Path("docs/collections/fork.html").exists())
print("image", Path("docs/assets/images/naples-spaghetti.jpg").exists())
h = Path("docs/final-book.html").read_text(encoding="utf-8")
print("book facts", h.count('class="book-fact'))
