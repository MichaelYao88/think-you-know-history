#!/usr/bin/env python3
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MS = ROOT / "manuscript"

# ---------- new fact F198 ----------
p = MS / "08-unplaced.md"
s = p.read_text(encoding="utf-8").rstrip()
fact = """### S24. Why does the fork have four tines? Not three or five?
<!-- code: F198 -->

Most table forks have four tines. Two tines spear; three tines spear and scoop; five are clumsy. Four is the compromise that holds food and still fits in the mouth.

The pasta explanation is the fun one. Long noodles need to be twirled, and a four-tine fork gives you more surface to catch the strands without letting them slip off. As spaghetti became a mass food in the nineteenth century, the four-tine fork became the standard table fork. The history is not a clean patent story — fork designs varied by fashion and food — but pasta is why the four-tine fork feels obvious.

*Receipt: histories of tableware; pasta and fork-design histories.*"""
s += "\n\n" + fact + "\n"
p.write_text(s, encoding="utf-8")
print("F198 added")

# ---------- F192 retitle/body ----------
p = MS / "08-unplaced.md"
s = p.read_text(encoding="utf-8")
s = s.replace(
    '### S22. Europeans used to think a real man used hands, and forks were "gay" and Italian.',
    "### S22. Real men don't use forks",
    1,
)
old = "The insult was about manliness as much as manners: fork users were called effeminate, dainty, and unmanly. The modern word \"gay\" is our label, not theirs; the historical charge was that a man with a fork was not a proper man. The fork won anyway."
new = "The insult was about manliness as much as manners: fork users were called effeminate, dainty, and unmanly. In the slang of the time, forks were \"gay and Italian\" — the modern words are ours, but the sneer was the same. A man with a fork was not a proper man. The fork won anyway."
assert old in s
s = s.replace(old, new, 1)
p.write_text(s, encoding="utf-8")
print("F192 retitled and body updated")

# ---------- BOOK_ORDER / collection / override ----------
p = ROOT / "tools" / "build_site.py"
s = p.read_text(encoding="utf-8")
m = re.search(r"BOOK_ORDER = \[(.*?)\n\]", s, re.S)
order = re.findall(r'"(F\d+)"', m.group(1))
if "F198" in order:
    order.remove("F198")
idx = order.index("F191")
order.insert(idx + 1, "F198")
assert len(order) == len(set(order))
block = "BOOK_ORDER = [\n" + "".join(f'    "{c}",\n' for c in order) + "]"
s = s[:m.start()] + block + s[m.end():]

old = '"F197": "food",   # spaghetti by hand'
new = '"F197": "food",   # spaghetti by hand\n    "F198": "words",  # four-tine fork'
assert old in s
s = s.replace(old, new, 1)

old = '("fork", "The Fork", lambda f: f["code"] in {"F191", "F192", "F197"}),'
new = '("fork", "The Fork", lambda f: f["code"] in {"F191", "F198", "F192", "F197"}),'
assert old in s
s = s.replace(old, new, 1)

p.write_text(s, encoding="utf-8")
print("BOOK_ORDER/collection updated; count", len(order))
