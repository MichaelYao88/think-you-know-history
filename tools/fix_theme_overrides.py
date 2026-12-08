#!/usr/bin/env python3
from pathlib import Path
p = Path("tools/build_site.py")
s = p.read_text(encoding="utf-8")
old = '''THEME_OVERRIDES = {
    "F007": "money",  # AAirpass story is about money, not food/words
    "F188": "body",   # happiness/parenthood
    "F189": "money",  # wealth inequality
    "F190": "money",  # wealth growth
}'''
new = '''THEME_OVERRIDES = {
    "F007": "money",  # AAirpass story is about money, not food/words
    "F188": "system", # China poverty comparison
    "F189": "body",   # happiness/parenthood
    "F190": "money",  # wealth inequality
    "F191": "money",  # wealth growth
}'''
assert old in s
s = s.replace(old, new, 1)
p.write_text(s, encoding="utf-8")
print("theme overrides fixed")
