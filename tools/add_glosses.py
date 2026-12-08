#!/usr/bin/env python3
"""Add inline glosses for the 60 audited terms."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MS = ROOT / "manuscript"
FILES = [
    "01-ch1-2.md", "01b-words.md", "02-ch3-5.md", "03-ch6-7.md",
    "04-ch8-9.md", "04b-filler.md", "07-receipts.md",
    "08-unplaced.md", "09-extras-quarantine.md",
]

# (code, old, new)
EDITS = [
    ("F080", "pokies in pubs", "pokies (poker machines) in pubs"),
    ("F080", "with the punt", "with the punt (betting)"),

    ("F015", "a Japanese senbei-style cracker", "a Japanese senbei (rice cracker)-style cracker"),

    ("F005", "22 bottles of porter", "22 bottles of porter (a dark beer)"),

    ("F038", "the Land League told neighbours", "the Land League (an Irish tenant-farmers' movement) told neighbours"),

    ("F065", "her appeal to Inanna for justice", "her appeal to Inanna (the Sumerian goddess of love and war) for justice"),
    ("F065", "an Akkadian princess", "a princess of the Akkadian Empire"),

    ("F002", "He studied under Benjamin Graham at Columbia", "He studied under Benjamin Graham (the father of value investing) at Columbia"),

    ("F003", "the concentration of resource rents", "the concentration of resource rents (profits from extracting oil, gas, and minerals)"),

    ("F004", "On his hajj in 1324", "On his hajj (the pilgrimage to Mecca) in 1324"),
    ("F004", "Mansa Musa's wealth", "Mansa (king of Mali) Musa's wealth"),

    ("F008", "re-carved cartouches", "re-carved cartouches (oval frames around royal names)"),
    ("F008", "a high priest of Ptah", "a high priest of Ptah (the creator god of Memphis)"),

    ("F010", "For the whole life of the Old Kingdom", "For the whole life of the Old Kingdom (Egypt's pyramid-building age, c. 2700–2200 BCE)"),

    ("F012", "there were already dons in Oxford", "there were already dons (college teachers) in Oxford"),

    ("F014", "Skylab, the shuttle, satellites", "Skylab (America's first space station), the shuttle, satellites"),

    ("F017", "a Hunan tangerine-chicken dish and General Tso's chicken", "a Hunan tangerine-chicken dish and General Tso's chicken (a sweet-spicy American-Chinese dish)"),

    ("F020", "Atatürk personally ordered", "Atatürk (Turkey's founding president) personally ordered"),

    ("F021", "During the Reign of Terror, 1793-94", "During the Reign of Terror (the 1793–94 mass-execution phase of the French Revolution)"),
    ("F021", "under Mitterrand", "under Mitterrand (François Mitterrand, president 1981–95)"),
    ("F021", "broken on the wheel", "broken on the wheel (an execution that shattered the limbs)"),

    ("F024", "Hokkien Chinese kê-tsiap", "Hokkien (a southern Chinese dialect) kê-tsiap"),

    ("F041", "a vague line by William James", "a vague line by William James (the psychologist-philosopher)"),

    ("F051", "The Achaemenid Empire allowed", "The Achaemenid (Persian) Empire allowed"),
    ("F051", "chosen by the god Ahura Mazda", "chosen by the god Ahura Mazda (the Zoroastrian supreme god)"),

    ("F056", "under the Algiers Accords", "under the Algiers Accords (the Algeria-brokered 1981 deal)"),

    ("F064", "She founded al-Qarawiyyin in Fez in 859.", "Fatima al-Fihri founded al-Qarawiyyin in Fez in 859."),

    ("F068", "magnetoreception", "magnetoreception (the sense of magnetic fields)"),

    ("F069", "it lowers SHBG", "it lowers SHBG (sex hormone-binding globulin)"),

    ("F071", "the Strategic Bombing Survey's claim", "the Strategic Bombing Survey's claim (the US postwar survey of bombing effectiveness)"),
    ("F071", "Asada and Frank argue", "Asada and Frank (two historians who contest Hasegawa) argue"),

    ("F072", "Ha-Joon Chang and the dependency school", "Ha-Joon Chang and the dependency school (the view that rich countries keep poor ones dependent)"),
    ("F072", "Iran in 1953, Guatemala in 1954, Chile in 1973", "Iran in 1953, Guatemala in 1954, Chile in 1973 (all US-backed coups)"),

    ("F073", "The \"Lost Cause\" was a later campaign", "The \"Lost Cause\" (the romanticized \"noble South\" myth) was a later campaign"),
    ("F073", "during the Jim Crow era", "during the Jim Crow era (legally enforced racial segregation)"),

    ("F079", "more protein, less stunting", "more protein, less stunting (growth impairment from malnutrition)"),

    ("F088", "banned by the Montreal Protocol", "banned by the Montreal Protocol (the 1987 ozone treaty)"),

    ("F090", "the FBI's ViCAP database", "the FBI's ViCAP (Violent Criminal Apprehension Program) database"),

    ("F091", "Tin Pan Alley publishers", "Tin Pan Alley (New York's sheet-music publishing district) publishers"),

    ("F092", "US funded the Contras", "US funded the Contras (anti-Sandinista rebels)"),
    ("F092", "The OAS fraud claim", "The OAS (Organization of American States) fraud claim"),

    ("F094", "goes back to the Talmud", "goes back to the Talmud (the rabbinic compendium of Jewish law)"),

    ("F095", "early-2025 DOGE cuts to USDA's APHIS", "early-2025 DOGE (Department of Government Efficiency) cuts to USDA's APHIS (Animal and Plant Health Inspection Service)"),

    ("F138", "Israelite religion was henotheistic", "Israelite religion was henotheistic (worshipping one god while accepting others exist)"),
    ("F138", "When Cyrus allowed them", "When Cyrus (the Persian king who took Babylon in 539 BCE) allowed them"),

    ("F140", "a member of the divine council", "a member of the divine council (the heavenly assembly around Yahweh)"),
    ("F140", "led by Belial", "led by Belial (a leader of the spirits of darkness)"),

    ("F142", "including Papyrus 66, Papyrus 75, Sinaiticus, and Vaticanus", "including Papyrus 66, Papyrus 75, Sinaiticus, and Vaticanus (the oldest surviving New Testament manuscripts)"),

    ("F144", "In a letter to Wilhelm Fliess in 1897", "In a letter to Wilhelm Fliess (Freud's friend and confidant) in 1897"),

    ("F146", "The Byzantine Christ Pantocrator", "The Byzantine Christ Pantocrator (\"Ruler of All,\" the stern bearded icon type)"),

    ("F149", "the war on drugs, mandatory minimums", "the war on drugs, mandatory minimums (fixed minimum sentences set by statute)"),

    ("F150", "a deputy US marshal in Indian Territory", "a deputy US marshal in Indian Territory (the federal territory that became Oklahoma)"),

    ("F153", "The Knights of Columbus lobbied", "The Knights of Columbus (a Catholic fraternal-benefit society) lobbied"),

    ("F163", "a founder of the Plymouth Brethren", "a founder of the Plymouth Brethren (a strict evangelical Protestant movement)"),
    ("F163", "a literal millennium", "a literal millennium (Christ's thousand-year reign)"),

    ("F167", "calculated from the date of the Annunciation", "calculated from the date of the Annunciation (the announcement of Jesus's conception, 25 March)"),
    ("F167", "Another ties it to Saturnalia", "Another ties it to Saturnalia (a Roman midwinter festival)"),

    ("F180", "the Taíno hurakán", "the Taíno (pre-Columbian Caribbean people) hurakán"),

    ("F182", "pulled during the Rath Yatra", "pulled during the Rath Yatra (the annual chariot festival at Puri)"),

    ("F185", "is a Gullah word", "is a Gullah (Sea Islands African American creole) word"),
]

def block(text, code):
    level = 3 if any(l.startswith("### ") for l in text.splitlines()) else 2
    pat = re.compile(rf"(?ms)^{'#'*level} [^\n]*\n<!-- code: {code} -->\n.*?(?=^#{{1,{level}}} |\Z)")
    m = pat.search(text)
    return m

missing = []
for code, old, new in EDITS:
    found = False
    for fn in FILES:
        p = MS / fn
        s = p.read_text(encoding="utf-8")
        m = block(s, code)
        if not m:
            continue
        b = m.group(0)
        if old not in b:
            continue
        b2 = b.replace(old, new, 1)
        p.write_text(s[:m.start()] + b2 + s[m.end():], encoding="utf-8")
        found = True
        break
    if not found:
        missing.append((code, old))

print("applied", len(EDITS) - len(missing), "of", len(EDITS))
for code, old in missing:
    print("MISS", code, "::", old)
