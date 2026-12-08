#!/usr/bin/env python3
import re
from pathlib import Path

p = Path("manuscript/04-ch8-9.md")
s = p.read_text(encoding="utf-8")

# ---------- F076: how he became a national hero ----------
mlk_old = """The 1966 poll came after the Selma marches and the Voting Rights Act. He was seen as an agitator by many white Americans, and as too moderate by some Black activists.

*Receipt: Gallup, 1966.*"""
mlk_new = """The 1966 poll came after the Selma marches and the Voting Rights Act. He was seen as an agitator by many white Americans, and as too moderate by some Black activists.

Turning him into a national hero took a campaign. Coretta Scott King and Representative John Conyers introduced the holiday bill in 1968, days after the assassination. It failed for fifteen years. Supporters built a coalition of unions, churches, and civil-rights groups, and Congress finally passed it in 1983; Reagan signed it, having earlier opposed it. The first federal holiday was in 1986, and some states held out — Arizona until 1992, South Carolina until 2000. The memorial on the National Mall opened in 2011.

The version of King that became official was also the safest one: "I Have a Dream," nonviolence, the mountaintop. His opposition to the Vietnam War and his Poor People's Campaign — the parts that made him unpopular with the establishment — were folded away. He became a national hero by being remembered selectively.

*Receipt: Gallup, 1966; King holiday legislation, 1983; Conyers and Coretta Scott King papers.*"""
if mlk_old not in s:
    raise SystemExit("MISS: MLK block")
s = s.replace(mlk_old, mlk_new, 1)

# ---------- F079: 1985 heights ----------
height_old = """The change happened in one generation. In 1985, Chinese 19-year-old men were about 167.6 cm; by 2019 they were 175.7 cm. That is the largest gain in the world. It is a nutrition story, not a racial one: more protein, less stunting, better childhood health."""
height_new = """The change happened in one generation. In 1985, Chinese 19-year-old men averaged 167.6 cm against 175.7 cm for American men — about 8 cm shorter. Chinese women averaged about 157.4 cm against 163.0 cm for American women — about 6 cm shorter.

By 2019, Chinese men had reached 175.7 cm, roughly where American men had been a generation earlier, and Chinese women were slightly taller than American women. American men, meanwhile, had grown only about a centimetre, to 176.9 cm. China's gain was the largest in the world. It is a nutrition story, not a racial one: more protein, less stunting, better childhood health."""
if height_old not in s:
    raise SystemExit("MISS: height block")
s = s.replace(height_old, height_new, 1)

# ---------- F081: align text with country chart ----------
child_old = """The US child homicide rate is about 4 to 5 per 100,000 children aged 0–19 — several times Western Europe's, and well above Russia's or China's. But the hemisphere matters more: Latin America's adolescent homicide rate is about 22 per 100,000. America is an outlier among rich countries and unremarkable next to its neighbours.

![Child homicide rate by region](../assets/charts/child-homicide.svg)"""
child_new = """The US child homicide rate is about 3 to 5 per 100,000 children aged 0–19 — roughly six to twenty times Western Europe's, and about three times Russia's or China's. But the hemisphere matters more: El Salvador's rate is about 38, and Venezuela's and Brazil's are about 17. America is an outlier among rich countries and unremarkable next to its neighbours.

![Child homicide rate by country](../assets/charts/child-homicide.svg)"""
if child_old not in s:
    raise SystemExit("MISS: child block")
s = s.replace(child_old, child_new, 1)

p.write_text(s, encoding="utf-8")
print("manuscript done")
