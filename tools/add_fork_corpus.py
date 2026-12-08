#!/usr/bin/env python3
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MS = ROOT / "manuscript"

facts = """### S21. Forks were invented in China.
<!-- code: F191 -->

Forks are older than the table. The earliest known forks come from China, from the Qijia culture around 2400–1900 BCE. They were cooking and serving tools — used to lift meat out of a pot — not personal table forks. Chopsticks were the eating implements; the fork stayed in the kitchen.

The table fork has a different lineage. It appears in the Byzantine Empire, spread to Italy in the Middle Ages, and reached England in the seventeenth century. So the Chinese invented the fork, but not the fork you eat with.

*Receipt: Chinese archaeological finds; Byzantine and medieval table-fork histories.*

### S22. Europeans used to think a real man used hands, and forks were "gay" and Italian.
<!-- code: F192 -->

Forks reached Italy through Byzantium in the Middle Ages, and by the sixteenth century Italian elites used them at table. English travelers found the custom absurd. A fork was a foreign, Italian affectation; a real man used his hands.

Thomas Coryat brought a fork home from Italy in 1608 and was mocked for it. His nickname was "Furcifer" — fork-bearer. The insult was about manliness as much as manners: fork users were called effeminate, dainty, and unmanly. The modern word "gay" is our label, not theirs; the historical charge was that a man with a fork was not a proper man. The fork won anyway.

*Receipt: Thomas Coryat, Coryat's Crudities, 1611; histories of table manners.*

### S23. Italians used to eat spaghetti with their hands
<!-- code: F193 -->

Spaghetti was street food in Naples, and street food was eaten with hands. Children would tip their heads back and lower the noodles in. The photograph shows two boys doing exactly that, barefoot on a Naples street around 1900.

Forks existed in Italy for centuries, but they were not universal, and the poor did not use them. The image is a late survival of an older habit, not proof that no Italian ever used a fork.

![Two boys eating spaghetti with their hands, Naples, c. 1900](../assets/images/naples-spaghetti.jpg)

*Two boys eating spaghetti, Naples, c. 1900. Library of Congress, public domain. Receipt: Bain News Service; Library of Congress.*"""

p = MS / "08-unplaced.md"
s = p.read_text(encoding="utf-8").rstrip()
s += "\n\n" + facts + "\n"
p.write_text(s, encoding="utf-8")
print("F191-F193 added")

# ---------- BOOK_ORDER: fork corpus at very front ----------
p = ROOT / "tools" / "build_site.py"
s = p.read_text(encoding="utf-8")
m = re.search(r"BOOK_ORDER = \[(.*?)\n\]", s, re.S)
order = re.findall(r'"(F\d+)"', m.group(1))
for c in ["F191", "F192", "F193"]:
    if c in order:
        order.remove(c)
order = ["F191", "F192", "F193"] + order
assert len(order) == len(set(order))
block = "BOOK_ORDER = [\n" + "".join(f'    "{c}",\n' for c in order) + "]"
s = s[:m.start()] + block + s[m.end():]

# theme overrides
old = '"F190": "money",  # wealth growth'
new = '"F190": "money",  # wealth growth\n    "F191": "words",  # fork history\n    "F192": "words",  # fork manners\n    "F193": "food",   # spaghetti by hand'
assert old in s
s = s.replace(old, new, 1)

# fork collection
old = '("food-origins", "Food Origins", lambda f: any(k in f["title"].lower() for k in ["fortune cookie", "orange chicken", "mongolian beef", "hamburger", "tea", "coffee", "hawaiian pizza"])),'
new = '("food-origins", "Food Origins", lambda f: any(k in f["title"].lower() for k in ["fortune cookie", "orange chicken", "mongolian beef", "hamburger", "tea", "coffee", "hawaiian pizza"])),\n        ("fork", "The Fork", lambda f: f["code"] in {"F191", "F192", "F193"}),'
assert old in s
s = s.replace(old, new, 1)
p.write_text(s, encoding="utf-8")
print("BOOK_ORDER and fork collection updated; count", len(order))
