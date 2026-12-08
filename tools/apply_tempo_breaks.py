#!/usr/bin/env python3
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
p = ROOT / "tools" / "build_site.py"
s = p.read_text(encoding="utf-8")

m = re.search(r"BOOK_ORDER = \[(.*?)\n\]", s, re.S)
assert m
order = re.findall(r'"(F\d+)"', m.group(1))

weak = {"F029", "F032", "F048"}
word_breaks = {
    "F024", "F025", "F027", "F028", "F031", "F033", "F034", "F035",
    "F039", "F178", "F179", "F180", "F181", "F182", "F183", "F185",
}
order = [c for c in order if c not in weak and c not in word_breaks]

inserts = {
    "F006": ["F033", "F031"],
    "F053": ["F027", "F028"],
    "F023": ["F024", "F025"],
    "F170": ["F034", "F035"],
    "F070": ["F039", "F178"],
    "F161": ["F179", "F180"],
    "F137": ["F181", "F182"],
    "F146": ["F183", "F185"],
}
new_order = []
for c in order:
    new_order.append(c)
    if c in inserts:
        new_order.extend(inserts[c])

assert len(new_order) == len(set(new_order))
assert set(new_order) == set(order) | word_breaks
print("new order", len(new_order), "facts;", len(word_breaks), "word breaks;", len(weak), "weak facts removed")

block = "BOOK_ORDER = [\n" + "".join(f'    "{c}",\n' for c in new_order) + "]"
s = s[:m.start()] + block + s[m.end():]

# Add weak facts to filler codes
old = '    "F026", "F030", "F036", "F044", "F054", "F057", "F060", "F062", "F074", "F075", "F077",'
new = '    "F026", "F029", "F030", "F032", "F036", "F044", "F048", "F054", "F057", "F060", "F062", "F074", "F075", "F077",'
assert old in s
s = s.replace(old, new, 1)
p.write_text(s, encoding="utf-8")
print("BOOK_ORDER rewritten; weak facts added to filler")

# ---------- F058 / F059 titles ----------
p = ROOT / "manuscript" / "03-ch6-7.md"
s = p.read_text(encoding="utf-8")
s = s.replace(
    "## Sherlock never said 'Elementary, my dear Watson'",
    "## Elementary",
    1,
)
s = s.replace(
    '## "Beam me up, Scotty" was never said',
    "## Beam Me Up Scotty",
    1,
)
p.write_text(s, encoding="utf-8")
print("F058/F059 retitled")

# ---------- F169 expansion ----------
p = ROOT / "manuscript" / "09-extras-quarantine.md"
s = p.read_text(encoding="utf-8")
anchor = "There was no single catastrophic fire. Its decline was gradual: budget cuts, neglect, the loss of royal patronage, and repeated damage over centuries."
addition = anchor + """

The Mouseion was a royal institution, paid for by the Ptolemies. The budget cuts were real: as the dynasty weakened, the royal stipend that paid the scholars and bought scrolls shrank. In 145 BCE, Ptolemy VIII purged Alexandria's intellectual elite, and many scholars left. Under Roman rule, the Mouseion became a public institution with less patronage; acquisitions slowed and the collection was no longer maintained at the same scale. The decline was administrative before it was physical."""
assert anchor in s
s = s.replace(anchor, addition, 1)
p.write_text(s, encoding="utf-8")
print("F169 expanded")
