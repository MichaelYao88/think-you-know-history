#!/usr/bin/env python3
from pathlib import Path

def apply(path, pairs):
    p = Path(path)
    s = p.read_text(encoding="utf-8")
    for old, new in pairs:
        if old not in s:
            print("MISS in", path, "::", old.splitlines()[0][:70])
        else:
            s = s.replace(old, new, 1)
    p.write_text(s, encoding="utf-8")

apply("manuscript/07-receipts.md", [
("""J. Robert Lilly estimates about 3,500 cases of rape by US soldiers in France during the liberation. It is documented history, not a claim about national character.

The rapes occurred during the advance after D-Day, often in rural areas. Many were committed by soldiers who were not caught; courts-martial were rare, and punishments were light. Lilly's estimate comes from military records and local archives.

Liberation and occupation can be the same experience.

*Receipt: Lilly, Taken by Force, 2007.*""",
"""J. Robert Lilly estimates about 3,500 cases of rape by US soldiers in France during the liberation. It is documented history, not a claim about national character.

The rapes occurred during the advance after D-Day, often in rural Normandy villages. Many were committed by soldiers who were never caught; courts-martial were rare, and punishments were light. A few men were executed; most were not.

Lilly's estimate comes from military records and local archives. The French cases are part of a wider pattern: where armies are stationed, sexual violence follows, and the record is usually kept by the occupying force.

Liberation and occupation can be the same experience.

*Receipt: Lilly, Taken by Force, 2007.*"""),

("""Ulysses S. Grant, who fought in it, called the Mexican-American War "one of the most unjust ever waged by a stronger against a weaker nation."

Grant served under Zachary Taylor and later wrote that the war was a land grab driven by slavery. The US annexed Texas, provoked a border clash, and took California and the Southwest. Grant's memoirs are one of the most quoted indictments of the war by a participant.

The general who won it condemned it.

*Receipt: Grant, Personal Memoirs.*""",
"""Ulysses S. Grant, who fought in it, called the Mexican-American War "one of the most unjust ever waged by a stronger against a weaker nation."

Grant served under Zachary Taylor in the battles of Palo Alto and Resaca de la Palma, and later under Winfield Scott in the march to Mexico City. He saw the war from the inside. In his memoirs he wrote that the war was a land grab driven by slavery — the annexation of Texas, the border clash, the seizure of California and the Southwest.

The US won every major battle and took half of Mexico. Grant's memoirs are one of the most quoted indictments of the war by a participant.

The general who won it condemned it.

*Receipt: Grant, Personal Memoirs.*"""),

("""Marcos, Mobutu, and Suharto are consistently at the top of Transparency International-style lists of leaders who stole the most. All three were US-backed.

Ferdinand Marcos of the Philippines, Mobutu Sese Seko of Zaire, and Suharto of Indonesia each presided over systems of patronage and plunder. Estimates of their stolen wealth vary wildly — tens of billions in some accounts. All three were Cold War allies.

The list is about theft. The pattern is about sponsorship.

*Receipt: Transparency International; estimates vary widely.*""",
"""Marcos, Mobutu, and Suharto are consistently at the top of Transparency International-style lists of leaders who stole the most. All three were US-backed.

Ferdinand Marcos of the Philippines, Mobutu Sese Seko of Zaire, and Suharto of Indonesia each presided over systems of patronage and plunder. Estimates vary wildly: Marcos is often put at $5–10 billion, Mobutu at around $5 billion, Suharto at $15–35 billion. All three were Cold War allies.

The list is about theft. The pattern is about sponsorship.

*Receipt: Transparency International; estimates vary widely.*"""),

("""He later wrote that Japan was already defeated and that using the bomb was unnecessary.

Eisenhower was Supreme Allied Commander in Europe, not in the Pacific, but he was briefed on the bomb. In *Mandate for Change*, he recalled telling Stimson that Japan was already defeated and that dropping the bomb was unnecessary. His view was moral and military: the surrender was inevitable.

The military consensus was not unanimous.

*Receipt: Eisenhower, Mandate for Change.*""",
"""He later wrote that Japan was already defeated and that using the bomb was unnecessary.

Eisenhower was Supreme Allied Commander in Europe, not in the Pacific, but he was briefed on the bomb. In *Mandate for Change*, he recalled telling Secretary of War Henry Stimson that Japan was already defeated and that dropping the bomb was unnecessary.

His view was moral and military: the surrender was inevitable, and the bomb was not needed to force it. Other commanders disagreed, and the debate is still live.

The military consensus was not unanimous.

*Receipt: Eisenhower, Mandate for Change.*"""),
])

apply("manuscript/04-ch8-9.md", [
("""A Cato Institute analysis of Texas Department of Public Safety data (2015–2019) found legal immigrants had the lowest conviction rates, undocumented immigrants next, and native-born citizens the highest.

It measures convictions, not all crime, and Cato is an advocacy-adjacent source. The finding is consistent with other studies, but the framing matters. The data cover a state with a large immigrant population and a particular criminal-justice system.

*Receipt: Cato Institute analysis of Texas DPS data.*""",
"""A Cato Institute analysis of Texas Department of Public Safety data (2015–2019) found legal immigrants had the lowest conviction rates, undocumented immigrants next, and native-born citizens the highest.

The gaps were substantial. The study counted convictions per 100,000 people in each group. Legal immigrants had the lowest rate; undocumented immigrants were higher than legal immigrants but still below the native-born rate.

It measures convictions, not all crime, and Cato is an advocacy-adjacent source. The finding is consistent with other studies, but the framing matters. The data cover a state with a large immigrant population and a particular criminal-justice system.

*Receipt: Cato Institute analysis of Texas DPS data.*"""),

("""The date of Jesus's birth is not given. December 25 was settled centuries later, for reasons that are still argued about.

One theory ties it to Sol Invictus, the Roman sun god, whose feast was on December 25. Another ties it to Saturnalia. A third argues it was calculated from the date of the Annunciation. The earliest record of December 25 as Christmas is from the fourth century.

*Receipt: early Christian calendars; liturgical history.*""",
"""The date of Jesus's birth is not given. December 25 was settled centuries later, for reasons that are still argued about.

One theory ties it to Sol Invictus, the Roman sun god, whose feast was on December 25. Another ties it to Saturnalia, the December festival. A third argues it was calculated from the date of the Annunciation — nine months after March 25. The earliest record of December 25 as Christmas is from the fourth century.

The Orthodox churches that use the Julian calendar still celebrate on January 7.

*Receipt: early Christian calendars; liturgical history.*"""),

("""It is a fourth-century formulation: Nicaea in 325, Constantinople in 381.

The councils were called to settle the Arian controversy — whether the Son was co-eternal with the Father. Arius said the Son was created; the council said he was *homoousios*, of the same substance. The Nicene Creed answered the question, and Constantinople added the Holy Spirit. The doctrine is a theological construction, not a biblical sentence.

*Receipt: Nicene and Constantinopolitan creeds.*""",
"""It is a fourth-century formulation: Nicaea in 325, Constantinople in 381.

The councils were called to settle the Arian controversy — whether the Son was co-eternal with the Father. Arius said the Son was created; the council said he was *homoousios*, of the same substance. The Nicene Creed answered the question, and Constantinople added the Holy Spirit.

The doctrine is a theological construction, not a biblical sentence. The later *filioque* dispute — whether the Spirit proceeds from the Father and the Son — helped split Eastern and Western Christianity.

*Receipt: Nicene and Constantinopolitan creeds.*"""),

("""The books of the Bible were argued over for centuries. Enoch was hugely influential and is quoted in Jude, but it did not make most canons.

The canon emerged through use, councils, and argument. Athanasius's 367 Easter letter lists the 27 books of the New Testament for the first time. Different churches accepted different books; the Ethiopian Orthodox canon still includes Enoch. The Protestant canon dropped the deuterocanonical books in the Reformation.

*Receipt: canon history; Athanasius's 367 letter; Jude 14–15.*""",
"""The books of the Bible were argued over for centuries. Enoch was hugely influential and is quoted in Jude, but it did not make most canons.

The canon emerged through use, councils, and argument. Athanasius's 367 Easter letter lists the 27 books of the New Testament for the first time. The councils of Hippo (393) and Carthage (397) confirmed the list. Different churches accepted different books; the Ethiopian Orthodox canon still includes Enoch.

The Protestant canon dropped the deuterocanonical books in the Reformation.

*Receipt: canon history; Athanasius's 367 letter; councils of Hippo and Carthage.*"""),

("""We have copies of copies. The oldest complete Hebrew Bible, the Leningrad Codex, dates to about 1008 CE.

The Dead Sea Scrolls pushed the earliest Hebrew manuscripts back to about 200 BCE, but they are fragmentary. The Masoretes, Jewish scribes, standardized the Hebrew text in the early Middle Ages. The Leningrad Codex is the oldest complete copy of that Masoretic text. Textual criticism is the discipline of comparing the copies.

*Receipt: Leningrad Codex; Dead Sea Scrolls; textual criticism.*""",
"""We have copies of copies. The oldest complete Hebrew Bible, the Leningrad Codex, dates to about 1008 CE.

The Dead Sea Scrolls pushed the earliest Hebrew manuscripts back to about 200 BCE, but they are fragmentary. The Masoretes, Jewish scribes, standardized the Hebrew text in the early Middle Ages. The Leningrad Codex is the oldest complete copy of that Masoretic text.

For the New Testament, the great early manuscripts are Sinaiticus and Vaticanus, both fourth century. They do not always agree. Textual criticism is the discipline of comparing the copies.

*Receipt: Leningrad Codex; Dead Sea Scrolls; Sinaiticus and Vaticanus; textual criticism.*"""),

("""There is no contemporary evidence. The story was made public in 1870 by her grandson, William Canby, nearly a century after the fact.

Canby told the story to the Historical Society of Pennsylvania. It was repeated during the 1876 centennial and became a national myth. The flag Ross is said to have made — the circle of thirteen stars — is one of several designs from the period.

*Receipt: Canby's 1870 account; flag scholarship.*""",
"""There is no contemporary evidence. The story was made public in 1870 by her grandson, William Canby, nearly a century after the fact.

Canby told the story to the Historical Society of Pennsylvania. It was repeated during the 1876 centennial and became a national myth. The flag Ross is said to have made — the circle of thirteen stars — is one of several designs from the period.

The 1777 Flag Resolution did not specify the arrangement of the stars, which is why there are so many versions.

*Receipt: Canby's 1870 account; flag scholarship.*"""),

("""Independence Day is 16 September. Cinco de Mayo marks the 1862 victory over the French at the Battle of Puebla. It is celebrated far more in the United States than in most of Mexico — really only in Puebla.

The victory was real but temporary: the French took Mexico City a year later. The holiday became a Mexican-American celebration in the US in the twentieth century, and beer companies helped popularise it.

*Receipt: standard Mexican history.*""",
"""Independence Day is 16 September. Cinco de Mayo marks the 1862 victory over the French at the Battle of Puebla. It is celebrated far more in the United States than in most of Mexico — really only in Puebla.

The victory was real but temporary: the French took Mexico City a year later. The holiday became a Mexican-American celebration in the US in the twentieth century, and beer companies helped popularise it.

Puebla is one state out of 32; the national holiday is independence day in September.

*Receipt: standard Mexican history.*"""),
])

apply("manuscript/02-ch3-5.md", [
("""The horned helmet is nineteenth-century opera costume. Carl Emil Doepler designed it for the 1876 premiere of Wagner's *Ring* cycle. No horned helmet has ever been excavated from the Viking Age. The only complete Viking helmet, from Gjermundbu in Norway, has no horns.

Vikings did wear helmets. They did not wear horned ones. The horns were added by a costume designer working from romantic nationalism and a desire to make the chorus look fierce.

*Receipt: Gjermundbu helmet, Museum of Cultural History, Oslo; Wagner, Das Rheingold, 1876.*""",
"""The horned helmet is nineteenth-century opera costume. Carl Emil Doepler designed it for the 1876 premiere of Wagner's *Ring* cycle. No horned helmet has ever been excavated from the Viking Age.

The only complete Viking helmet, from Gjermundbu in Norway, was found in 1943 and dates to about 970 CE. It has a rounded iron cap and a spectacle guard — no horns.

Vikings did wear helmets. They did not wear horned ones. The horns were added by a costume designer working from romantic nationalism and a desire to make the chorus look fierce.

*Receipt: Gjermundbu helmet, Museum of Cultural History, Oslo; Wagner, Das Rheingold, 1876.*"""),

("""He was strong at it. The story is a fabrication, probably because the idea of a genius who flunked school is more appealing than the truth, which is that he was very good at school and then spent years working in a patent office.

In 1905, while working at the Swiss patent office, he published four papers that changed physics: the photoelectric effect, Brownian motion, special relativity, and mass-energy equivalence. He was 26.

*Receipt: Einstein's school records; biographies.*""",
"""He was strong at it. The story is a fabrication, probably because the idea of a genius who flunked school is more appealing than the truth.

His school records show top marks in mathematics and physics. He did well enough to enter the Zurich Polytechnic. After graduating, he spent years working at the Swiss patent office in Bern.

In 1905, while still there, he published four papers that changed physics: the photoelectric effect, Brownian motion, special relativity, and mass-energy equivalence. He was 26.

*Receipt: Einstein's school records; biographies.*"""),
])

apply("manuscript/04b-filler.md", [
("""The sultanate was abolished in November 1922. The BBC was founded in October 1922.

It had railways, telegraphs, a parliament, and a role in the First World War. It was on the losing side. The peace settlement dismantled it, and the Turkish republic was born from the wreckage.

The empire had been shrinking for a century as nationalism pulled its European provinces away. The First World War finished it.

*Receipt: abolition of the sultanate, 1 November 1922; BBC founded 18 October 1922.*""",
"""The sultanate was abolished in November 1922. The BBC was founded in October 1922.

At its height, the empire stretched from Budapest to Basra, ruled Jerusalem for four centuries, and was the great rival of Habsburg Europe. By 1922 it was a rump state. The last sultan, Mehmed VI, left Istanbul on a British warship.

It had railways, telegraphs, a parliament, and a role in the First World War. It was on the losing side. The peace settlement dismantled it, and the Turkish republic was declared in 1923.

The empire had been shrinking for a century as nationalism pulled its European provinces away. The First World War finished it.

*Receipt: abolition of the sultanate, 1 November 1922; BBC founded 18 October 1922.*"""),
])

apply("manuscript/03-ch6-7.md", [
("""She founded al-Qarawiyyin in Fez in 859. UNESCO and Guinness recognise it as the oldest continuously operating university in the world.

She used her inheritance to build a mosque and a school, and the school grew into a centre of learning. The institution is still there. The university predates Oxford by about two centuries.

The original campus was a mosque with a library; the teaching grew around it. The library is still one of the oldest in the world.

*Receipt: UNESCO; Guinness World Records.*""",
"""She founded al-Qarawiyyin in Fez in 859. UNESCO and Guinness recognise it as the oldest continuously operating university in the world.

She was the daughter of a wealthy merchant, and she used her inheritance to build a mosque and a school. The school grew into a centre of learning, with teaching in theology, law, grammar, and astronomy.

The original campus was a mosque with a library; the teaching grew around it. The library is still one of the oldest in the world. The university predates Oxford by about two centuries.

*Receipt: UNESCO; Guinness World Records.*"""),
])

apply("manuscript/01b-words.md", [
("""John Montagu, the fourth Earl of Sandwich, reportedly asked for meat between two slices of bread so he could keep playing cards without stopping to eat. The story is plausible and widely repeated, though the evidence is thin.

The word stuck because the meal was portable, cheap, and easy to order. The earl did not invent the idea of putting food between bread; he just got his name on it.

*Receipt: Oxford English Dictionary; Sandwich family papers.*""",
"""John Montagu, the fourth Earl of Sandwich, reportedly asked for meat between two slices of bread so he could keep playing cards without stopping to eat. The story is plausible and widely repeated, though the evidence is thin.

The date usually given is 1762. The earl was a gambler and a politician; the table was his office as much as his pleasure. The word stuck because the meal was portable, cheap, and easy to order.

The earl did not invent the idea of putting food between bread; he just got his name on it.

*Receipt: Oxford English Dictionary; Sandwich family papers.*"""),
])

print("done B")
