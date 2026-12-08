#!/usr/bin/env python3
"""Add word-origin facts F177-F185 to the words chapter."""
from pathlib import Path

p = Path(__file__).resolve().parent.parent / "manuscript" / "01b-words.md"
s = p.read_text(encoding="utf-8").rstrip()

blocks = [
("""## Buckaroo is from Spanish
<!-- code: F177 -->

*Buckaroo* is an English corruption of Spanish *vaquero*, a cowboy — from *vaca*, "cow." English speakers in the Southwest heard *vaquero* and turned it into *buckaroo*. The word is not native to the American West; it is Spanish with an English accent.

*Receipt: Oxford English Dictionary; Spanish vaquero.*"""),

("""## Hunky-dory comes from Japan
<!-- code: F178 -->

One popular story takes *hunky-dory* from Japanese *honcho-dori*, "main street," picked up by American sailors in Yokohama. It is a good yarn, but the Oxford English Dictionary and most etymologists are not convinced. The first recorded use is from 1862, in an American context, and the origin is still uncertain. Treat the Japanese story as a theory, not a fact.

*Receipt: Oxford English Dictionary; etymological dictionaries.*"""),

("""## Boondocks is a Filipino word
<!-- code: F179 -->

*Boondocks* comes from Tagalog *bundok*, "mountain." American soldiers in the Philippine-American War brought it home to mean remote, rural country — the sticks. The word is a souvenir of empire.

*Receipt: Oxford English Dictionary; Tagalog bundok; Philippine-American War.*"""),

("""## Hurricane is a Mayan word — or is it?
<!-- code: F180 -->

The word entered English from Spanish *huracán*, which came from the Taíno *hurakán*, a storm deity. The Maya had a storm god, *Hunraqan*, and some writers link the two, but the linguistic trail points to the Taíno and the Caribbean. "Hurricane" is a Caribbean word with a Maya cousin, not a Maya loanword.

*Receipt: Oxford English Dictionary; Taíno hurakán; Maya Hunraqan.*"""),

("""## Rickshaw is short for a Japanese "person-power vehicle"
<!-- code: F181 -->

*Rickshaw* is a shortening of the Japanese *jinrikisha* (人力車) — *jin* (person) + *riki* (power) + *sha* (vehicle): a human-powered cart. English adopted it in the late nineteenth century, when the vehicles were common across Asia. A rickshaw is literally a "person-power vehicle."

*Receipt: Oxford English Dictionary; Japanese jinrikisha.*"""),

("""## Juggernaut comes from a Hindu god
<!-- code: F182 -->

*Juggernaut* comes from *Jagannāth* (Hindi, from Sanskrit *Jagannātha*), "Lord of the Universe," a title of Krishna. The English word came from the huge chariot at the Jagannath temple in Puri, India, pulled during the Rath Yatra. British observers turned the name into a byword for an irresistible, crushing force. The old story that devotees threw themselves under the wheels was largely a British exaggeration.

*Receipt: Oxford English Dictionary; Hindi Jagannāth.*"""),

("""## Pundit comes from a Hindi word for a scholar
<!-- code: F183 -->

*Pundit* comes from Hindi *paṇḍit*, from Sanskrit *paṇḍita*, "learned man" or "teacher." In India it meant a scholar, especially in law, religion, and Sanskrit. English adopted it in the eighteenth century for an expert, and later for a media commentator.

*Receipt: Oxford English Dictionary; Hindi paṇḍit.*"""),

("""## Yankee means "John Cheese" — the folk etymology
<!-- code: F184 -->

One old story says *Yankee* comes from "John Cheese" — a Dutch insult for English settlers, *Jan Kees* (John Cheese). It is a good story, but the etymology is disputed. The more accepted explanations trace *Yankee* to Dutch *Janke* ("Little Jan") or *Jan Kees*, a nickname for Dutch colonists that English speakers applied to New Englanders. The "cheese" part is folk etymology, not settled fact.

*Receipt: Oxford English Dictionary; Dutch Janke and Jan Kees.*"""),

("""## The jukebox is named after the juke joint
<!-- code: F185 -->

*Jukebox* comes from *juke joint*, the rowdy roadside bars and dance halls of the Jim Crow South. *Juke* (or *joog*) is a Gullah word for disorderly, rowdy behavior, probably from West African words such as Wolof *dzug* or Bambara *jugu*, meaning "wicked" or "disorderly." Enslaved Africans brought the word to the Sea Islands of Georgia and South Carolina.

By the late nineteenth and early twentieth centuries, informal spots where workers gathered to drink, gamble, and dance to blues and ragtime were called juke joints or juke houses. In the 1930s, coin-operated phonographs replaced live bands in many of these venues. The machines became "jukeboxes" — literally the music boxes inside juke joints.

*Receipt: Oxford English Dictionary; Gullah, Wolof, and Bambara etymologies; histories of juke joints.*"""),
]

s += "\n\n" + "\n\n".join(blocks) + "\n"
p.write_text(s, encoding="utf-8")
print("added", len(blocks), "facts")
