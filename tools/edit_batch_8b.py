#!/usr/bin/env python3
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MS = ROOT / "manuscript"

p = MS / "01-ch1-2.md"
s = p.read_text(encoding="utf-8")

old = """Farming fed more people, but it often made individual lives worse. Hunter-gatherers ate a wider range of plants and animals; early farmers depended on a few cereals. A wheat-heavy diet was lower in protein and micronutrients than the foraged mix, and it was vulnerable to weather, pests, and storage losses. When the harvest failed, there was no wild fallback."""
new = """Farming fed more people, but it often made individual lives worse. Hunter-gatherers ate a wider range of plants and animals; early farmers depended on a few cereals. A wheat-heavy diet was lower in protein and micronutrients than the foraged mix, and it was vulnerable to weather, pests, and storage losses. When the harvest failed, there was no wild fallback.

Hunter-gatherers were not immune to hunger, but their risk was spread across dozens of food sources. If one plant failed, they could switch to another; if a region failed, they could move; if a family was short, sharing networks could carry it. Farmers had one harvest, one store, and one tax collector. A bad year for wheat was a bad year for everything."""
assert old in s
s = s.replace(old, new, 1)

old2 = """Neolithic farming in the Fertile Crescent rested on eight founder crops: emmer wheat, einkorn wheat, barley, lentil, pea, chickpea, bitter vetch, and flax. Three cereals supplied storable calories; four legumes supplied protein; flax supplied oil and fiber. The package spread with farmers into Europe and became the foundation of Western agriculture. It was not the whole diet, but it was the core."""
new2 = """The core package came from the Fertile Crescent — the Levant, Anatolia, and the Zagros foothills — between about 9500 and 8000 BCE. Neolithic farmers there domesticated eight founder crops: emmer wheat, einkorn wheat, barley, lentil, pea, chickpea, bitter vetch, and flax. Three cereals supplied storable calories; four legumes supplied protein; flax supplied oil and fiber. The package spread with farmers into Europe by about 7000–5000 BCE and became the foundation of Western agriculture. It was not the whole diet, but it was the core."""
assert old2 in s
s = s.replace(old2, new2, 1)
p.write_text(s, encoding="utf-8")
print("F194/F195 updated")

p = ROOT / "tools" / "build_site.py"
s = p.read_text(encoding="utf-8")
m = re.search(r"BOOK_ORDER = \[(.*?)\n\]", s, re.S)
order = re.findall(r'"(F\d+)"', m.group(1))
for c in ["F162", "F163"]:
    order.remove(c)
order = order + ["F162", "F163"]
assert len(order) == len(set(order))
block = "BOOK_ORDER = [\n" + "".join(f'    "{c}",\n' for c in order) + "]"
s = s[:m.start()] + block + s[m.end():]
p.write_text(s, encoding="utf-8")
print("F162/F163 moved to back; count", len(order))
