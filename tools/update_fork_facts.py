#!/usr/bin/env python3
from pathlib import Path

p = Path("manuscript/08-unplaced.md")
s = p.read_text(encoding="utf-8")

# F191: chopsticks vs forks
old = """The table fork has a different lineage. It appears in the Byzantine Empire, spread to Italy in the Middle Ages, and reached England in the seventeenth century. So the Chinese invented the fork, but not the fork you eat with."""
new = """The table fork has a different lineage. It appears in the Byzantine Empire, spread to Italy in the Middle Ages, and reached England in the seventeenth century. So the Chinese invented the fork, but not the fork you eat with.

Chopsticks were the better tool for the way Chinese food was served. The kitchen cut everything into bite-size pieces before cooking; the dishes came to the table family-style, and diners picked from shared plates. Chinese table chopsticks were long — longer than the Japanese-style pairs most people picture — which gave reach across the table and made it easy to pinch a dumpling or a slippery noodle. They were also cheap to make: a pair of bamboo sticks against a forged metal fork. The fork stayed in the kitchen; chopsticks became the table tool."""
assert old in s
s = s.replace(old, new, 1)

# F192: real men used hands
old2 = """Forks reached Italy through Byzantium in the Middle Ages, and by the sixteenth century Italian elites used them at table. English travelers found the custom absurd. A fork was a foreign, Italian affectation; a real man used his hands."""
new2 = """Forks reached Italy through Byzantium in the Middle Ages, and by the sixteenth century Italian elites used them at table. English travelers found the custom absurd. A fork was a foreign, Italian affectation; a real man used his hands.

The hand was the manly tool: it could tear bread, lift meat, and take what it wanted. A fork implied that a man was too delicate to touch his food, or too eager to copy Italian manners. The objection was not only cleanliness; it was manliness."""
assert old2 in s
s = s.replace(old2, new2, 1)

# F198: fork spread through Italy
old3 = """The pasta explanation is the fun one. Long noodles need to be twirled, and a four-tine fork gives you more surface to catch the strands without letting them slip off. As spaghetti became a mass food in the nineteenth century, the four-tine fork became the standard table fork. The history is not a clean patent story — fork designs varied by fashion and food — but pasta is why the four-tine fork feels obvious."""
new3 = """The pasta explanation is the fun one. Long noodles need to be twirled, and a four-tine fork gives you more surface to catch the strands without letting them slip off. As spaghetti became a mass food in the nineteenth century, the four-tine fork became the standard table fork.

Italian manners carried the fork north. French and English diners met the fork in Italy, and the Italian pasta fork — four tines, curved for twirling — became the model. That is probably why the four-tine fork spread with Italian food: the people who used forks most were the people eating long noodles. The history is not a clean patent story — fork designs varied by fashion and food — but pasta is why the four-tine fork feels obvious."""
assert old3 in s
s = s.replace(old3, new3, 1)

p.write_text(s, encoding="utf-8")
print("F191/F192/F198 updated")
