#!/usr/bin/env python3
from pathlib import Path
p = Path("manuscript/04-ch8-9.md")
s = p.read_text(encoding="utf-8")

old = """| Turkey, 1980 | Süleyman Demirel | Military coup; the US backed the junta | Turkey was a NATO ally; the coup was framed as restoring order. |
"""
new = """| Turkey, 1980 | Süleyman Demirel | Military coup; the US backed the junta | Turkey was a NATO ally; the coup was framed as restoring order. |
| Indonesia, 1965–67 | Sukarno | Anti-communist purge; Suharto took power with US support | Sukarno's "guided democracy" was not a full democracy; the US backed the military but did not run the takeover. |
| Philippines, 1986 | Ferdinand Marcos | Marcos declared martial law in 1972; the US backed him until it withdrew support during People Power in 1986 | Marcos was elected, then became a dictator; the US helped remove him, not install him. |
"""
assert old in s
s = s.replace(old, new, 1)
p.write_text(s, encoding="utf-8")
print("F092 rows added")

p2 = Path("tools/build_site.py")
t = p2.read_text(encoding="utf-8")
old2 = '    "F026", "F030", "F044", "F054", "F057", "F060", "F062",'
new2 = '    "F026", "F030", "F044", "F054", "F057", "F060", "F062", "F075",'
assert old2 in t
t = t.replace(old2, new2, 1)
p2.write_text(t, encoding="utf-8")
print("F075 added to filler")
