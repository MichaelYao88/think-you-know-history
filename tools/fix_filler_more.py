#!/usr/bin/env python3
from pathlib import Path
p = Path("tools/build_site.py")
s = p.read_text(encoding="utf-8")

old = '''    "F026", "F030", "F054", "F057", "F060", "F062",
    "F084", "F114", "F115", "F116", "F117",'''
new = '''    "F026", "F030", "F044", "F054", "F057", "F060", "F062",
    "F084", "F112", "F114", "F115", "F116", "F117",'''
assert old in s
s = s.replace(old, new, 1)

old2 = '''    "F145", "F165", "F166", "F171", "F172",'''
new2 = '''    "F145", "F165", "F166", "F171", "F172", "F173",'''
assert old2 in s
s = s.replace(old2, new2, 1)

p.write_text(s, encoding="utf-8")
print("updated filler codes")
