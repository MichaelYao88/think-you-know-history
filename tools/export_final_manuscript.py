#!/usr/bin/env python3
"""Export the final-book manuscript as one editable Markdown file."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FACTS = ROOT / "facts"
OUT = ROOT / "FINAL-BOOK-MANUSCRIPT.md"

site = (ROOT / "tools" / "build_site.py").read_text(encoding="utf-8")
m = re.search(r"BOOK_ORDER = \[(.*?)\n\]", site, re.S)
order = re.findall(r'"(F\d+)"', m.group(1))

# keep first occurrence of each code, preserve order
seen = set()
codes = []
for code in order:
    if code not in seen:
        seen.add(code)
        codes.append(code)

parts = [
    "# Think You Know History?",
    "",
    "> Working manuscript for the final book. Edit freely. Keep the `F###` code at the start of each heading so the changes can be mapped back.",
    "",
]

missing = []
for code in codes:
    p = next(FACTS.glob(code + "-*.md"), None)
    if not p:
        missing.append(code)
        continue
    text = p.read_text(encoding="utf-8")
    _, front, body = text.split("---", 2)
    title = re.search(r"^title:\s*(.*)$", front, re.M).group(1).strip()
    receipt = ""
    rm = re.search(r"\*Receipt:(.*?)\*", body, re.S)
    if rm:
        receipt = re.sub(r"\s+", " ", rm.group(1)).strip()
        body = (body[:rm.start()] + body[rm.end():]).strip()
    body = re.sub(r"\n{3,}", "\n\n", body).strip()
    body = body.replace("](../assets/", "](assets/")
    parts.append(f"## {code} — {title}")
    parts.append(f"<!-- code: {code} -->")
    parts.append("")
    parts.append(body)
    if receipt:
        parts.append("")
        parts.append(f"*Receipt: {receipt}*")
    parts.append("")

OUT.write_text("\n".join(parts).rstrip() + "\n", encoding="utf-8")
print("wrote", OUT)
print("facts", len(codes), "missing", missing)
