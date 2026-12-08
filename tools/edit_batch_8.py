#!/usr/bin/env python3
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MS = ROOT / "manuscript"

# ---------- F187 ----------
p = MS / "01-ch1-2.md"
s = p.read_text(encoding="utf-8")
s = s.replace(
    "## Humans have been around for 200,000 years, but history is only a few thousand",
    "## Recorded history is tiny",
    1,
)
old = """Modern humans emerged in Africa roughly 200,000 years ago; recent estimates push it closer to 300,000. Writing appears around 3200 BCE in Mesopotamia, so recorded history covers only the last 5,000 years or so.

That means more than 95% of human existence is prehistory: people hunted, gathered, migrated, built, and told stories without leaving written records. They left tools, bones, cave art, and DNA, but no names, dates, or documents. The first written records are mostly inventories and receipts, not histories."""
new = """Modern humans emerged in Africa roughly 200,000 years ago; recent estimates push it closer to 300,000. Writing appears around 3200 BCE in Mesopotamia, so recorded history covers only the last 5,000 years or so — about 2% of the time our species has existed.

The other 98% is prehistory: people hunted, gathered, migrated, built monuments, and told stories without leaving written records. They left tools, bones, cave art, and DNA, but no names, dates, or documents. The first written records are mostly inventories and receipts, not histories. Recorded history is not the whole human story; it is a recent, partial transcript."""
assert old in s
s = s.replace(old, new, 1)
p.write_text(s, encoding="utf-8")
print("F187 expanded")

# ---------- F194 ----------
p = MS / "02-ch3-5.md"
s = p.read_text(encoding="utf-8")
old = """Farming fed more people, but it often made individual lives worse. Hunter-gatherers ate a wider range of plants and animals; early farmers depended on a few cereals. A wheat-heavy diet was lower in protein and micronutrients than the foraged mix, and it was vulnerable to weather, pests, and storage losses. When the harvest failed, there was no wild fallback."""
new = """Farming fed more people, but it often made individual lives worse. Hunter-gatherers ate a wider range of plants and animals; early farmers depended on a few cereals. A wheat-heavy diet was lower in protein and micronutrients than the foraged mix, and it was vulnerable to weather, pests, and storage losses. When the harvest failed, there was no wild fallback.

Hunter-gatherers were not immune to hunger, but their risk was spread across dozens of food sources. If one plant failed, they could switch to another; if a region failed, they could move; if a family was short, sharing networks could carry it. Farmers had one harvest, one store, and one tax collector. A bad year for wheat was a bad year for everything."""
assert old in s
s = s.replace(old, new, 1)
p.write_text(s, encoding="utf-8")
print("F194 expanded")

# ---------- F195 ----------
p = MS / "02-ch3-5.md"
s = p.read_text(encoding="utf-8")
old = """Neolithic farming in the Fertile Crescent rested on eight founder crops: emmer wheat, einkorn wheat, barley, lentil, pea, chickpea, bitter vetch, and flax. Three cereals supplied storable calories; four legumes supplied protein; flax supplied oil and fiber. The package spread with farmers into Europe and became the foundation of Western agriculture. It was not the whole diet, but it was the core."""
new = """The core package came from the Fertile Crescent — the Levant, Anatolia, and the Zagros foothills — between about 9500 and 8000 BCE. Neolithic farmers there domesticated eight founder crops: emmer wheat, einkorn wheat, barley, lentil, pea, chickpea, bitter vetch, and flax. Three cereals supplied storable calories; four legumes supplied protein; flax supplied oil and fiber. The package spread with farmers into Europe by about 7000–5000 BCE and became the foundation of Western agriculture. It was not the whole diet, but it was the core.

Cannabis was probably domesticated earlier, in East Asia around 12,000 years ago. Genetic work suggests early farmers selected it for fiber, oil-rich seeds, and medicine; the drug type came later. It was a multipurpose plant — rope, cloth, food, oil, and resin — which is why it spread so widely. The date and homeland are model-based estimates with wide margins, not a single archaeological find."""
assert old in s
# The original already has a cannabis paragraph after this; remove the duplicate old one first.
old_cannabis = """

Cannabis was probably domesticated earlier, in East Asia around 12,000 years ago. Genetic work suggests early farmers selected it for fiber, oil-rich seeds, and medicine; the drug type came later. It was a multipurpose plant — rope, cloth, food, oil, and resin — which is why it spread so widely. The date and homeland are model-based estimates with wide margins, not a single archaeological find."""
if old_cannabis in s:
    s = s.replace(old_cannabis, "", 1)
s = s.replace(old, new, 1)
p.write_text(s, encoding="utf-8")
print("F195 expanded")

# ---------- BOOK_ORDER: F162/F163 to back ----------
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
