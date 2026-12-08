#!/usr/bin/env python3
"""Batch 2: merge and expand F122, F124, F127, F129, F133, F134."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MS = ROOT / "manuscript"

def load(fn):
    return (MS / fn).read_text(encoding="utf-8")

def save(fn, s):
    (MS / fn).write_text(s, encoding="utf-8")

def block(s, code, level=3):
    pat = re.compile(rf"(?ms)^{'#'*level} [^\n]*\n<!-- code: {code} -->\n.*?(?=^{'#'*level} |\Z)")
    m = pat.search(s)
    if not m:
        raise SystemExit(f"MISS block {code}")
    assert f"<!-- code: {code} -->" in m.group(0)[:300], f"WRONG START {code}"
    return m

def replace_block(s, code, new, level=3):
    m = block(s, code, level)
    return s[:m.start()] + new.strip() + "\n\n" + s[m.end():]

def remove_block(s, code, level=3):
    m = block(s, code, level)
    return s[:m.start()] + s[m.end():]

s = load("07-receipts.md")

# ---------------- F122 + F123 ----------------
f122 = """### R9. The Gas Company BP hides a crazy past
<!-- code: F122 -->

The CIA and British intelligence organised a coup against Prime Minister Mohammad Mossadegh after he nationalised the oil industry. The company he nationalised became BP.

Mossadegh had nationalised the Anglo-Iranian Oil Company in 1951. Britain imposed an embargo and pressured other countries to follow. The economy collapsed. The CIA and MI6 funded protests, bribed officials, and helped install General Fazlollah Zahedi.

The operation was planned in 1952–53. Kermit Roosevelt, the CIA officer on the ground, ran a campaign of bribes, newspaper plants, and street demonstrations. The Shah, who had fled to Rome, returned. Mossadegh was arrested and tried.

The company began as the Anglo-Persian Oil Company in 1909, after William Knox D'Arcy won a concession from the Persian shah in 1901. The British government bought a controlling stake in 1914, partly to secure oil for the Royal Navy. It became Anglo-Iranian in 1935. After Mossadegh nationalised it and the 1953 coup reversed that, it was reorganised in 1954 as a consortium — British Petroleum held 40%, other majors split the rest, and Iran got a share of the revenue. The name "British Petroleum" dates from that settlement.

The coup restored the Shah's autocratic rule for 26 years. It became a founding grievance of the 1979 revolution. The company's history is the coup in corporate form.

*Receipt: CIA documents released 2013; Malcolm Byrne, ed., The CIA in Iran; BP corporate history; D'Arcy concession, 1901; 1954 consortium agreement.*"""
s = replace_block(s, "F122", f122)
s = remove_block(s, "F123")
print("F122+F123 done")

# ---------------- F124 + F125 ----------------
f124 = """### R11. Guatemala, 1954
<!-- code: F124 -->

The CIA overthrew elected president Jacobo Árbenz after his land reform took unused land from the United Fruit Company. The operation was code-named PBSuccess.

Árbenz's Decree 900 in 1952 expropriated unused land and distributed it to peasants. United Fruit lost about 400,000 acres; the compensation was based on the company's own tax valuation, which it had undervalued. The company lobbied Washington. The Eisenhower administration saw a Soviet foothold.

United Fruit was not a small player. By 1950 its annual profits were about $65 million — roughly twice the revenue of the Guatemalan government — and it was the largest landowner in the country. Its record included the 1928 Banana Massacre in Colombia, where the army killed hundreds of striking workers after the company called in the state.

The CIA spent a few million dollars, trained a small exile force under Castillo Armas, ran a radio propaganda campaign, and bombed the capital. Árbenz resigned in June 1954. Castillo Armas took power, reversed the land reform, and the country slid into a civil war that killed about 200,000 people.

The war pitted the military and paramilitary groups against leftist guerrillas and, often, Mayan villages. The worst violence came in the late 1970s and early 1980s, when the army burned villages and massacred civilians. A UN truth commission found that the state committed acts of genocide against the Maya. In 1999, President Bill Clinton said US support for the Guatemalan military had been "wrong."

The coup was the first chapter, not the last. The banana company was a foreign policy actor.

*Receipt: CIA declassified history; PBSuccess files; Nick Cullather, Secret History; UN truth commission, 1999; United Fruit annual reports.*"""
s = replace_block(s, "F124", f124)
s = remove_block(s, "F125")
print("F124+F125 done")

# ---------------- F127 + F128 ----------------
f127 = """### R13. Chile, 1973
<!-- code: F127 -->

The military overthrew Salvador Allende on 11 September 1973 — "the other 9/11" to some Latin Americans. Under Pinochet, commissions documented more than 3,000 killed or disappeared and tens of thousands tortured.

Allende was a democratically elected socialist. The Nixon administration opposed him. According to CIA Director Richard Helms's handwritten notes, Nixon ordered the CIA to "make the economy scream" after Allende won the 1970 election. The CIA funded opposition parties, propaganda, and strikes; the goal was to make Chile ungovernable. The coup installed General Augusto Pinochet, who ruled until 1990.

The stadium in Santiago became a detention and torture centre. Víctor Jara, a folk singer and theatre director, was arrested the day after the coup and held in Estadio Chile. Soldiers beat him for days, smashed his hands with a rifle butt, and shot him 44 times. He was 40. His case was still being prosecuted half a century later.

The date is a coincidence. The memory is not.

*Receipt: Rettig and Valech reports; Helms notes, declassified; US Senate Church Committee report; Chilean court records on Víctor Jara.*"""
s = replace_block(s, "F127", f127)
s = remove_block(s, "F128")
print("F127+F128 done")

# ---------------- F129 ----------------
f129 = """### R15. The top 3 leaders that stole the most money all have one thing in common
<!-- code: F129 -->

Marcos, Mobutu, and Suharto are consistently at the top of lists of leaders who stole the most. All three were US-backed.

Ferdinand Marcos of the Philippines, Mobutu Sese Seko of Zaire, and Suharto of Indonesia each presided over systems of patronage and plunder. Estimates vary wildly: Marcos is often put at $5–10 billion, Mobutu at around $5 billion, Suharto at $15–35 billion.

The common thread is Washington. Mobutu came to power in a 1965 coup with CIA backing, after the US had helped remove Patrice Lumumba. Suharto took power in 1965–66 in an anti-communist purge that the US backed; the US Embassy supplied lists of Communist Party members to the Indonesian military. Marcos was elected in 1965, declared martial law in 1972, and kept US support until 1986.

In each case, Cold War loyalty mattered more than democracy. The theft was tolerated because the regime was on the right side of the Cold War.

*Receipt: Transparency International; declassified US Embassy cables on Indonesia, 2017; US congressional records on the Philippines; estimates vary widely.*"""
s = replace_block(s, "F129", f129)
print("F129 done")

# ---------------- F133 testimony ----------------
m = block(s, "F133")
b = m.group(0)
old = """The Winter Soldier hearings were organised by Vietnam Veterans Against the War. Veterans testified about atrocities they had committed or witnessed, including the rape and killing of Vietnamese women and children. John Kerry testified before the Senate. The testimony was public; the accountability was not. Mainstream coverage was limited, and the hearings did not become a national scandal in the way My Lai did."""
new = """The Winter Soldier hearings were organised by Vietnam Veterans Against the War. Veterans testified about atrocities they had committed or witnessed, including the rape and killing of Vietnamese women and children. One veteran described a patrol entering a village: the villagers tried to hide the young girls, the soldiers found one in a basement bomb shelter, took her out, and raped her in front of her family and the village. "She was taken out, raped by six or seven people in front of her family, in front of us and the villagers," he testified. "This wasn't just one incident; this was just the first one I can remember. I know of 10 or 15 such incidents at least."

The Army's own Tiger Force files include an incident in which a young mother was drugged, raped, and then executed. John Kerry testified before the Senate. The testimony was public; the accountability was not. Mainstream coverage was limited, and the hearings did not become a national scandal in the way My Lai did."""
assert old in b
b = b.replace(old, new, 1)
s = s[:m.start()] + b + s[m.end():]
print("F133 done")

# ---------------- F134 quote and propaganda ----------------
m = block(s, "F134")
b = m.group(0)
old = """J. Robert Lilly estimates about 3,500 cases of rape by US soldiers in France during the liberation. It is documented history, not a claim about national character."""
new = """J. Robert Lilly estimates about 3,500 cases of rape by US soldiers in France during the liberation. It is documented history, not a claim about national character.

A local saying in Normandy put it bluntly: "When the Germans came, we told the men to hide. But when the Americans came, we had to hide the women."

Mary Louise Roberts's *What Soldiers Do* shows how American propaganda helped create the atmosphere. *Life* magazine described France as "a tremendous brothel inhabited by 40 million hedonists." *Stars and Stripes* printed suggestive French phrases. Army guidebooks sold the war as a sexual adventure. The message was that French women were available; the reality included thousands of rapes."""
assert old in b
b = b.replace(old, new, 1)
s = s[:m.start()] + b + s[m.end():]
print("F134 done")

save("07-receipts.md", s)
print("saved")
