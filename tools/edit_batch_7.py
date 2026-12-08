#!/usr/bin/env python3
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MS = ROOT / "manuscript"

# ---------- F056 / F170 titles ----------
p = MS / "02-ch3-5.md"
s = p.read_text(encoding="utf-8")
s = s.replace(
    "## Argo whitewashed its hero — and the real story is better",
    "## Argo",
    1,
)
p.write_text(s, encoding="utf-8")

p = MS / "09-extras-quarantine.md"
s = p.read_text(encoding="utf-8")
s = s.replace(
    "## The Romans didn't have toilet paper -- they had a public sponge on a stick",
    "## The Romans used a sponge on a stick",
    1,
)
p.write_text(s, encoding="utf-8")
print("F056/F170 retitled")

# ---------- F071: absorb F135 ----------
p = MS / "04-ch8-9.md"
s = p.read_text(encoding="utf-8")
old = "Eisenhower later wrote that Japan was already defeated and the bomb was unnecessary."
new = """Eisenhower later wrote that Japan was already defeated and the bomb was unnecessary. He was Supreme Allied Commander in Europe, not in the Pacific, but he was briefed on the bomb. In *Mandate for Change*, he recalled telling Secretary of War Henry Stimson that Japan was already defeated and that dropping the bomb was unnecessary. His view was moral and military: surrender was inevitable, and the bomb was not needed to force it. Other commanders disagreed, and the debate is still live."""
assert old in s
s = s.replace(old, new, 1)
p.write_text(s, encoding="utf-8")
print("F071 expanded with F135")

# ---------- remove F135 block ----------
p = MS / "07-receipts.md"
s = p.read_text(encoding="utf-8")
pat = re.compile(r"(?ms)^### .*?\n<!-- code: F135 -->\n.*?(?=^#{1,3} |\Z)")
m = pat.search(s)
assert m
s = s[:m.start()] + s[m.end():]
p.write_text(s, encoding="utf-8")
print("F135 block removed")

# ---------- BOOK_ORDER ----------
p = ROOT / "tools" / "build_site.py"
s = p.read_text(encoding="utf-8")
m = re.search(r"BOOK_ORDER = \[(.*?)\n\]", s, re.S)
assert m
order = re.findall(r'"(F\d+)"', m.group(1))
for c in ["F046", "F135"]:
    order.remove(c)
order.remove("F034")
idx = order.index("F001")
order.insert(idx + 1, "F034")
assert len(order) == len(set(order))
block = "BOOK_ORDER = [\n" + "".join(f'    "{c}",\n' for c in order) + "]"
s = s[:m.start()] + block + s[m.end():]

# add F046 to filler
old = '    "F026", "F029", "F030", "F032", "F036", "F044", "F048", "F054", "F057", "F060", "F062", "F067", "F074", "F075", "F077", "F151", "F153", "F164",'
new = '    "F026", "F029", "F030", "F032", "F036", "F044", "F046", "F048", "F054", "F057", "F060", "F062", "F067", "F074", "F075", "F077", "F151", "F153", "F164",'
assert old in s
s = s.replace(old, new, 1)

# add redirect F135 -> F071
old = '    "F128-nixon-make-the-economy-scream": "F127-chile-1973",'
new = '    "F128-nixon-make-the-economy-scream": "F127-chile-1973",\n    "F135-eisenhower-thought-the-bomb-was-unnecessary": "F071-did-the-atomic-bombs-end-the-war",'
assert old in s
s = s.replace(old, new, 1)
p.write_text(s, encoding="utf-8")
print("BOOK_ORDER updated; count", len(order))
