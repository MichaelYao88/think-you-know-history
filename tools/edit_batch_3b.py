#!/usr/bin/env python3
"""Batch 3b: remaining receipts, spare, and extras edits."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MS = ROOT / "manuscript"

def load(fn):
    return (MS / fn).read_text(encoding="utf-8")

def save(fn, s):
    (MS / fn).write_text(s, encoding="utf-8")

def block(s, code, level=None):
    if level is None:
        level = 3 if any(l.startswith("### ") for l in s.splitlines()) else 2
    pat = re.compile(rf"(?ms)^{'#'*level} [^\n]*\n<!-- code: {code} -->\n.*?(?=^#{{1,{level}}} |\Z)")
    m = pat.search(s)
    if not m:
        raise SystemExit(f"MISS {code}")
    assert f"<!-- code: {code} -->" in m.group(0)[:300], f"WRONG START {code}"
    return m

def replace_in_block(s, code, old, new, level=None):
    m = block(s, code, level)
    b = m.group(0)
    if old not in b:
        raise SystemExit(f"MISS text in {code}: {old[:60]}")
    b = b.replace(old, new, 1)
    return s[:m.start()] + b + s[m.end():]

def retitle(s, code, new_title, level=None):
    m = block(s, code, level)
    b = m.group(0)
    lines = b.splitlines()
    lines[0] = re.sub(r"^(#{2,3}) .*$", lambda x: x.group(1) + " " + new_title, lines[0])
    return s[:m.start()] + "\n".join(lines) + s[m.end():]

# ---------------- receipts ----------------
s = load("07-receipts.md")

s = replace_in_block(
    s, "F136",
    """Ulysses S. Grant, who fought in it, called the Mexican-American War "one of the most unjust ever waged by a stronger against a weaker nation."

Grant served under Zachary Taylor in the battles of Palo Alto and Resaca de la Palma, and later under Winfield Scott in the march to Mexico City. He saw the war from the inside. In his memoirs he wrote that the war was a land grab driven by slavery — the annexation of Texas, the border clash, the seizure of California and the Southwest.""",
    """Ulysses S. Grant, who fought in it, called the Mexican-American War "one of the most unjust ever waged by a stronger against a weaker nation."

Grant served under Zachary Taylor in the battles of Palo Alto and Resaca de la Palma, and later under Winfield Scott in the march to Mexico City. He saw the war from the inside, and his memoirs are specific about what turned him against it.

He describes the march into Mexico as an invasion of a country that had not attacked the United States. He watched volunteers loot and burn towns, and he wrote that the army's presence was enough to make "the Mexicans... hate us." He was struck by the gap between the war's stated purpose and what he saw on the ground: a republic seizing territory from a weaker neighbour.

In his memoirs he also tied the war to slavery. The annexation of Texas, the border clash, and the seizure of California and the Southwest were, in his view, a land grab driven by the slave power. He called the conflict a war of conquest and said he had come to regard it as unjust.

The general who won it condemned it.""",
)
s = retitle(s, "F143", "You probably can't get STDs from a toilet seat. Why did we believe this?", 3)
s = replace_in_block(
    s, "F143",
    "The explanation held until antibiotics made the question less urgent. It is a case study in how a profession can protect itself by protecting the powerful.",
    """Some doctors said the quiet part out loud. In 1931, Paul Popenoe wrote to the American Social Hygiene Association asking whether "all this talk about innocent infection" was "largely a bugaboo" — in effect, why keep pretending a theory we know is not true? The reply defended the myth. It protected the image of the white middle-class father, and that was the point.

The explanation held until antibiotics made the question less urgent. It is a case study in how a profession can protect itself by protecting the powerful.""",
)
s = replace_in_block(
    s, "F144",
    """Freud's early theory held that his patients had been sexually abused. He abandoned it in 1897. Whether social pressure caused the abandonment is contested; the "elites threatened him" story is unproven.

Freud presented the seduction theory in 1896. Within a year he had dropped it, writing to a friend that he no longer believed his patients' accounts. Jeffrey Masson argued in *The Assault on Truth* (1984) that Freud caved to professional pressure. Critics say Freud had genuine scientific doubts and that Masson overstated the case.

The real story is a debate, not a conspiracy.""",
    """The seduction theory was Freud's first big claim about the origins of neurosis: that his patients' adult symptoms traced back to childhood sexual abuse, usually by a father or an older relative. He built it in the 1890s from case histories of women who came to him with hysteria and described sexual experiences in childhood. In 1896 he presented "The Aetiology of Hysteria" to the Vienna medical society; the reception was cold.

Within a year he had abandoned it. In a letter to Wilhelm Fliess in 1897 he wrote that he no longer believed his patients' accounts. He replaced the seduction theory with the Oedipus complex and the idea of infantile fantasy: the seduction was, in his new view, often a fantasy rather than an event. That shift is one of the most consequential in the history of psychology.

Jeffrey Masson's *The Assault on Truth* (1984) argued that Freud caved to professional pressure and abandoned real evidence of abuse. Masson had been the projects director of the Freud Archives; he was dismissed after presenting his thesis. Critics say Freud had genuine scientific doubts and that Masson overstated the case. The debate is still live: how much of the abandonment was theory, and how much was the desire not to offend the profession.""",
)
s = retitle(s, "F146", "Where did White Jesus come from?", 3)
s = replace_in_block(
    s, "F146",
    "*Receipt: art history; early Christian iconography; Sallman, Head of Christ, 1940.",
    "*Receipt: art history; early Christian iconography; Sallman, Head of Christ, 1940.*",
)
save("07-receipts.md", s)
print("receipts done")

# ---------------- spare ----------------
s = load("08-unplaced.md")
s = replace_in_block(
    s, "F158",
    """In 2024, 32.4% of Canadians aged 15–64 reported using cannabis in the past year, according to the UNODC. The United States was second at 26.4%. The global average was about 4.8%.

Canada legalised cannabis in 2018, which made self-reporting more reliable and use more visible. The rate has roughly tripled since the early 2010s.

![Cannabis and cocaine use by country](../assets/charts/drug-use.svg)""",
    """In 2024, 32.4% of Canadians aged 15+ reported using cannabis in the past year, according to the UNODC. The United States was second at 26.4%; Jamaica was third at 19.2%. The global average was about 4.8%.

Canada legalised cannabis in 2018, which made self-reporting more reliable and use more visible. The rate has roughly tripled since the early 2010s.

| Country | Past-year cannabis use | Survey |
|---|---:|---|
| Canada | 32.4% | 2023, 15+ |
| United States | 26.4% | 2023, 15–64 |
| Jamaica | 19.2% | 2023, 15–64 |
| Netherlands | 8.9% | 2024, 15–64 |
| Mexico | 2.1% | 2016, 12–65 |
| World | 4.8% | 2024, 15–64 |

The surveys use different age ranges and years, so the ranking is indicative, not exact.""",
)
s = replace_in_block(
    s, "F159",
    """In 2024, about 4.2% of people aged 15–64 in Australia and New Zealand used cocaine — the highest prevalence worldwide. Australia's own household survey put past-year use at 4.5% in 2022–23.

Cocaine use is concentrated in cities and among young adults. Wastewater testing shows high consumption, especially in Sydney and Melbourne.

![Cannabis and cocaine use by country](../assets/charts/drug-use.svg)""",
    """In 2024, about 4.2% of people aged 15–64 in Australia used cocaine in the past year — the highest prevalence worldwide. Australia's own household survey put past-year use at 4.5% in 2022–23.

Cocaine use is concentrated in cities and among young adults. Wastewater testing shows high consumption, especially in Sydney and Melbourne.

| Country | Past-year cocaine use | Survey |
|---|---:|---|
| Australia | 4.2% | 2024, 15–64 |
| United States | 2.7% | 2017, 15–64 |
| Mexico | 0.8% | 2016, 12–65 |
| Colombia | 0.7% | 2013, 12–65 |
| World | 0.47% | 2024, 15–64 |

The surveys use different years and age ranges, so the ranking is indicative.""",
)
s = replace_in_block(
    s, "F163",
    "The point was to tell persecuted Christians that the empire which seemed eternal would fall.",
    "The point was to tell persecuted Christians that the empire which seemed eternal would fall. John was not writing a timetable for the twenty-first century; he was chronicling what was already happening to the churches of his time, in the symbolic language of apocalyptic storytelling.",
)
s = retitle(s, "F167", "The Russians and Greeks celebrate different days for Christmas and Easter", 3)
s = replace_in_block(
    s, "F167",
    "The Orthodox churches that use the Julian calendar still celebrate on January 7.",
    """The Orthodox churches that use the Julian calendar still celebrate Christmas on January 7. The same calendar split applies to Easter: the Orthodox calculate it using the Julian calendar and the older paschal rules, so it usually falls on a different Sunday from the Western Easter.""",
)
save("08-unplaced.md", s)
print("spare done")

# ---------------- extras ----------------
s = load("09-extras-quarantine.md")
s = retitle(s, "F169", "The Library of Alexandria was destroyed by budget cuts, not a fire", 3)
s = retitle(s, "F170", "The Romans didn't have toilet paper -- they had a public sponge on a stick", 3)
save("09-extras-quarantine.md", s)
print("extras done")
