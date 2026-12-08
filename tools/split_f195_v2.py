#!/usr/bin/env python3
import re
from pathlib import Path

p = Path("manuscript/01-ch1-2.md")
s = p.read_text(encoding="utf-8")

# Retitle F195
s = re.sub(
    r"^## Eight crops built Western farming.*$",
    "## Eight crops built Western farming",
    s,
    count=1,
    flags=re.M,
)

# Remove the cannabis paragraph and its combined receipt from F195
pat = re.compile(
    r"\nCannabis was probably domesticated earlier.*?\*Receipt: Zohary and Hopf on the founder crops; Ren et al\., Science Advances, 2021, on Cannabis sativa\.\*",
    re.S,
)
m = pat.search(s)
if not m:
    raise SystemExit("cannabis paragraph not found")
s = s[:m.start()] + "\n\n*Receipt: Zohary and Hopf on the founder crops.*" + s[m.end():]

F201 = """## Cannabis may be the first plant ever domesticated
<!-- code: F201 -->

The genetic evidence points to East Asia, around 12,000 years ago — before the Fertile Crescent's eight founder crops. A 2021 study in *Science Advances* sequenced 110 cannabis genomes and traced all modern hemp and drug varieties back to a single ancestral gene pool in China. The date is a model estimate with a wide uncertainty range, so "may be" is doing real work.

Archaeology offers scattered support: cord-impressed pottery from South China and Taiwan around 12,000 years ago, cannabis seeds in Japanese pottery around 10,000 years ago, and hemp artifacts in China and Japan from about 7,500 years ago. Nobody has found a single 12,000-year-old domesticated field.

Why cannabis? It was a multipurpose plant: fiber for rope and cloth, oil-rich seeds for food and lamps, and resin for medicine and ritual. Early farmers likely selected tall stalks and strong fiber first; the drug type came later, as people bred for resin. How? Cannabis is wind-pollinated and easy to grow from seed, so cultivators could save seed from their best plants and spread the crop quickly.

The claim is plausible, not proven. It rests on genomics plus a scatter of early pottery and plant remains, not on one smoking gun.

*Receipt: Ren et al., Science Advances, 2021; early East Asian pottery and hemp remains.*"""

# Insert after F195 block
m = re.search(r"(?ms)^## Eight crops built Western farming.*?(?=^## |\Z)", s)
if not m:
    raise SystemExit("F195 block not found")
s = s[:m.end()] + "\n\n" + F201 + "\n" + s[m.end():]
p.write_text(s, encoding="utf-8")

# BOOK_ORDER add F201 after F195
p = Path("tools/build_site.py")
s = p.read_text(encoding="utf-8")
old = '    "F195",\n'
new = '    "F195",\n    "F201",\n'
if old not in s:
    raise SystemExit("BOOK_ORDER F195 not found")
s = s.replace(old, new, 1)
p.write_text(s, encoding="utf-8")
print("F195 split and F201 added")
