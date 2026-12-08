#!/usr/bin/env python3
import re
from pathlib import Path

# ---------- F163: Revelation ----------
p = Path("manuscript/08-unplaced.md")
s = p.read_text(encoding="utf-8")

m = re.search(r"### S12\..*?(?=\n### |\Z)", s, re.S)
if not m:
    raise SystemExit("MISS: S12 block")

new = """### S12. The Book of Revelation wasn't a prediction about the future... until 1830

Most of the New Testament expects the end soon, but Revelation is not a coded timetable for our own headlines. It is a first-century text aimed at Rome.

John wrote it near the end of the first century, probably from Patmos, to communities under pressure from the empire. Apocalyptic literature was a genre: visions, beasts, and numbers standing in for political powers. "Babylon" meant Rome; the seven hills are Rome's; 666 is probably Nero. The point was to tell persecuted Christians that the empire which seemed eternal would fall.

For most of Christian history, readers applied it to their own world — usually to the papacy. The Reformers were sure the beast was Rome's church. That reading made Revelation a weapon in the Reformation.

The future-forecast version came later. In 1585 the Jesuit Francisco Ribera, working for the Counter-Reformation, argued that most of Revelation described a still-future Antichrist. That took the pope out of the text. His reading stayed marginal for centuries.

Then, around 1830, John Nelson Darby — an Anglo-Irish clergyman and a founder of the Plymouth Brethren — built it into a system: dispensations, a secret rapture, a future seven-year tribulation, a literal millennium. Darby's dispensationalism turned Revelation into a timeline.

It crossed the Atlantic and became American evangelical common sense — through the Scofield Reference Bible (1909), Moody Bible Institute, Dallas Theological Seminary, Hal Lindsey's *The Late Great Planet Earth* (1970), and the *Left Behind* novels. The "Antichrist is alive now" genre is a nineteenth-century import, not the original reading.

*Receipt: Revelation scholarship; Francisco Ribera, 1585; John Nelson Darby, dispensational writings, 1830s; Scofield Reference Bible, 1909.*
"""

s = s[: m.start()] + new + s[m.end():]
p.write_text(s, encoding="utf-8")
print("revelation done")

# ---------- F075: what happened to the enslaved ----------
addition = """
Freedom did not come all at once. Under the apprenticeship system that ran from 1834 to 1838, most formerly enslaved people in the Caribbean were forced to keep working for their former owners — unpaid, up to 45 hours a week — as "apprentices." The planters kept a cheap labour force and the compensation; the freedpeople got neither land nor money.

When full freedom came in 1838, many stayed on the plantations as wage labourers because there was no land to buy. Others pooled their savings and bought land together, founding "free villages" — in Jamaica, Baptist congregations raised money to purchase estates and settle families on them. In some colonies, planters replaced the freedpeople with indentured labourers from India and China.

So the compensation did not just reward the owners. It shaped what freedom looked like for the people they had owned.
"""

p2 = Path("manuscript/04-ch8-9.md")
s2 = p2.read_text(encoding="utf-8")
anchor = 'The enslaved received nothing.\n'
if anchor not in s2:
    raise SystemExit("MISS: F075 anchor")
s2 = s2.replace(anchor, anchor + addition, 1)
p2.write_text(s2, encoding="utf-8")
print("f075 done")

# ---------- keep the receipts version in sync ----------
p3 = Path("manuscript/07-receipts.md")
s3 = p3.read_text(encoding="utf-8")
old3 = """The Act also imposed a period of "apprenticeship" on the freed people — a transition that looked a lot like forced labour. It was abolished early, in 1838, after protests."""
new3 = """The Act also imposed a period of "apprenticeship" on the freed people — a transition that looked a lot like forced labour. From 1834 to 1838, most of the formerly enslaved in the Caribbean worked unpaid for their former owners, up to 45 hours a week. It was abolished early, in 1838, after protests.

When full freedom came, many stayed on the plantations as wage labourers because there was no land to buy. Others pooled their savings and bought land together, founding "free villages." In some colonies, planters replaced them with indentured labourers from India and China. The compensation shaped what freedom looked like for the people who received none of it."""
if old3 not in s3:
    raise SystemExit("MISS: receipts apprenticeship paragraph")
s3 = s3.replace(old3, new3, 1)
p3.write_text(s3, encoding="utf-8")
print("receipts done")
