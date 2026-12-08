#!/usr/bin/env python3
from pathlib import Path

# ---------- titles ----------
p = Path("manuscript/01-ch1-2.md")
s = p.read_text(encoding="utf-8")
s = s.replace(
    "## Turkey is the world's number-one tea drinker per person",
    "## Who drinks the most tea? It's not India, China, or the UK.",
    1,
)
s = s.replace(
    "## The hamburger is German in name and patty, American in sandwich",
    "## Is the Hamburger German or American?",
    1,
)
p.write_text(s, encoding="utf-8")

p = Path("manuscript/04-ch8-9.md")
s = p.read_text(encoding="utf-8")
s = s.replace(
    "## An 18-mile wire around Manhattan lets observant Jews carry things on the Sabbath",
    "## There is an 18-mile wire around Manhattan for one Jewish reason.",
    1,
)
s = s.replace(
    "## The US drops millions of sterilized flies on Panama every week",
    "## Why does the US drop millions of sterilized flies on Panama every week?",
    1,
)
s = s.replace(
    "## Los Angeles hides oil wells inside fake buildings, including one disguised as a synagogue",
    "## There are fake buildings in LA hiding whaaat?",
    1,
)

# ---------- F092 extra cases ----------
anchor = "The debate is usually about three things: whether the target was a democracy, whether the US ran the operation or merely backed it, and whether the result was a coup or a popular uprising."
extra = """Other cases often cited:

| Country, year | Leader | What happened | Why it is debated |
|---|---|---|---|
| Syria, 1949 | Shukri al-Quwatli | CIA-backed coup by Husni al-Za'im | Quwatli was elected; Syria's democracy was fragile and the coup was one of several. |
| Iraq, 1963 | Abd al-Karim Qasim | CIA-backed Ba'ath coup | Qasim was a military ruler, not an elected democrat. |
| Ghana, 1966 | Kwame Nkrumah | CIA-linked military coup | Nkrumah was elected; the coup had domestic support and the US role is debated. |
| Cambodia, 1970 | Norodom Sihanouk | US-backed coup by Lon Nol | Sihanouk was a monarch, not an elected leader. |
| Nicaragua, 1981–90 | Sandinista government | US funded the Contras | The Sandinistas were elected in 1984; Washington saw them as Marxist. |
| Grenada, 1983 | Maurice Bishop | US invasion after a factional coup | Bishop was a revolutionary, not an elected democrat. |
| Panama, 1989 | Manuel Noriega | US invasion | Noriega was a military dictator; the US installed an elected government. |
| Afghanistan, 2001 | Taliban | US invasion | The Taliban were not elected; the US installed a new government. |
| Iraq, 2003 | Saddam Hussein | US invasion | Saddam was a dictator; the US installed a new government. |
| Libya, 2011 | Muammar Gaddafi | US/NATO intervention | Gaddafi was a dictator; the intervention led to state collapse. |

""" + anchor
assert anchor in s
s = s.replace(anchor, extra, 1)
p.write_text(s, encoding="utf-8")
print("titles and F092 done")

# ---------- filler codes ----------
p = Path("tools/build_site.py")
t = p.read_text(encoding="utf-8")
old = '    "F026", "F030", "F044", "F054", "F057", "F060", "F062", "F075",'
new = '    "F026", "F030", "F036", "F044", "F054", "F057", "F060", "F062", "F074", "F075", "F077",'
assert old in t
t = t.replace(old, new, 1)
p.write_text(t, encoding="utf-8")
print("filler codes updated")
