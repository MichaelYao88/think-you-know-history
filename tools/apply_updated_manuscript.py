#!/usr/bin/env python3
"""Apply the edited final-book manuscript back to the manuscript source."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MS = ROOT / "manuscript"
UPDATED = Path(r"C:\Users\Crims\AppData\Local\Temp\opencode\FINAL-BOOK-MANUSCRIPT-updated.md")
SOURCES = [
    "01-ch1-2.md", "01b-words.md", "02-ch3-5.md", "03-ch6-7.md",
    "04-ch8-9.md", "04b-filler.md", "07-receipts.md",
    "08-unplaced.md", "09-extras-quarantine.md",
]

text = UPDATED.read_text(encoding="utf-8")
pat = re.compile(r"(?m)^## (F\d+) [—–-] (.*)$")
matches = list(pat.finditer(text))
sections = {}
order = []
for i, m in enumerate(matches):
    code = m.group(1)
    title = m.group(2).strip()
    end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
    body = text[m.end():end].strip()
    body = re.sub(r"(?m)^<!-- code: F\d+ -->\s*", "", body).strip()
    receipt = ""
    rm = re.search(r"\*Receipt:(.*?)\*", body, re.S)
    if rm:
        receipt = re.sub(r"\s+", " ", rm.group(1)).strip()
        body = (body[:rm.start()] + body[rm.end():]).strip()
    # remove *** request lines
    body = re.sub(r"(?m)^\*{3,}.*\*{3,}\s*$", "", body).strip()
    body = re.sub(r"\n{3,}", "\n\n", body).strip()
    # localise the external GitHub attachment
    body = body.replace(
        '<img width="668" height="1254" alt="image" src="https://github.com/user-attachments/assets/00178e02-06ae-48fd-bf56-90d323a4788f" />',
        "![American wealth distribution compared with a hypergamy chart](assets/images/wealth-hypergamy.png)",
    )
    body = body.replace("](assets/", "](../assets/")
    sections[code] = {"title": title, "body": body, "receipt": receipt}
    order.append(code)

# --- targeted fixes in the new prose ---
if "F251" in sections:
    sections["F251"]["title"] = "The Spartans were broken by history's gayest army"
    b = sections["F251"]["body"]
    b = b.replace(
        "the only time the Spartans were ever defeated by a smaller force",
        "the battle that broke Spartan dominance",
    )
    b = b.replace(
        "The 300 members of the Sacred Band charged into a thousand-strong Spartan Phalanx to kill the Spartan King.",
        "At the Battle of Leuctra in 371 BCE, the 300 members of the Sacred Band charged into a larger Spartan phalanx and killed the Spartan king.",
    )
    b = b.replace("free the Spartan slaves", "free the Spartan helots")
    sections["F251"]["body"] = b

if "F252" in sections:
    sections["F252"]["body"] = sections["F252"]["body"].rstrip() + "\n\nThis is a speculative evolutionary hypothesis, not a settled finding."

if "F515" in sections:
    b = sections["F515"]["body"]
    b = b.replace("It comes to mainland Japan in the 20s.", "It reached mainland Japan in the 1920s.")
    b = b.replace(
        "Then the 1930s hit, militarism and nationalism leads to an invasion of China.",
        "Then the 1930s arrived: militarism and nationalism led to the invasion of China.",
    )
    b = b.replace(
        'Calling a nationally popular martial art "Chinese Hands" is probably not great for nationalism.',
        'Calling a nationally popular martial art "Chinese Hands" was awkward for nationalism.',
    )
    b = b.replace('It was renamed to Karate or "Empty Hand".', 'It was renamed karate, "empty hand."')
    sections["F515"]["body"] = b

if "F416" in sections:
    b = sections["F416"]["body"]
    b = b.replace("leftoers", "leftovers")
    sections["F416"]["body"] = b

if "F205" in sections:
    b = sections["F205"]["body"]
    chicken = "| Chicken | Tonga | 102.1 | Saint Vincent 87.3; Guyana 82.0 |"
    if chicken in b and "| Pork |" not in b:
        b = b.replace(chicken, chicken + "\n| Pork | Spain | 72.0 | Germany 48.0; China 39.0 |", 1)
    sections["F205"]["body"] = b

def find_block(text, code):
    level = 3 if any(l.startswith("### ") for l in text.splitlines()) else 2
    pat = re.compile(rf"(?ms)^{'#'*level} [^\n]*\n<!-- code: {code} -->\n.*?(?=^#{{1,{level}}} |\Z)")
    return pat.search(text)

def update_existing(code, title, body, receipt):
    for fn in SOURCES:
        p = MS / fn
        s = p.read_text(encoding="utf-8")
        m = find_block(s, code)
        if not m:
            continue
        b = m.group(0)
        hm = re.match(r"^(#{2,3})\s+((?:[RSXD]\d+\.)\s+)?(.*)$", b.splitlines()[0])
        if not hm:
            raise SystemExit(f"bad heading {code}")
        heading = f"{hm.group(1)} {hm.group(2) or ''}{title.strip()}"
        new = [heading, f"<!-- code: {code} -->", "", body.strip()]
        if receipt.strip():
            new += ["", f"*Receipt: {receipt.strip()}*"]
        new_block = "\n".join(new).strip() + "\n"
        s = s[:m.start()] + new_block + s[m.end():]
        p.write_text(s, encoding="utf-8")
        return True
    return False

used = set()
for code in order:
    if code in used:
        continue
    used.add(code)
    sec = sections[code]
    if not update_existing(code, sec["title"], sec["body"], sec["receipt"]):
        # new fact: append to the spare manuscript with an h3 heading
        p = MS / "08-unplaced.md"
        s = p.read_text(encoding="utf-8").rstrip()
        block = [f"### {sec['title']}", f"<!-- code: {code} -->", "", sec["body"].strip()]
        if sec["receipt"].strip():
            block += ["", f"*Receipt: {sec['receipt'].strip()}*"]
        s += "\n\n" + "\n".join(block) + "\n"
        p.write_text(s, encoding="utf-8")
        print("added new fact", code)

# --- replace BOOK_ORDER with the edited order ---
# dedupe while preserving order
book_order = []
for c in order:
    if c not in book_order:
        book_order.append(c)

p = ROOT / "tools" / "build_site.py"
s = p.read_text(encoding="utf-8")
block = "BOOK_ORDER = [\n" + "".join(f'    "{c}",\n' for c in book_order) + "]\n"
s = re.sub(r"BOOK_ORDER = \[.*?\n\]\n", block, s, count=1, flags=re.S)
p.write_text(s, encoding="utf-8")
print("applied", len(used), "facts; book order", len(book_order))
