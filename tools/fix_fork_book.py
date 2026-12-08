#!/usr/bin/env python3
import re
from pathlib import Path

p = Path("tools/build_site.py")
s = p.read_text(encoding="utf-8")

# Replace theme overrides
m = re.search(r"THEME_OVERRIDES = \{.*?\n\}", s, re.S)
assert m
new_overrides = '''THEME_OVERRIDES = {
    "F007": "money",  # AAirpass story
    "F186": "system", # China poverty comparison
    "F187": "ancient",# deep human history
    "F188": "body",   # happiness/parenthood
    "F189": "money",  # wealth inequality
    "F190": "money",  # wealth growth
    "F191": "words",  # forks invented in China
    "F192": "words",  # fork manners
    "F193": "ancient",# wool dog
    "F194": "ancient",# farming wheat
    "F195": "ancient",# founder crops
    "F197": "food",   # spaghetti by hand
}'''
s = s[:m.start()] + new_overrides + s[m.end():]

# BOOK_ORDER: fork corpus at very front, wool dog after F195
m = re.search(r"BOOK_ORDER = \[(.*?)\n\]", s, re.S)
order = re.findall(r'"(F\d+)"', m.group(1))
for c in ["F191", "F192", "F197", "F193"]:
    if c in order:
        order.remove(c)
order = ["F191", "F192", "F197"] + order
idx = order.index("F195")
order.insert(idx + 1, "F193")
assert len(order) == len(set(order))
block = "BOOK_ORDER = [\n" + "".join(f'    "{c}",\n' for c in order) + "]"
s = s[:m.start()] + block + s[m.end():]

# fork collection
old = '("food-origins", "Food Origins", lambda f: any(k in f["title"].lower() for k in ["fortune cookie", "orange chicken", "mongolian beef", "hamburger", "tea", "coffee", "hawaiian pizza"])),'
new = '("food-origins", "Food Origins", lambda f: any(k in f["title"].lower() for k in ["fortune cookie", "orange chicken", "mongolian beef", "hamburger", "tea", "coffee", "hawaiian pizza"])),\n        ("fork", "The Fork", lambda f: f["code"] in {"F191", "F192", "F197"}),'
assert old in s
s = s.replace(old, new, 1)

p.write_text(s, encoding="utf-8")
print("overrides/order/collection updated; book count", len(order))
