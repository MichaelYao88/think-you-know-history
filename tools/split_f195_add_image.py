#!/usr/bin/env python3
from pathlib import Path

# --- F193 image ---
p = Path("manuscript/02-ch3-5.md")
s = p.read_text(encoding="utf-8")
anchor = "European settlement and sheep farming pushed the dog to extinction by the early twentieth century."
image = """![Coast Salish woolly dog](../assets/images/salish-wool-dog.jpg)

*A Coast Salish woolly dog, detail from Paul Kane's 1856 painting "A Woman Weaving a Blanket." Public domain.*

""" + anchor
assert anchor in s
s = s.replace(anchor, image, 1)
p.write_text(s, encoding="utf-8")

# --- Split F195 into F195 + F201 ---
p = Path("manuscript/01-ch1-2.md")
s = p.read_text(encoding="utf-8")
old_title = "## Eight crops built Western farming - and cannabis was domesticated earlier"
new_title = "## Eight crops built Western farming"
assert old_title in s
s = s.replace(old_title, new_title, 1)

old_cannabis = """Cannabis was probably domesticated earlier, in East Asia around 12,000 years ago. Genetic work suggests early farmers selected it for fiber, oil-rich seeds, and medicine; the drug type came later. It was a multipurpose plant - rope, cloth, food, oil, and resin - which is why it spread so widely. The date and homeland are model-based estimates with wide margins, not a single archaeological find.

*Receipt: Zohary and Hopf on the founder crops; Ren et al., Science Advances, 2021, on Cannabis sativa.*"""
new_receipt = """*Receipt: Zohary and Hopf on the founder crops.*"""
assert old_cannabis in s
s = s.replace(old_cannabis, new_receipt, 1)

F201 = """## Cannabis may be the first plant ever domesticated
<!-- code: F201 -->

The genetic evidence points to East Asia, around 12,000 years ago — before the Fertile Crescent's eight founder crops. A 2021 study in *Science Advances* sequenced 110 cannabis genomes and traced all modern hemp and drug varieties back to a single ancestral gene pool in China. The date is a model estimate with a wide uncertainty range, so "may be" is doing real work.

Archaeology offers scattered support: cord-impressed pottery from South China and Taiwan around 12,000 years ago, cannabis seeds in Japanese pottery around 10,000 years ago, and hemp artifacts in China and Japan from about 7,500 years ago. Nobody has found a single 12,000-year-old domesticated field.

Why cannabis? It was a multipurpose plant: fiber for rope and cloth, oil-rich seeds for food and lamps, and resin for medicine and ritual. Early farmers likely selected tall stalks and strong fiber first; the drug type came later, as people bred for resin. How? Cannabis is wind-pollinated and easy to grow from seed, so cultivators could save seed from their best plants and spread the crop quickly.

The claim is plausible, not proven. It rests on genomics plus a scatter of early pottery and plant remains, not on one smoking gun.

*Receipt: Ren et al., Science Advances, 2021; early East Asian pottery and hemp remains.*"""

# insert F201 after the F195 block
import re
m = re.search(r"(?ms)^## Eight crops built Western farming.*?(?=^## |\Z)", s)
assert m, "F195 block not found"
s = s[:m.end()] + "\n\n" + F201 + "\n" + s[m.end():]
p.write_text(s, encoding="utf-8")

# --- BOOK_ORDER: add F201 after F195 ---
p = Path("tools/build_site.py")
s = p.read_text(encoding="utf-8")
old = '    "F195",\n'
new = '    "F195",\n    "F201",\n'
assert old in s
s = s.replace(old, new, 1)
p.write_text(s, encoding="utf-8")
print("F193 image, F195 split, F201 added")
