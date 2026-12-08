#!/usr/bin/env python3
import re
from pathlib import Path
h = Path("docs/index.html").read_text(encoding="utf-8")
linked = set(re.findall(r'href="facts/(F\d+)-', h))
allcodes = {p.name.split("-")[0] for p in Path("facts").glob("F*.md")}
missing = sorted(allcodes - linked)
print("all", len(allcodes), "linked", len(linked), "missing", len(missing))
print(" ".join(missing))
