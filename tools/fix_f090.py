#!/usr/bin/env python3
import re
from pathlib import Path
p = next(Path("facts").glob("F090-*.md"))
s = p.read_text(encoding="utf-8")
s2 = re.sub(r"\s*[-\u2013\u2014]\s*and the 15x figure is not what the data says\.", ".", s)
if s2 == s:
    print("no change")
else:
    p.write_text(s2, encoding="utf-8")
    print("updated")
p2 = Path("manuscript/04-ch8-9.md")
s3 = p2.read_text(encoding="utf-8")
s4 = re.sub(r"\s*[-\u2013\u2014]\s*and the 15x figure is not what the data says\.", ".", s3)
if s4 != s3:
    p2.write_text(s4, encoding="utf-8")
    print("manuscript updated")
