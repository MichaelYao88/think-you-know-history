#!/usr/bin/env python3
from pathlib import Path

P = Path("manuscript/07-receipts.md")
s = P.read_text(encoding="utf-8")

REPL = []

REPL.append((
"""The Slavery Abolition Act of 1833 freed about 800,000 enslaved people. It also paid about £20 million — roughly 40% of government spending — to about 46,000 slave owners, as compensation for their "property." The enslaved received nothing.

The debt was refinanced into government bonds and not fully settled until 2015.

*Receipt: UK Treasury records; UCL Legacies of British Slave-ownership.*""",
"""The Slavery Abolition Act of 1833 freed about 800,000 enslaved people. It also paid about £20 million — roughly 40% of annual government spending — to about 46,000 slave owners, as compensation for their "property." The enslaved received nothing.

The money was not paid in cash from the treasury. The government borrowed it, largely from the Rothschild family, and issued bonds. The compensation records are still searchable: the UCL Legacies of British Slave-ownership database lists the owners, the estates, and the amounts. Some of the families are still prominent.

The Act also imposed a period of "apprenticeship" on the freed people — a transition that looked a lot like forced labour. It was abolished early, in 1838, after protests.

The debt was refinanced and not fully settled until 2015. British taxpayers were still paying for the abolition of slavery within the lifetime of most people reading this.

*Receipt: UK Treasury records; UCL Legacies of British Slave-ownership; the 1833 Act."""))

REPL.append((
"""The CIA and British intelligence organised a coup against Prime Minister Mohammad Mossadegh after he nationalised the oil industry. The CIA publicly acknowledged its role in documents released in 2013.

Mossadegh had nationalised the Anglo-Iranian Oil Company in 1951. Britain imposed an embargo and pressured other countries to follow. The economy collapsed. The CIA and MI6 funded protests, bribed officials, and helped install General Fazlollah Zahedi. The Shah, who had fled, returned.

The coup restored the Shah's autocratic rule for 26 years and became a founding grievance of the 1979 revolution.

*Receipt: CIA documents released 2013.*""",
"""The CIA and British intelligence organised a coup against Prime Minister Mohammad Mossadegh after he nationalised the oil industry. The CIA publicly acknowledged its role in documents released in 2013.

Mossadegh had nationalised the Anglo-Iranian Oil Company in 1951. Britain imposed an embargo and pressured other countries to follow. The economy collapsed. The CIA and MI6 funded protests, bribed officials, and helped install General Fazlollah Zahedi.

The operation was planned in 1952–53. Kermit Roosevelt, the CIA officer on the ground, ran a campaign of bribes, newspaper plants, and street demonstrations. The Shah, who had fled to Rome, returned. Mossadegh was arrested and tried.

The coup restored the Shah's autocratic rule for 26 years. It became a founding grievance of the 1979 revolution, and the CIA's own history calls it a blow to Iran's democratic experiment.

*Receipt: CIA documents released 2013; Malcolm Byrne, ed., The CIA in Iran."""))

REPL.append((
"""The Anglo-Iranian Oil Company that Mossadegh nationalised later changed its name. You know it as BP.

It was originally the Anglo-Persian Oil Company, founded in 1909. It became Anglo-Iranian in 1935, then British Petroleum in 1954, after the coup and the settlement that returned Iranian oil to a consortium. The company's history is the history of the coup in corporate form.

*Receipt: corporate history.*""",
"""The Anglo-Iranian Oil Company that Mossadegh nationalised later changed its name. You know it as BP.

It began as the Anglo-Persian Oil Company in 1909, after William Knox D'Arcy won a concession from the Persian shah in 1901. The British government bought a controlling stake in 1914, partly to secure oil for the Royal Navy.

It became Anglo-Iranian in 1935. After Mossadegh nationalised it in 1951 and the 1953 coup reversed that, the company was reorganised in 1954 as a consortium — British Petroleum held 40%, other majors split the rest, and Iran got a share of the revenue. The name "British Petroleum" dates from that settlement.

The company's history is the history of the coup in corporate form.

*Receipt: BP corporate history; D'Arcy concession, 1901; 1954 consortium agreement."""))

REPL.append((
"""According to CIA Director Richard Helms's handwritten notes, Nixon ordered the CIA to squeeze Chile's economy after Allende won the 1970 election.

The notes record Nixon's instructions after a meeting with Helms and Henry Kissinger. The CIA funded strikes, propaganda, and opposition parties. The economy destabilised, and the military moved in.

The phrase is the policy in plain language.

*Receipt: Helms notes, declassified.*""",
"""According to CIA Director Richard Helms's handwritten notes, Nixon ordered the CIA to squeeze Chile's economy after Allende won the 1970 election.

The meeting was on 15 September 1970, in the Oval Office. Helms's notes record Nixon's instructions: "Make the economy scream." The CIA was told to fund opposition parties, propaganda, and strikes. The goal was to make Chile ungovernable before Allende took office.

The CIA had already tried to prevent Allende's inauguration — Track I and Track II, including contacts with Chilean military officers. The economic pressure continued after 1970. Inflation, strikes, and shortages destabilised the country. The military coup came on 11 September 1973.

The phrase is the policy in plain language.

*Receipt: Helms notes, declassified; US Senate Church Committee report."""))

REPL.append((
"""In the 1890s, doctors confronted an epidemic of gonorrhoea in young girls. The alternative to "toilet seats did it" was admitting that white, middle-class fathers were infecting their daughters. So they built the fomite myth — toilet seats, sponges, linens — and kept it as the primary explanation from the 1890s until about 1944.

*Receipt: Sacco, Unspeakable, Johns Hopkins, 2009.*""",
"""In the 1890s, doctors confronted an epidemic of gonorrhoea in young girls. The alternative to "toilet seats did it" was admitting that white, middle-class fathers were infecting their daughters. So they built the fomite myth — toilet seats, sponges, linens — and kept it as the primary explanation from the 1890s until about 1944.

Lynn Sacco's *Unspeakable* (2009) traces the medical literature. Once bacteriology made gonorrhoea diagnosable, doctors could see the infection in girls and in their fathers. Rather than conclude incest, they blamed contaminated objects and "unhygienic" mothers. The myth was applied to white middle-class families; poor, immigrant, and Black families were more often accused directly.

The explanation held until antibiotics made the question less urgent. It is a case study in how a profession can protect itself by protecting the powerful.

*Receipt: Sacco, Unspeakable, Johns Hopkins, 2009.*"""))

REPL.append((
"""The historical Jesus was a Middle Eastern Jew. The blond, blue-eyed image is medieval and Byzantine European iconography.

Early Christian art showed Jesus with dark hair and a beard, in the style of a Mediterranean man. The European image hardened in the Middle Ages and spread with European colonialism. The image is a European self-portrait.

*Receipt: art history; early Christian iconography.*""",
"""The historical Jesus was a Middle Eastern Jew. The blond, blue-eyed image is medieval and Byzantine European iconography.

Early Christian art showed Jesus with dark hair and a beard, in the style of a Mediterranean man. The Byzantine *Christ Pantocrator* — the stern, bearded figure — became the template. In the Renaissance, European artists used local models: pale skin, light hair, Northern European features.

The image hardened in the nineteenth and twentieth centuries. Warner Sallman's *Head of Christ* (1940) was printed in hundreds of millions of copies and became the default American Jesus. Missionaries carried European images around the world.

The image is a European self-portrait.

*Receipt: art history; early Christian iconography; Sallman, Head of Christ, 1940."""))

REPL.append((
"""The Pericope Adulterae (John 7:53–8:11) is absent from the earliest manuscripts. It is a later insertion.

The story of the woman caught in adultery does not appear in the oldest Greek manuscripts. It shows up in later copies, and Augustine complained that it was being added by scribes. It became canonical in the West, but its textual status is disputed.

The most quoted verse is an edit.

*Receipt: textual criticism; earliest Gospel manuscripts.*""",
"""The Pericope Adulterae (John 7:53–8:11) is absent from the earliest manuscripts. It is a later insertion.

The story of the woman caught in adultery does not appear in the oldest Greek manuscripts — including Papyrus 66, Papyrus 75, Sinaiticus, and Vaticanus. It shows up in later copies, often with marks indicating doubt. Augustine complained that it was being added by scribes.

It became canonical in the West and was included in the King James Version. Modern critical editions print it in brackets or in a footnote. Its textual status is disputed, but its absence from the earliest witnesses is not.

The most quoted verse is an edit.

*Receipt: textual criticism; earliest Gospel manuscripts; Augustine, Contra Pelagium."""))

REPL.append((
"""Historians estimate as many as one in four cowboys on the big cattle drives were Black. Many were also Mexican. Hollywood mostly left them out. Bass Reeves, born enslaved, became a deputy US marshal and reportedly arrested thousands.

The estimate is a range. The erasure is not.

*Receipt: Texas cattle-drive scholarship; Bass Reeves records.*""",
"""Historians estimate as many as one in four cowboys on the big cattle drives were Black. Many were also Mexican. Hollywood mostly left them out. Bass Reeves, born enslaved, became a deputy US marshal and reportedly arrested thousands.

The drives ran from Texas to Kansas and beyond between the 1860s and 1880s. Black cowboys worked as trail hands, cooks, and wranglers; some were trail bosses. The work was hard, low-paid, and dangerous.

Bass Reeves was born enslaved in Arkansas, escaped, and became a deputy US marshal in Indian Territory. He worked for decades and was known for disguise and persistence. The "Lone Ranger" connection is a popular claim, not a documented one.

The estimate is a range. The erasure is not.

*Receipt: Texas cattle-drive scholarship; Bass Reeves records; National Cowboy Museum."""))

for old, new in REPL:
    if old not in s:
        print("MISS:", old.splitlines()[0][:80])
    else:
        s = s.replace(old, new, 1)

P.write_text(s, encoding="utf-8")
print("done")
