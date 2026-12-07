#!/usr/bin/env python3
from pathlib import Path

p = Path("manuscript/08-unplaced.md")
s = p.read_text(encoding="utf-8")

PAIRS = [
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
]

for old, new in PAIRS:
    if old not in s:
        print("MISS:", old.splitlines()[0][:70])
    else:
        s = s.replace(old, new, 1)

p.write_text(s, encoding="utf-8")
print("done C")
