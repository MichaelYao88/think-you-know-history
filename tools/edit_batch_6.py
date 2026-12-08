#!/usr/bin/env python3
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MS = ROOT / "manuscript"

# ---------- F070 Tarrare ----------
p = MS / "04-ch8-9.md"
s = p.read_text(encoding="utf-8")
old = """Tarrare was a Frenchman born around 1772, near Lyon. He was a showman and a soldier, and he had an appetite that medical writers could not explain.

He ate enormous quantities: a bull's liver, eels, snakes, a whole calf, garbage, live animals. He performed on the street for money. He was admitted to a hospital in Paris under the surgeon Baron Percy, who studied him. He was suspected, though never convicted, of eating a missing child.

He died in 1798, at about 26, of tuberculosis or a related illness."""
new = """Tarrare was born around 1772 near Lyon. He ran away as a teenager and joined a wandering band of entertainers, eating live animals and cork for crowds. He joined the French army in 1792, where his appetite became a spectacle. He was hospitalized in Paris under the surgeon Baron Percy, who studied him.

He ate enormous quantities: a bull's liver, eels, snakes, a whole calf, garbage, live animals. The army tried to use him as a courier: he swallowed a wooden box containing a message and crossed enemy lines, but he was caught, beaten, and barely escaped. In the hospital he was suspected, though never convicted, of eating a missing child, and he was driven out.

He died in 1798, at about 26, of tuberculosis or a related illness."""
assert old in s
s = s.replace(old, new, 1)

# ---------- F079 why taller + F186 ----------
old2 = """By 2019, Chinese men had reached 175.7 cm, roughly where American men had been a generation earlier, and Chinese women were slightly taller than American women. American men, meanwhile, had grown only about a centimetre, to 176.9 cm. China's gain was the largest in the world. It is a nutrition story, not a racial one: more protein, less stunting (growth impairment from malnutrition), better childhood health."""
new2 = """By 2019, Chinese men had reached 175.7 cm, roughly where American men had been a generation earlier, and Chinese women were slightly taller than American women. American men, meanwhile, had grown only about a centimetre, to 176.9 cm. China's gain was the largest in the world.

It is a nutrition story, not a racial one. China's economy grew roughly tenfold per person after 1980, lifting hundreds of millions out of poverty. Diets shifted from rice and vegetables toward meat, dairy, eggs, and processed food. Rural health care, sanitation, and childhood disease control improved. Stunting fell. Girls' gains were especially large because they started lower; as incomes rose and families shrank, daughters got more food and schooling. The result was one of the fastest height gains ever recorded."""
assert old2 in s
s = s.replace(old2, new2, 1)

f186 = """## China was poorer than most of Africa 50 years ago
<!-- code: F186 -->

In 1980, China's GDP per person was about $195 — lower than most African countries. By 2023 it was about $12,600. That is roughly a sixtyfold increase in current dollars, and one of the fastest sustained growth spurts in history.

The transformation was not just aggregate. Hundreds of millions of people left poverty; China became the world's largest manufacturer, largest exporter, and second-largest economy. In 1980 its economy was smaller than Italy's. Coastal cities boomed, inland regions lagged, and inequality rose. The growth was uneven, but the scale is hard to overstate.

*Receipt: World Bank; Maddison Project; IMF.*"""

# insert after the F079 block
m = re.search(r"(?ms)^## Chinese girls are now taller than American girls\.\n<!-- code: F079 -->\n.*?(?=^## |\Z)", s)
assert m
s = s[:m.end()] + "\n\n" + f186 + "\n" + s[m.end():]
p.write_text(s, encoding="utf-8")
print("F070/F079/F186 updated")

# ---------- BOOK_ORDER ----------
p = ROOT / "tools" / "build_site.py"
s = p.read_text(encoding="utf-8")
m = re.search(r"BOOK_ORDER = \[(.*?)\n\]", s, re.S)
assert m
order = re.findall(r'"(F\d+)"', m.group(1))
weak = {"F067", "F151", "F153", "F164"}
order = [c for c in order if c not in weak]
order.remove("F092")
idx = order.index("F118")
order.insert(idx, "F092")
idx2 = order.index("F079")
order.insert(idx2 + 1, "F186")
assert len(order) == len(set(order))
block = "BOOK_ORDER = [\n" + "".join(f'    "{c}",\n' for c in order) + "]"
s = s[:m.start()] + block + s[m.end():]

old3 = '    "F026", "F029", "F030", "F032", "F036", "F044", "F048", "F054", "F057", "F060", "F062", "F074", "F075", "F077",'
new3 = '    "F026", "F029", "F030", "F032", "F036", "F044", "F048", "F054", "F057", "F060", "F062", "F067", "F074", "F075", "F077", "F151", "F153", "F164",'
assert old3 in s
s = s.replace(old3, new3, 1)
p.write_text(s, encoding="utf-8")
print("BOOK_ORDER updated; new count", len(order))
