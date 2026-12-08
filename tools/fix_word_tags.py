#!/usr/bin/env python3
from pathlib import Path
p = Path("tools/build_site.py")
s = p.read_text(encoding="utf-8")
old = '''    "F174": ["filler"],  # disputed appendix
    "F175": ["filler"],  # disputed appendix
}'''
new = '''    "F174": ["filler"],  # disputed appendix
    "F175": ["filler"],  # disputed appendix
    "F177": ["words"], "F178": ["words"], "F179": ["words"],
    "F180": ["words"], "F181": ["words"], "F182": ["words"],
    "F183": ["words"], "F184": ["words"], "F185": ["words"],
}'''
assert old in s
s = s.replace(old, new, 1)
p.write_text(s, encoding="utf-8")
print("added words tags")
