#!/usr/bin/env python3
import re
from pathlib import Path

p = Path("manuscript/07-receipts.md")
s = p.read_text(encoding="utf-8")

# --- Reorder Part IV so it tells the monotheism story ---
start = s.index("## Part IV — The Machinery of Denial")
end = s.index("## Part V — Numbers That Don't Add Up")
section = s[start:end]

parts = re.split(r"(?=^### )", section, flags=re.M)
preamble, blocks = parts[0], parts[1:]

order = [
    "israel was not always",
    "zoroastrianism",
    "satan was a prosecutor",
    "hell developed",
    "let he who is without sin",
]

def key(b):
    low = b.lower()
    for i, k in enumerate(order):
        if k in low:
            return i
    return 99

blocks.sort(key=key)
s = s[:start] + preamble + "".join(blocks) + s[end:]

# --- Add the deterrence finding to the prison fact ---
old = """The US rate is about 600 per 100,000, among the highest in the world. The boom began in the 1970s with the war on drugs, mandatory minimums, and longer sentences. The US has about 2 million people in prisons and jails, plus millions more on probation or parole.

The rate is the story, not the total.

*Receipt: World Prison Brief; Bureau of Justice Statistics.*"""
new = """The US rate is about 600 per 100,000, among the highest in the world. The boom began in the 1970s with the war on drugs, mandatory minimums, and longer sentences. The US has about 2 million people in prisons and jails, plus millions more on probation or parole.

Criminologists have repeatedly found that longer sentences have little or no effect on crime rates. The evidence points the other way: certainty of apprehension matters more than severity of punishment. The National Research Council's 2014 review concluded that the prison boom had a modest effect on crime and that the extra years were not cost-effective.

The US prison population rose while crime fell — but the fall is better explained by policing, demographics, lead exposure, and the economy. The rate is the story, not the total.

*Receipt: World Prison Brief; Bureau of Justice Statistics; National Research Council, The Growth of Incarceration in the United States, 2014.*"""

if old not in s:
    print("MISS: prison paragraph")
else:
    s = s.replace(old, new, 1)

p.write_text(s, encoding="utf-8")
print("done")
