#!/usr/bin/env python3
from pathlib import Path

# F080: add USD conversions
p = Path("manuscript/04-ch8-9.md")
s = p.read_text(encoding="utf-8")
old = "The average Australian adult loses about A$1,635 a year to gambling. The runner-up is Hong Kong, at about A$1,284; Singapore is third at about A$1,180."
new = "The average Australian adult loses about A$1,635 (US$1,078) a year to gambling. The runner-up is Hong Kong, at about A$1,284 (US$846); Singapore is third at about A$1,180 (US$778)."
assert old in s
s = s.replace(old, new, 1)
s = s.replace(
    "*Receipt: H2 Gambling Capital; national gambling statistics; Australian Gambling Research Centre; Australia Institute, 2026; Grattan Institute, 2024.*",
    "*Receipt: H2 Gambling Capital; national gambling statistics; Australian Gambling Research Centre; Australia Institute, 2026; Grattan Institute, 2024; AUD/USD conversion, 7 Dec 2026.*",
    1,
)
p.write_text(s, encoding="utf-8")
print("F080 USD added")

# BOOK_ORDER: move F158 to third, after F159
p = Path("tools/build_site.py")
s = p.read_text(encoding="utf-8")
old = '    "F080",\n    "F159",\n    "F007",'
new = '    "F080",\n    "F159",\n    "F158",\n    "F007",'
assert old in s
s = s.replace(old, new, 1)
old2 = '    "F158",\n    "F162",'
new2 = '    "F162",'
assert old2 in s
s = s.replace(old2, new2, 1)
p.write_text(s, encoding="utf-8")
print("F158 moved to third")
