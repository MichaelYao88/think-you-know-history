#!/usr/bin/env python3
from pathlib import Path

# ---------- F038 ----------
p = Path("manuscript/01b-words.md")
s = p.read_text(encoding="utf-8")
old = """In 1880, Irish tenants in County Mayo organised a campaign of shunning against Charles Boycott, a land agent for Lord Erne. Boycott refused to reduce rents, and the Land League told neighbours to cut him off: no labour, no service, no conversation.

The campaign worked. Boycott's name became the word for the tactic, and it spread to other languages. He is one of the few people whose name became a verb because his neighbours refused to speak to him."""
new = """In 1880, Irish tenants in County Mayo organised a campaign of shunning against Charles Boycott, a land agent for Lord Erne. Boycott refused to reduce rents, and the Land League told neighbours to cut him off: no labour, no service, no conversation. Shops in Ballinrobe stopped serving him; his blacksmith, laundress, and postman were warned off; even his twelve-year-old messenger was stopped on the road.

It worked. Boycott wrote to *The Times* in October 1880 that "my ruin is openly avowed as the object of the Land League unless I throw up everything and leave the country." He said he could hardly desert Lord Erne and that his own property was sunk in the estate. The government sent fifty Orangemen from Ulster to harvest his crops, protected by a regiment of Hussars and more than 1,000 constables. The operation cost about £10,000 to save about £500 of crops. Boycott left Ireland on 1 December 1880.

He did not go quietly. He later sought compensation from Gladstone, claiming he had lost £6,000. The campaign made him the verb: to boycott. It also strengthened the Land League and helped push land reform onto the British agenda. Boycott's own view was that he had been ruined by a conspiracy; the tenants' view was that they had found a weapon that worked."""
assert old in s
s = s.replace(old, new, 1)

# ---------- F184 ----------
s = s.replace(
    "## Yankee means \"John Cheese\" — the folk etymology",
    "## Yankee means \"John Cheese\"",
    1,
)
old2 = """One old story says *Yankee* comes from "John Cheese" — a Dutch insult for English settlers, *Jan Kees* (John Cheese). It is a good story, but the etymology is disputed. The more accepted explanations trace *Yankee* to Dutch *Janke* ("Little Jan") or *Jan Kees*, a nickname for Dutch colonists that English speakers applied to New Englanders. The "cheese" part is folk etymology, not settled fact."""
new2 = """One popular theory says *Yankee* comes from "John Cheese" — a Dutch insult for English settlers, *Jan Kees* (John Cheese). It is a popular story, but there are other explanations. The more accepted ones trace *Yankee* to Dutch *Janke* ("Little Jan") or *Jan Kees*, a nickname for Dutch colonists that English speakers applied to New Englanders; another derives it from a Native American pronunciation of "English." The "cheese" part is folk etymology, not settled fact."""
assert old2 in s
s = s.replace(old2, new2, 1)
p.write_text(s, encoding="utf-8")
print("F038 and F184 updated")

# ---------- F176 ----------
p = Path("manuscript/01-ch1-2.md")
s = p.read_text(encoding="utf-8")
old3 = """Buffett married Susan Thompson in 1952. In 1977 she moved to San Francisco and introduced him to Astrid Menks, a waitress at a French café, who became his companion. Susan and Astrid were friendly; Susan reportedly approved of the arrangement, and the three sent Christmas cards signed "Warren, Susan and Astrid." Buffett married Astrid in 2006, after Susan died."""
new3 = """Buffett married Susan Thompson in 1952. In 1977 she moved to San Francisco and introduced him to Astrid Menks, a waitress at a French café, who became his companion. Susan and Astrid were friendly; Susan reportedly approved of the arrangement. The three sent Christmas cards together, signed "Warren, Susan and Astrid." Buffett married Astrid in 2006, after Susan died."""
assert old3 in s
s = s.replace(old3, new3, 1)
p.write_text(s, encoding="utf-8")
print("F176 updated")

# ---------- swap F002 and F001 in BOOK_ORDER ----------
p = Path("tools/build_site.py")
s = p.read_text(encoding="utf-8")
old4 = '''    "F065", "F177", "F184", "F176", "F001", "F002",'''
new4 = '''    "F065", "F177", "F184", "F176", "F002", "F001",'''
assert old4 in s
s = s.replace(old4, new4, 1)
p.write_text(s, encoding="utf-8")
print("BOOK_ORDER swapped")
