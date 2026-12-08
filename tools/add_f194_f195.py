#!/usr/bin/env python3
import re
from pathlib import Path

MS = Path("manuscript")

F194 = """## Farming wheat made life harder for the average person
<!-- code: F194 -->

Farming fed more people, but it often made individual lives worse. Hunter-gatherers ate a wider range of plants and animals; early farmers depended on a few cereals. A wheat-heavy diet was lower in protein and micronutrients than the foraged mix, and it was vulnerable to weather, pests, and storage losses. When the harvest failed, there was no wild fallback.

The evidence shows up in bones and teeth: early farmers were often shorter, had more dental decay and anemia, and carried more infections than hunter-gatherers in the same regions. Crowded villages and stored grain helped diseases and rats. Farming won because it produced more calories per acre and supported larger populations, not because it made each person healthier.

The shift was not uniformly worse everywhere, but the average early farmer often paid for the population boom with a worse diet and a new fear of famine.

*Receipt: paleopathology and Neolithic health studies; Jared Diamond's "worst mistake" argument and its critics.*"""

F195 = """## Eight crops built Western farming — and cannabis was domesticated earlier
<!-- code: F195 -->

Neolithic farming in the Fertile Crescent rested on eight founder crops: emmer wheat, einkorn wheat, barley, lentil, pea, chickpea, bitter vetch, and flax. Three cereals supplied storable calories; four legumes supplied protein; flax supplied oil and fiber. The package spread with farmers into Europe and became the foundation of Western agriculture. It was not the whole diet, but it was the core.

Cannabis was probably domesticated earlier, in East Asia around 12,000 years ago. Genetic work suggests early farmers selected it for fiber, oil-rich seeds, and medicine; the drug type came later. It was a multipurpose plant — rope, cloth, food, oil, and resin — which is why it spread so widely. The date and homeland are model-based estimates with wide margins, not a single archaeological find.

*Receipt: Zohary and Hopf on the founder crops; Ren et al., Science Advances, 2021, on Cannabis sativa.*"""

# Insert after the F187 block in 01-ch1-2.md.
p = MS / "01-ch1-2.md"
s = p.read_text(encoding="utf-8")
m = re.search(r"(?ms)^## Humans have been around for 200,000 years.*?(?=^## |\Z)", s)
assert m, "F187 block not found"
s = s[:m.end()] + "\n\n" + F194 + "\n\n" + F195 + "\n" + s[m.end():]
p.write_text(s, encoding="utf-8")

# Add to BOOK_ORDER after the effective F187 (the one following F040).
p = Path("tools/build_site.py")
s = p.read_text(encoding="utf-8")
old = '    "F040",\n    "F187",'
new = '    "F040",\n    "F187",\n    "F194",\n    "F195",'
assert old in s
s = s.replace(old, new, 1)
p.write_text(s, encoding="utf-8")
print("added F194 and F195")
