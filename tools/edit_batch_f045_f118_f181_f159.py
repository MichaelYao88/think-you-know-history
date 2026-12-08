#!/usr/bin/env python3
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MS = ROOT / "manuscript"

# 1. F181 retitle.
p = MS / "01b-words.md"
s = p.read_text(encoding="utf-8")
old_title = '## Rickshaw is short for a Japanese "person-power vehicle"'
new_title = "## Rickshaw is from Japanese"
assert old_title in s
s = s.replace(old_title, new_title, 1)
p.write_text(s, encoding="utf-8")
print("F181 retitled")

# 2. F159 opening line.
p = MS / "08-unplaced.md"
s = p.read_text(encoding="utf-8")
old = "Australians, by one widely cited measure, are the world's keenest cocaine users."
new = "This seems like it's related to the last statistic, and maybe it is a little bit. Australians, by one widely cited measure, are the world's keenest cocaine users."
assert old in s
s = s.replace(old, new, 1)
p.write_text(s, encoding="utf-8")
print("F159 opening added")

# 3. Book order: drop F045, put F118 immediately before F092.
p = ROOT / "tools" / "build_site.py"
s = p.read_text(encoding="utf-8")
m = re.search(r"BOOK_ORDER = \[(.*?)\n\]", s, re.S)
order = re.findall(r'"(F\d+)"', m.group(1))
assert "F045" in order and "F118" in order and "F092" in order
order.remove("F045")
order.remove("F118")
idx = order.index("F092")
order.insert(idx, "F118")
assert len(order) == len(set(order))
block = "BOOK_ORDER = [\n" + "".join(f'    "{c}",\n' for c in order) + "]"
s = s[:m.start()] + block + s[m.end():]

# 4. Keep the old F181 URL working after the title change.
old_slug = "F181-rickshaw-is-short-for-a-japanese-person-power-vehicle"
new_slug = "F181-rickshaw-is-from-japanese"
needle = "REDIRECTS = {\n"
assert needle in s
if old_slug not in s:
    s = s.replace(
        needle,
        needle + f'    "{old_slug}": "{new_slug}",\n',
        1,
    )
p.write_text(s, encoding="utf-8")
print("BOOK_ORDER updated; count", len(order))
