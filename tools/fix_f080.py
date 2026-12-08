#!/usr/bin/env python3
from pathlib import Path
p = Path("manuscript/04-ch8-9.md")
s = p.read_text(encoding="utf-8")

old = """By a wide margin. The measure is losses, not winnings, which is the only measure that matters.

Australia has a long relationship with gambling: pokies in pubs, betting apps, a cultural comfort with the punt. The pokies are the biggest source. They were legalised state by state from the 1950s onward, and they are now in almost every pub and club. The machines are designed to be fast, immersive, and hard to leave.

The result is that the house wins more per person there than anywhere else. Reform campaigns have repeatedly tried to limit pokies, with limited success."""
new = """The average Australian adult loses about A$1,635 a year to gambling. The runner-up is Hong Kong, at about A$1,284; Singapore is third at about A$1,180.

Australia has a long relationship with gambling: pokies in pubs, betting apps, a cultural comfort with the punt. The pokies are the biggest source. They were legalised state by state from the 1950s onward, and they are now in almost every pub and club. The machines are designed to be fast, immersive, and hard to leave.

The result is that the house wins more per person there than anywhere else. Reform campaigns have repeatedly tried to limit pokies, with limited success."""
assert old in s
s = s.replace(old, new, 1)
s = s.replace(
    "*Receipt: H2 Gambling Capital; national gambling statistics; Australian Gambling Research Centre.*",
    "*Receipt: H2 Gambling Capital; national gambling statistics; Australian Gambling Research Centre; Australia Institute, 2026; Grattan Institute, 2024.*",
    1,
)
p.write_text(s, encoding="utf-8")
print("F080 updated")
