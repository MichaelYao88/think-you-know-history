#!/usr/bin/env python3
import re
from pathlib import Path

def parse(path):
    text = Path(path).read_text(encoding="utf-8")
    # split at headings with codes
    parts = re.split(r"(?m)^## (F\d+) — .*$", text)
    # parts[0] preamble, then code, body, code, body...
    out = {}
    order = []
    for i in range(1, len(parts), 2):
        code = parts[i]
        body = parts[i+1]
        # remove code comment
        body = re.sub(r"(?m)^<!-- code: F\d+ -->\s*", "", body)
        # find receipt
        receipt = ""
        rm = re.search(r"\*Receipt:(.*?)\*", body, re.S)
        if rm:
            receipt = re.sub(r"\s+", " ", rm.group(1)).strip()
            body = (body[:rm.start()] + body[rm.end():]).strip()
        # title from heading: need capture; redo with finditer
        out[code] = {"body": body.strip(), "receipt": receipt}
        order.append(code)
    return out, order

cur, cur_order = parse("FINAL-BOOK-MANUSCRIPT.md")
new, new_order = parse(r"C:\Users\Crims\AppData\Local\Temp\opencode\FINAL-BOOK-MANUSCRIPT-updated.md")
print("current", len(cur), "new", len(new))
print("removed from book:", [c for c in cur_order if c not in new])
print("added to book:", [c for c in new_order if c not in cur])
changed = []
for c in new_order:
    if c in cur and (new[c]["body"] != cur[c]["body"] or new[c]["receipt"] != cur[c]["receipt"]):
        changed.append(c)
print("changed bodies/receipts:", len(changed))
print(" ".join(changed))
print("order changed:", cur_order != new_order)
