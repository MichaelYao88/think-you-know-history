#!/usr/bin/env python3
import re
from pathlib import Path
h = Path("docs/index.html").read_text(encoding="utf-8")
start = h.index('<h2 id="all">')
section = h[start:]
linked = set(re.findall(r'href="facts/(F\d+)-', section))
allcodes = {p.name.split("-")[0] for p in Path("facts").glob("F*.md")}
missing = sorted(allcodes - linked)
print("all", len(allcodes), "listed in #all", len(linked), "missing", len(missing))
print(" ".join(missing))
# print theme headings and counts
for m in re.finditer(r'<h3>(.*?) <span[^>]*>(\d+)</span></h3>', section):
    print(m.group(1)[:40], m.group(2))
