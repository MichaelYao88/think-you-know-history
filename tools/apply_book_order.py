#!/usr/bin/env python3
"""Apply the curated light-book order and expand F065/F138."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MS = ROOT / "manuscript"

# ---------- F065: Enheduanna ----------
p = MS / "03-ch6-7.md"
s = p.read_text(encoding="utf-8")
old = """She was the daughter of Sargon of Akkad, the king who built the first empire. He appointed her high priestess of the moon god Nanna at Ur, a political as well as religious role. She wrote hymns and poems, including "The Exaltation of Inanna," in which she speaks in the first person about her own exile and return.

Her works were copied and recopied for centuries. A disk found at Ur bears her name and image. She is the earliest named writer, and she was a woman."""
new = """She was the daughter of Sargon of Akkad, the king who built the first empire. He appointed her high priestess of the moon god Nanna at Ur, a political as well as religious role. She wrote hymns and poems, including "The Exaltation of Inanna," in which she speaks in the first person about her own exile and return.

*The Exaltation of Inanna* is a political poem as much as a hymn. She describes the rebel Lugal-Ane driving her from the temple at Ur, her appeal to Inanna for justice, and her restoration. It is one of the earliest works in which a named author speaks in the first person about her own life.

Her works were copied and recopied for centuries. The alabaster Disk of Enheduanna, found at Ur and now in the Penn Museum, bears her name and image. She is the earliest named writer, and she was a woman."""
assert old in s
s = s.replace(old, new, 1)
s = s.replace(
    "*Receipt: Enheduanna, The Exaltation of Inanna; J. R. Roberts, The Earliest Semitic Pantheon; British Museum.*",
    "*Receipt: Enheduanna, The Exaltation of Inanna; J. R. Roberts, The Earliest Semitic Pantheon; Penn Museum.*",
    1,
)
p.write_text(s, encoding="utf-8")
print("F065 expanded")

# ---------- F138: Second Temple ----------
p = MS / "07-receipts.md"
s = p.read_text(encoding="utf-8")
anchor = """Archaeology has found inscriptions mentioning "Yahweh and his Asherah," suggesting a consort or cult symbol. The Hebrew Bible itself contains traces of a broader pantheon — "the divine council," "the sons of God," the gods of the nations. Early Israelites worshipped Yahweh as their national god, not necessarily as the only god."""
addition = anchor + """

This is why the early Torah can mention other gods as real presences, while later books written in the Second Temple period, hundreds of years later, increasingly treat them as idols or as nothing. The Second Temple was the Jerusalem temple rebuilt after the Babylonian exile, completed around 516 BCE; it stood until the Romans destroyed it in 70 CE. The Judaism that took shape around it was more strictly monotheistic."""
assert anchor in s
s = s.replace(anchor, addition, 1)
p.write_text(s, encoding="utf-8")
print("F138 expanded")

# ---------- BOOK_ORDER ----------
BOOK_ORDER = [
    # Opening
    "F080", "F159", "F007", "F015", "F152", "F038", "F005", "F037",
    "F065", "F177", "F184", "F176", "F001", "F002",
    # Money and the ancient world
    "F003", "F004", "F006", "F008", "F009", "F010", "F011", "F012",
    "F013", "F014", "F050", "F051", "F052", "F053",
    # Food and words
    "F016", "F017", "F018", "F019", "F020", "F021", "F022", "F023",
    "F024", "F025", "F027", "F028", "F029", "F031", "F032", "F033",
    "F034", "F035", "F039", "F178", "F179", "F180", "F181", "F182",
    # School was wrong
    "F183", "F185", "F040", "F041", "F042", "F043", "F045", "F046",
    "F047", "F048", "F049", "F055", "F056", "F058", "F059", "F061",
    "F063", "F064",
    # The body
    "F066", "F067", "F068", "F069", "F070",
    # America
    "F071", "F072", "F073", "F076", "F078", "F079", "F081", "F082",
    "F083", "F085", "F086", "F087", "F088", "F089", "F090", "F091",
    "F092", "F093", "F094", "F095", "F096", "F097", "F147", "F148",
    "F149", "F150", "F151", "F153", "F154", "F155", "F156", "F157",
    "F160", "F161",
    # Belief and the modern world
    "F158", "F162", "F163", "F164", "F167", "F168",
]

p = ROOT / "tools" / "build_site.py"
s = p.read_text(encoding="utf-8")
marker = 'TAG_EXTRAS = {'
assert marker in s
block = "BOOK_ORDER = [\n" + "".join(f'    "{c}",\n' for c in BOOK_ORDER) + "]\n\n"
s = s.replace(marker, block + marker, 1)

old_reorder = '''    # Reading order: keep the normal run, then the back-of-book material.
    ordered = []
    for book in ["stocking", "receipts", "spare", "extras"]:
        group = [f for f in all_facts if f["book"] == book]
        def is_back(f):
            return f["code"] in FILLER_CODES or f["code"] in MOVE_TO_BACK or "filler" in f["tags"]
        normal = [f for f in group if not is_back(f)]
        back = [f for f in group if is_back(f)]
        ordered.extend(normal + back)
    all_facts = ordered'''
new_reorder = '''    # Reading order: the curated light book first, then the remaining facts,
    # then everything tagged filler at the very end.
    book_index = {code: i for i, code in enumerate(BOOK_ORDER)}
    light = [f for f in all_facts if f["code"] in book_index]
    light.sort(key=lambda f: book_index[f["code"]])
    rest = [f for f in all_facts if f["code"] not in book_index
            and f["code"] not in FILLER_CODES and "filler" not in f["tags"]]
    filler = [f for f in all_facts if f["code"] in FILLER_CODES or "filler" in f["tags"]]
    all_facts = light + rest + filler'''
assert old_reorder in s
s = s.replace(old_reorder, new_reorder, 1)
p.write_text(s, encoding="utf-8")
print("BOOK_ORDER added:", len(BOOK_ORDER))
