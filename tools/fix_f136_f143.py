#!/usr/bin/env python3
from pathlib import Path
p = Path("manuscript/07-receipts.md")
s = p.read_text(encoding="utf-8")

old1 = 'He called it "a war of conquest, in the interest of an institution" — slavery — and later wrote'
new1 = 'He wrote that it was "one of conquest, in the interest of an institution" — slavery — and later wrote'
assert old1 in s
s = s.replace(old1, new1, 1)

old2 = 'The quiet part was said out loud in a 1931 letter. Paul Popenoe, a social hygienist, wrote to the American Social Hygiene Association asking whether'
new2 = 'The quiet part was said out loud in a 1931 letter. Paul Popenoe — a social hygienist who used the title "Dr." — wrote to the American Social Hygiene Association asking whether'
assert old2 in s
s = s.replace(old2, new2, 1)

p.write_text(s, encoding="utf-8")
print("fixed")
