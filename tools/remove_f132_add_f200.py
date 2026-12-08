#!/usr/bin/env python3
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MS = ROOT / "manuscript"

p = MS / "07-receipts.md"
s = p.read_text(encoding="utf-8")

# Remove the Agent Orange block, from its heading up to the next fact heading.
start = s.index("### R19. Agent Orange\n<!-- code: F132 -->")
end = s.index("### R20. Tiger Force", start)
s = s[:start] + s[end:]

new_fact = """### R22. American and Australian soldiers raped Japanese women during the occupation
<!-- code: F200 -->

When Allied troops landed in Japan in August 1945, the Japanese government set up the Recreation and Amusement Association, a system of brothels staffed by women who were told they would protect ordinary women from the occupiers. The brothels were closed in early 1946. Rapes continued.

The record is fullest for the British Commonwealth Occupation Force, which included Australian, British, Indian, and New Zealand troops. Its officer in charge of official reports recorded 57 convictions for rape between May 1946 and December 1947, and 23 more between January 1948 and September 1951. No figures survive for the first three months of the occupation. The Australian historian Robin Gerster argues that the official numbers understate the crime: Japanese police often did not forward reports, penalties were light, and Australian courts sometimes quashed convictions. A Japanese prostitute in Kure recalled that Australian soldiers dragged young women into jeeps and took them into the hills; a policeman asked her and other women to work as a "firebreak" so that other women would not be raped.

Allan Clifton, an Australian officer who served as an interpreter and criminal investigator, described a hospital in Hiroshima where a Japanese girl lay unconscious after being raped by twenty Australian soldiers. He also described a court-martial that sentenced a man to ten years for rape, only for the conviction to be quashed in Australia for insufficient evidence.

Estimates for US troops vary by orders of magnitude. John Dower put the rate at about 40 rapes and assaults a day while the brothels operated, rising to about 330 a day after they closed. Fujime Yuki estimated that at least 3,500 women were raped in the first month. Japanese police recorded 1,548 reported cases over the whole occupation, from 301 in 1946 to 54 in 1952. Brian Walsh argues that these reported figures show rape was uncommon and that claims of mass rape are not supported by the documents. Liam Thomas Edwards and others reply that censorship, underreporting, and military suppression make the recorded numbers a floor, not a count.

The occupation authorities censored the Japanese press from September 1945 and restricted coverage of crimes by Allied personnel. That makes the surviving statistics hard to interpret, and it is why the scholarly estimates diverge so widely. What the record does show is that the victims were mostly Japanese women, the perpetrators were occupiers, and the paperwork was controlled by the occupying army.

*Receipt: Takemae and Ricketts, The Allied Occupation of Japan; Robin Gerster, Travels in Atomic Sunshine; Allan Clifton, Time of Fallen Blossoms, 1951; John Dower, Embracing Defeat; Fujime Yuki; Brian Walsh, The "Rape" of Japan, 2024; Liam Thomas Edwards, 2021.*

"""

marker = "### R23. Grant and Lincoln on the Mexican War"
assert marker in s
s = s.replace(marker, new_fact + marker, 1)
p.write_text(s, encoding="utf-8")
print("F132 removed; F200 added")

# BOOK_ORDER: remove F132, insert F200 immediately after F134.
p = ROOT / "tools" / "build_site.py"
s = p.read_text(encoding="utf-8")
m = re.search(r"BOOK_ORDER = \[(.*?)\n\]", s, re.S)
order = re.findall(r'"(F\d+)"', m.group(1))
assert "F132" in order and "F200" not in order
order.remove("F132")
idx = order.index("F134")
order.insert(idx + 1, "F200")
assert len(order) == len(set(order))
block = "BOOK_ORDER = [\n" + "".join(f'    "{c}",\n' for c in order) + "]"
s = s[:m.start()] + block + s[m.end():]
p.write_text(s, encoding="utf-8")
print("BOOK_ORDER updated; count", len(order))
