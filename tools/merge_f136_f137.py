#!/usr/bin/env python3
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MS = ROOT / "manuscript"

p = MS / "07-receipts.md"
s = p.read_text(encoding="utf-8")

# Replace F136 with merged fact
pattern = re.compile(r"(?ms)^### R\d+\. Grant on the Mexican War\n<!-- code: F136 -->\n.*?(?=^#{1,3} |\Z)")
m = pattern.search(s)
assert m
merged = """### R23. Grant and Lincoln on the Mexican War
<!-- code: F136 -->

Ulysses S. Grant, who fought in it, called the Mexican-American War "one of the most unjust ever waged by a stronger against a weaker nation." Abraham Lincoln, then a young congressman, attacked it from the floor of the House.

Grant served under Zachary Taylor at Palo Alto and Resaca de la Palma, and later under Winfield Scott in the march to Mexico City. He was "bitterly opposed" to the annexation of Texas. He called the war "one of conquest, in the interest of an institution" — slavery — and later wrote that "the Southern rebellion was largely the outgrowth of the Mexican war." He saw it as a training ground for the Civil War and a land grab for slave territory.

Lincoln's challenge was procedural and pointed. In 1847 he introduced the "Spot Resolutions," demanding that President Polk name the exact spot where American blood had been shed on American soil. Polk had claimed Mexico attacked US troops on US soil; the US had moved troops into contested territory. The nickname was "Spotty Lincoln," and his opposition cost him politically at the time.

The question was about geography, but the answer was about slavery.

*Receipt: Grant, Personal Memoirs; Congressional Globe, 1847.*"""
s = s[:m.start()] + merged + "\n\n" + s[m.end():]

# Remove F137 block
pattern2 = re.compile(r"(?ms)^### R\d+\. Lincoln's \"Spot Resolutions\"\n<!-- code: F137 -->\n.*?(?=^#{1,3} |\Z)")
m2 = pattern2.search(s)
assert m2
s = s[:m2.start()] + s[m2.end():]
p.write_text(s, encoding="utf-8")
print("F136/F137 merged")

# Redirects
p = ROOT / "tools" / "build_site.py"
s = p.read_text(encoding="utf-8")
old = '    "F135-eisenhower-thought-the-bomb-was-unnecessary": "F071-did-the-atomic-bombs-end-the-war",'
new = '    "F135-eisenhower-thought-the-bomb-was-unnecessary": "F071-did-the-atomic-bombs-end-the-war",\n    "F136-grant-on-the-mexican-war": "F136-grant-and-lincoln-on-the-mexican-war",\n    "F137-lincoln-s-spot-resolutions": "F136-grant-and-lincoln-on-the-mexican-war",'
assert old in s
s = s.replace(old, new, 1)

# BOOK_ORDER: move merged F136 after F157
m3 = re.search(r"BOOK_ORDER = \[(.*?)\n\]", s, re.S)
order = re.findall(r'"(F\d+)"', m3.group(1))
for c in ["F136", "F137"]:
    if c in order:
        order.remove(c)
idx = order.index("F157")
order.insert(idx + 1, "F136")
assert len(order) == len(set(order))
block = "BOOK_ORDER = [\n" + "".join(f'    "{c}",\n' for c in order) + "]"
s = s[:m3.start()] + block + s[m3.end():]
p.write_text(s, encoding="utf-8")
print("BOOK_ORDER updated; count", len(order))
