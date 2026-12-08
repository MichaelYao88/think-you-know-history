#!/usr/bin/env python3
import re
from pathlib import Path

p = Path("manuscript/08-unplaced.md")
s = p.read_text(encoding="utf-8")

# Move the Betsy Ross block (S2) to the back of the spare file.
m = re.search(r"### S2\..*?(?=\n### |\Z)", s, re.S)
if not m:
    print("MISS: S2 block")
else:
    block = m.group(0).strip()
    s = s.replace(m.group(0), "", 1)
    s = s.rstrip() + "\n\n" + block + "\n"

# Retitle the recent-symbol facts.
pairs = [
    ('### S3. "In God We Trust" became the motto in 1956',
     '### S3. "In God We Trust" is pretty recent'),
    ("### S4. The Pledge of Allegiance was written in 1892",
     "### S4. The Pledge of Allegiance is pretty recent"),
    ("### S5. The national anthem is set to a drinking song",
     "### S5. The US national anthem is set to a drinking song"),
]
for old, new in pairs:
    if old not in s:
        print("MISS:", old)
    else:
        s = s.replace(old, new, 1)

p.write_text(s, encoding="utf-8")
print("done")
