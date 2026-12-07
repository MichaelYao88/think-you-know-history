#!/usr/bin/env python3
"""Strip reader-facing meta-commentary and editorial flourishes."""
import re
from pathlib import Path

REPL = [
    ("You are just old enough to be embarrassed",
     "Brain development is gradual and lifelong. The brain changes with learning, with injury, with practice, with age. There is no switch that flips off at 25."),
    ("It is worth asking who was doing the choosing",
     "\"Tyrant\" is a word the winner chose."),
    ("The film needed a duel because a duel is cinema",
     "The real story is, if anything, more sordid: a paranoid emperor, a conspiracy, a bath, and a wrestler named Narcissus. The film replaced the bath with a duel."),
    ("Memory flattened it",
     "The misquote changes the meaning. \"Luke, I am your father\" is an announcement. \"No. I am your father\" is a correction - Luke has just said Vader killed his father, and Vader is denying it. The real line is better."),
    ("the politics of a meme",
     "The line has the rhythm of a proverb."),
    ("we should be honest about it",
     "The paraphrase turns a tense, uncomfortable argument into a slogan. Machiavelli was not saying anything goes. He was saying that the people who hold power face choices that ordinary morality does not prepare them for."),
    ("It is a good line in search of a famous name",
     "The attribution is unsourced and appears long after his death."),
    ("It exists to make you feel better about the floor",
     "The rule is a ritual, not a threshold."),
    ("If it were, you would be a different kind of animal",
     "The blue appearance comes from the way different wavelengths of light penetrate and scatter in tissue. The blood inside is never blue."),
    ("This is true of more than veins",
     "The colour you see is not the colour inside."),
    ("The striking part is the control group",
     "Hong Kong men averaged 5.29 ng/ml; US white men averaged 4.54. The control group: Asian men living in the United States did not show the advantage. Their levels looked like other American men's - 4.41."),
    ("The math is simple and brutal",
     "A sum that doubles every decade becomes enormous if you leave it alone for fifty years. Most people cannot leave it alone. They sell, they panic, they chase a hotter stock, they need the money. Buffett's real edge was not stock-picking. It was patience, and a structure that let him be patient."),
    ("That title is contested",
     "The US is an outlier among rich democracies. It is not the world champion."),
    ("This is not a trick of dating",
     "It is a fact about how we file the past. We put \"ancient Egypt\" and \"Cleopatra\" on the same shelf, as if they were neighbours. They were not. By the time Cleopatra was born, the Great Pyramid was already older than the Roman Republic would ever be. There were tourist guides at Giza in her lifetime. People climbed it. Someone had already carved graffiti inside it."),
    ("We flatten all of it",
     "The ancient world is not one block. It has its own deep past, its own medieval period, its own forgotten empires."),
    ("depends on what you measure and who answers", None),
    ("not the one you voted in",
     "It was about the empire that killed its author."),
    ("If you cannot explain both sides fairly", None),
    ("The point is not that he is a monk",
     "He has said he likes it because it is close to the office and he has everything he needs. He also owns a private jet, so the asceticism has limits. The house is not where the money lives."),
    ("The myth makes the past stupider",
     "Medieval people did not think the world was flat. They thought it was big."),
    ("A myth survives for a century", None),
    ("That is how most fake rules are born",
     "A number designed for a study became a rule about human beings."),
    ("This is the book's central joke",
     "Vikings did wear helmets. They did not wear horned ones. The horns were added by a costume designer working from romantic nationalism and a desire to make the chorus look fierce."),
    ("This is the whole book in one helmet",
     "The image outlived the artifact."),
    ("A quote can be a weapon with no author", None),
    ("It is a useful reminder that a word can be true",
     "The Latin word describes a doorway, not a habit. The English misreading did the rest."),
    ("This is not a claim that Persia was a modern liberal state",
     "\"Tyrant\" was a Greek word about Persians, not a neutral description. The Greeks who fought Xerxes were also a slave society that treated women as property."),
    ("It is worth remembering when people romanticise Athens",
     "The first democracy had an off-switch for individuals."),
    ("That is the whole genre in one kilt",
     "The film's costume is a later invention about an earlier past."),
    ("The past is not as far away as the costume suggests", None),
    ("Memory edits for rhythm",
     "The misquote is more famous than the line."),
    ("We remember the meaning and invent the words", None),
    ("Funny, that",
     "The misquote is more useful to preachers and less useful to bankers."),
    ("The internet attributes its own values to the dead", None),
    ("The summary is also easier to condemn",
     "The summary replaced the text."),
    ("That is how quotation works",
     "A good line finds a famous name."),
    ("Authority won for a while",
     "The finding was right. The authority was wrong."),
    ("This one is worth including because",
     "The desire to find hidden women in history is good. The desire to find them so badly that you invent one produces bad history and gives the real cases a bad name."),
    ("The myth says more about us than about fish", None),
    ("Diagrams are very good at that",
     "A diagram became a fact."),
    ("Where you live gets into your blood", None),
    ("A massacre is easier to survive if no one records it",
     "The forgetting was part of the event."),
    ("It is easier to praise a man who can no longer march",
     "National heroes are often made after death."),
    ("It is not a neutral window",
     "The map on the wall is an argument."),
    ("The average hides the map, and the neighbourhood",
     "The average hides the map. \"America\" is not one risk. It is several, distributed by postcode."),
    ("Two things you file under different centuries", None),
    ("It survived by changing what it sold",
     "The oldest name in video games started as a card company."),
    ("It is a Victorian idea that took a hundred years", None),
    ("Nothing is inevitable", None),
    ("The beer outlasted the empire that taxed it", None),
    ("Most luxury is a conversion",
     "The pleasure boat was a warship."),
    ("The library is the monument", None),
    ("It was not a medieval relic at the end",
     "It had railways, telegraphs, a parliament, and a role in the First World War. It was on the losing side. The peace settlement dismantled it, and the Turkish republic was born from the wreckage."),
    ("Here is the honest part", None),
    ("You may disagree with the point",
     "The ninth chapter is different. It is still facts — receipts and dates and numbers — but the facts are arranged to make a point about the version of history most of us were handed."),
    ("The claim is almost right, which is why it needs a caveat",
     "The claim is almost right and needs a caveat."),
    ("It is designed to make you say", None),
    ("The film needed a duel. History gave it a bath", None),
    ("It is one of the few economic crashes caused by a nice man", None),
    ("That is the shape of it", "One giant chain versus tens of thousands of kitchens. The kitchens are not a brand. They are a diaspora."),
    ("The product was the packaging. It always is", None),
]

files = [p for p in Path("manuscript").glob("*.md") if p.name not in ("FULL.md", "MASTER.md")]
for p in files:
    lines = p.read_text(encoding="utf-8").splitlines()
    out, changed = [], 0
    for line in lines:
        new = line
        for key, repl in REPL:
            if key in line:
                new = repl
                changed += 1
                break
        if new is None:
            continue
        out.append(new)
    text = "\n".join(out)
    text = re.sub(r"\n{3,}", "\n\n", text)
    p.write_text(text, encoding="utf-8")
    print(f"{p.name}: {changed} lines changed")
