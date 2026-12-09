#!/usr/bin/env python3
import re
from pathlib import Path

# --- Remove Coryate from F191 ---
p = Path("manuscript/08-unplaced.md")
s = p.read_text(encoding="utf-8")

old_para = re.compile(
    r"The table fork has a different family tree\..*?just not the one you eat with\.",
    re.S,
)
new_para = (
    "The table fork has a different family tree. It shows up in the Byzantine Empire, "
    "spreads to Italy in the Middle Ages, and reaches England in the seventeenth century. "
    "The English were late to the party; they mocked the fork as an Italian affectation, "
    "then adopted it slowly over the next century. So China invented the fork, just not "
    "the one you eat with."
)
m = old_para.search(s)
if not m:
    raise SystemExit("F191 Coryate paragraph not found")
s = s[:m.start()] + new_para + s[m.end():]

s = s.replace(
    "sources: Chinese archaeological finds; Byzantine and medieval table-fork histories;\n  Thomas Coryate, Coryats Crudities (1611).",
    "sources: Chinese archaeological finds; Byzantine and medieval table-fork histories.",
    1,
)

# --- Remove Coryate from F198 receipts ---
s = s.replace(
    "sources: histories of tableware; pasta and fork-design histories; Coryate's Crudities\n  (1611); Enciclopedia Treccani on Spadaccini.",
    "sources: histories of tableware; pasta and fork-design histories; Enciclopedia Treccani on Spadaccini.",
    1,
)
p.write_text(s, encoding="utf-8")
print("Coryate removed from F191 and F198")

# --- Shrink chart images by 18% in the PDF ---
p = Path("tools/build_book_pdf.py")
s = p.read_text(encoding="utf-8")
old = """.fact-body img {{
  display: block;
  width: 100%;
  height: auto;
  margin: 9pt 0 4pt;
  break-inside: avoid;
}}"""
new = """.fact-body img {{
  display: block;
  width: 100%;
  height: auto;
  margin: 9pt 0 4pt;
  break-inside: avoid;
}}
.fact-body img[src*="assets/charts/"] {{
  width: 82%;
  margin-left: auto;
  margin-right: auto;
}}"""
assert old in s
s = s.replace(old, new, 1)
p.write_text(s, encoding="utf-8")
print("PDF chart scale set to 82%")
