#!/usr/bin/env python3
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MS = ROOT / "manuscript"

new_fact = """### S25. Most East Asians have little body odor — and Japanese submarines may have used it
<!-- code: F202 -->

Between 80 and 95 percent of East Asians have little to none of the usual acidic armpit smell. The main reason is a variant of the ABCC11 gene, called 538G>A. It changes what the apocrine sweat glands release and also gives people drier earwax. Sweat still happens, and smell depends on bacteria, diet and washing. The gene just lowers the background level.

A submarine is the sort of place where that matters. The air is recycled, the bunks are close, and diesel, cooking and sweat share the same narrow space. A crew with less body odor gets a small quality-of-life advantage.

The wartime claim is that the Imperial Japanese Navy selected men with low body odor for submarine crews. That story fits the conditions neatly, but the primary record is thin. It is usually repeated without an order, manual or memoir to back it up. The genetics are solid. The selection story is an anecdote, not a demonstrated military advantage.

The advantage, if it existed, was in the air, not in detection. A submarine cannot be smelled through the water.

*Receipt: Nakano et al., BMC Genetics (2009), on ABCC11 and axillary osmidrosis; NBC News (2024) on prevalence; submarine crew-selection anecdote, with primary documentation lacking.*

"""

p = MS / "08-unplaced.md"
s = p.read_text(encoding="utf-8")
assert "<!-- code: F202 -->" not in s
marker = "*Receipt: histories of tableware; pasta and fork-design histories; Coryate's Crudities (1611); Enciclopedia Treccani on Spadaccini.*"
assert marker in s
s = s.replace(marker, marker + "\n\n" + new_fact, 1)
p.write_text(s, encoding="utf-8")
print("F202 added")

p = ROOT / "tools" / "build_site.py"
s = p.read_text(encoding="utf-8")
m = re.search(r"BOOK_ORDER = \[(.*?)\n\]", s, re.S)
order = re.findall(r'"(F\d+)"', m.group(1))
assert "F202" not in order and "F070" in order
idx = order.index("F070")
order.insert(idx + 1, "F202")
assert len(order) == len(set(order))
block = "BOOK_ORDER = [\n" + "".join(f'    "{c}",\n' for c in order) + "]"
s = s[:m.start()] + block + s[m.end():]
p.write_text(s, encoding="utf-8")
print("BOOK_ORDER count", len(order))
