#!/usr/bin/env python3
"""Batch 1: content edits for F085, F088, F090, F092, F095."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MS = ROOT / "manuscript"

def load(fn):
    return (MS / fn).read_text(encoding="utf-8")

def save(fn, s):
    (MS / fn).write_text(s, encoding="utf-8")

def block(s, code, level):
    pat = re.compile(rf"(?ms)^{'#'*level} .*?\n<!-- code: {code} -->\n.*?(?=^{'#'*level} |\Z)")
    m = pat.search(s)
    if not m:
        raise SystemExit(f"MISS block {code}")
    return m

def replace_block(s, code, level, new):
    m = block(s, code, level)
    return s[:m.start()] + new.strip() + "\n\n" + s[m.end():]

# ---------------- F085 blue ----------------
s = load("04-ch8-9.md")
old = "In 2016, researchers found the first known true blue pigment in an animal, in the obrina olivewing butterfly. Most blue is still an optical trick."
new = """In 2016, researchers found the first known true blue pigment in an animal, in the obrina olivewing butterfly. Most blue is still an optical trick.

Blue is also often the last basic colour a language names. The *Odyssey* never uses an ordinary colour word for blue; the sea is "wine-dark." Ancient Greek had no basic term for it. Japanese uses *ao* (青) for both blue and green — traffic lights are *ao*, and so are unripe apples — while *midori* (緑) is the newer, narrower word for green. Languages tend to add colour terms in a rough order, and blue comes late."""
assert old in s
s = s.replace(old, new, 1)
save("04-ch8-9.md", s)
print("F085 done")

# ---------------- F088 title ----------------
s = load("04-ch8-9.md")
m = block(s, "F088", 2)
b = m.group(0)
b2 = b.replace(
    "## One American invented two things that damaged the planet",
    '## One American had "more impact on the atmosphere than any other single organism in Earth history" — with two inventions',
    1,
)
s = s[:m.start()] + b2 + s[m.end():]
save("04-ch8-9.md", s)
print("F088 done")

# ---------------- F090 table ----------------
s = load("04-ch8-9.md")
m = block(s, "F090", 2)
b = m.group(0)
b = b.replace(
    "The viral version says the US has 15 times Canada's serial-killer rate per capita, and that Canada is second. The main dataset supports neither number.\n\n",
    "",
    1,
)
anchor = "Per capita, the US rate is about 11.5 per million people. Canada is about 3.2 per million; England about 3.3. That makes the US roughly 3.5 times Canada and England, not 15 times."
table = anchor + """

| Country | Documented serial killers since 1900 | Per million people |
|---|---:|---:|
| United States | 3,803 | 11.5 |
| Canada | 130 | 3.2 |
| United Kingdom* | 202 | 3.0 |
| Japan | 145 | 1.2 |
| India | 135 | 0.09 |

*The UK figure combines England (188) and Scotland (14); Wales and Northern Ireland are not listed separately in the report. Per-million figures use current population estimates — the counts cover more than a century, so this is a rough normalization, not a true prevalence rate."""
assert anchor in b
b = b.replace(anchor, table, 1)
s = s[:m.start()] + b + s[m.end():]
save("04-ch8-9.md", s)
print("F090 done")

# ---------------- F092 contested table ----------------
s = load("04-ch8-9.md")
m = block(s, "F092", 2)
b = m.group(0)
# remove the two contested cases from the clear list
b = b.replace("- Honduras, 2009 — Zelaya (contested).\n", "")
b = b.replace("- Bolivia, 2019 — Morales (contested).\n", "")
anchor = "Not all were democracies in the full sense, and some were coups the US supported rather than ran."
table = """The contested cases:

| Country, year | Elected leader | What happened | Why it is debated |
|---|---|---|---|
| Honduras, 2009 | Manuel Zelaya | Military coup; the US condemned it but did not call it a coup and kept aid flowing | Zelaya was accused of trying to extend his term; Washington's role was ambiguous. |
| Bolivia, 2019 | Evo Morales | Military pressure forced him to resign after a disputed election; the US backed the interim government | The OAS fraud claim is contested; it was not a classic US-run coup. |
| Venezuela, 2002 | Hugo Chávez | Brief coup; the US knew of it and tacitly backed it | The coup collapsed in two days; direct US involvement is disputed. |
| Ukraine, 2014 | Viktor Yanukovych | Maidan protests; parliament removed him; the US backed the protesters | It was a popular uprising, not a US coup; Yanukovych fled. |
| Egypt, 2013 | Mohamed Morsi | Military coup; the US did not call it a coup | US law required aid cuts if it used the word "coup." |
| Dominican Republic, 1965 | Juan Bosch | US invaded to stop Bosch's return | Bosch had been elected in 1962 but overthrown in 1963; the intervention was framed as protecting lives. |
| Argentina, 1976 | Isabel Perón | Military coup; the US backed the junta | Perón's government was in crisis; the coup had domestic support. |
| Turkey, 1980 | Süleyman Demirel | Military coup; the US backed the junta | Turkey was a NATO ally; the coup was framed as restoring order. |

The debate is usually about three things: whether the target was a democracy, whether the US ran the operation or merely backed it, and whether the result was a coup or a popular uprising.

Not all were democracies in the full sense, and some were coups the US supported rather than ran."""
assert anchor in b
b = b.replace(anchor, table, 1)
s = s[:m.start()] + b + s[m.end():]
save("04-ch8-9.md", s)
print("F092 done")

# ---------------- F095 title ----------------
s = load("04-ch8-9.md")
m = block(s, "F095", 2)
b = m.group(0)
b = b.replace(
    "## The US drops millions of sterilized flies on Panama every week to keep a flesh-eating pest out",
    "## The US drops millions of sterilized flies on Panama every week",
    1,
)
s = s[:m.start()] + b + s[m.end():]
save("04-ch8-9.md", s)
print("F095 done")
