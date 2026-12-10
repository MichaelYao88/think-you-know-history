#!/usr/bin/env python3
"""Restore receipts lost when the edited final-book MD was applied."""
import re
import subprocess
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent
MS = ROOT / "manuscript"
FILES = [
    "01-ch1-2.md", "01b-words.md", "02-ch3-5.md", "03-ch6-7.md",
    "04-ch8-9.md", "04b-filler.md", "07-receipts.md",
    "08-unplaced.md", "09-extras-quarantine.md",
]

# old facts from the checkpoint commit
paths = subprocess.check_output(
    ["git", "ls-tree", "-r", "--name-only", "HEAD", "facts"],
    cwd=ROOT, text=True, encoding="utf-8"
).splitlines()
old_receipts = {}
for path in paths:
    if not path.endswith(".md"):
        continue
    code = Path(path).name.split("-")[0]
    text = subprocess.check_output(
        ["git", "show", f"HEAD:{path}"], cwd=ROOT, text=True, encoding="utf-8"
    )
    if not text.startswith("---"):
        continue
    _, front, _ = text.split("---", 2)
    meta = yaml.safe_load(front) or {}
    receipt = str(meta.get("sources") or "").strip()
    if receipt:
        old_receipts[code] = receipt

NEW_RECEIPTS = {
    "F251": "Plutarch, Pelopidas; histories of the Sacred Band of Thebes; Battle of Leuctra scholarship.",
    "F252": "Evolutionary hypotheses about male homosexuality; Sambia ethnography; histories of Greek and samurai warrior bonds.",
    "F515": "Okinawan karate histories; Anko Itosu's 1908 letter; Gichin Funakoshi.",
    "F416": "Caesar Cardini accounts; Tijuana restaurant history; Iskender Efendi histories.",
}

def find_block(text, code):
    level = 3 if any(l.startswith("### ") for l in text.splitlines()) else 2
    pat = re.compile(rf"(?ms)^{'#'*level} [^\n]*\n<!-- code: {code} -->\n.*?(?=^#{{1,{level}}} |\Z)")
    return pat.search(text)

added = 0
for fn in FILES:
    p = MS / fn
    s = p.read_text(encoding="utf-8")
    changed = False
    for code in re.findall(r"<!-- code: (F\d+) -->", s):
        if "*Receipt:" in s:
            # per-block check below
            pass
        m = find_block(s, code)
        if not m:
            continue
        b = m.group(0)
        if "*Receipt:" in b:
            continue
        receipt = old_receipts.get(code) or NEW_RECEIPTS.get(code, "")
        if not receipt:
            continue
        b2 = b.rstrip() + f"\n\n*Receipt: {receipt}*\n\n"
        s = s[:m.start()] + b2 + s[m.end():]
        changed = True
        added += 1
    if changed:
        p.write_text(s, encoding="utf-8")

# fix the malformed F251 sentence
p = MS / "08-unplaced.md"
s = p.read_text(encoding="utf-8")
s = s.replace(
    "In fact, the Sacred Band of Thebes was the battle that broke Spartan dominance.",
    "In fact, the Sacred Band of Thebes helped win the battle that broke Spartan dominance.",
    1,
)
p.write_text(s, encoding="utf-8")

print("restored receipts:", added)
