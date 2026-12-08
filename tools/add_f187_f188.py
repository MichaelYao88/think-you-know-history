#!/usr/bin/env python3
import re
from pathlib import Path

MS = Path("manuscript")

F187 = """## Humans have been around for 200,000 years, but history is only a few thousand
<!-- code: F187 -->

Modern humans emerged in Africa roughly 200,000 years ago; recent estimates push it closer to 300,000. Writing appears around 3200 BCE in Mesopotamia, so recorded history covers only the last 5,000 years or so.

That means more than 95% of human existence is prehistory: people hunted, gathered, migrated, built, and told stories without leaving written records. They left tools, bones, cave art, and DNA, but no names, dates, or documents. The first written records are mostly inventories and receipts, not histories.

*Receipt: fossil and genetic evidence for Homo sapiens; early Mesopotamian writing.*"""

F188 = """## Indigenous Americans got wool from a dog, not a sheep
<!-- code: F188 -->

Sheep are Eurasian animals. They came to the Americas with Europeans, so pre-Columbian peoples had no sheep's wool. In the Pacific Northwest, the Coast Salish bred a small, white, woolly dog — the Coast Salish wool dog — and spun its hair with plant fibers into blankets. The dogs were kept apart to keep the breed pure.

European settlement and sheep farming pushed the dog to extinction by the early twentieth century. A few pelts and oral histories are what remain.

*Receipt: Coast Salish wool dog studies, including the 2023 Science paper; Smithsonian; Coast Salish oral history.*"""

# --- insert F187 after F008 in 01-ch1-2.md ---
p = MS / "01-ch1-2.md"
s = p.read_text(encoding="utf-8")
m = re.search(r"(?ms)^## Ancient Egypt had archaeologists\..*?(?=^## |\Z)", s)
assert m, "F008 block not found"
s = s[:m.end()] + "\n\n" + F187 + "\n" + s[m.end():]
p.write_text(s, encoding="utf-8")

# --- insert F188 before Chapter 5 in 02-ch3-5.md ---
p = MS / "02-ch3-5.md"
s = p.read_text(encoding="utf-8")
heading = "# Chapter 5 — The Movies Lied"
assert heading in s
s = s.replace(heading, F188 + "\n\n" + heading, 1)
p.write_text(s, encoding="utf-8")

# --- add to BOOK_ORDER ---
p = Path("tools/build_site.py")
s = p.read_text(encoding="utf-8")
s = s.replace('    "F008",\n', '    "F008",\n    "F187",\n', 1)
s = s.replace('    "F055",\n', '    "F055",\n    "F188",\n', 1)
p.write_text(s, encoding="utf-8")
print("added F187 and F188")
