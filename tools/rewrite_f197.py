#!/usr/bin/env python3
from pathlib import Path

p = Path("manuscript/08-unplaced.md")
s = p.read_text(encoding="utf-8")
old = """Spaghetti was street food in Naples, and street food was eaten with hands. Children would tip their heads back and lower the noodles in. The photograph shows two boys doing exactly that, barefoot on a Naples street around 1900.

Forks existed in Italy for centuries, but they were not universal, and the poor did not use them. The image is a late survival of an older habit, not proof that no Italian ever used a fork.

![Two boys eating spaghetti with their hands, Naples, c. 1900](../assets/images/naples-spaghetti.jpg)

*Two boys eating spaghetti, Naples, c. 1900. Library of Congress, public domain. Receipt: Bain News Service; Library of Congress.*"""
new = """Spaghetti was street food in Naples, and street food was eaten by hand. The photograph catches the transaction: the macaroni seller behind his pots, his customers in front, each holding a plate and lifting the noodles with their fingers.

Forks had existed in Italy for centuries, but they were not universal, and the poor rarely used them. The image is a late survival of an older habit, not evidence that no Italian ever used a fork.

![Macaroni seller and customers eating spaghetti by hand, Naples, c. 1890s](../assets/images/naples-macaroni-brogi.jpg)

*Macaroni seller and customers, Naples, c. 1890s. Carlo Brogi, public domain.*"""
assert old in s
s = s.replace(old, new, 1)
p.write_text(s, encoding="utf-8")
print("F197 rewritten")
