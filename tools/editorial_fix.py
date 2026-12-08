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

apply("manuscript/02-ch3-5.md", [
("""Many bouts ended in *missio*, a release. Death was expensive, and a dead gladiator was a bad investment.

Gladiators were trained, fed, and housed. They were investments. A promoter who killed his own asset every week would go broke. Some fights were to the death, especially in the late republic and empire, but the standard bout was a display of skill, not an execution.

A day at the games had a shape: animal hunts in the morning, executions at midday, and the gladiator bouts in the afternoon. The crowd wanted a good fight, not a corpse.

*Receipt: gladiator tomb reliefs; legal and epigraphic evidence.*""",
"""Many bouts ended in *missio*, a release. Death was expensive, and a dead gladiator was a bad investment.

Gladiators were trained in schools called *ludi*, fed a high-carb diet, and housed. A top fighter could be worth a small fortune. A promoter who killed his own asset every week would go broke. Some fights were to the death, especially in the late republic and empire, but the standard bout was a display of skill, not an execution.

A day at the games had a shape: animal hunts in the morning, executions at midday, and the gladiator bouts in the afternoon. The crowd wanted a good fight, not a corpse. The emperor or editor who sponsored the games paid for the losses.

*Receipt: gladiator tomb reliefs; legal and epigraphic evidence.*"""),

("""You use virtually all of it. Most of it is active most of the time, even when you are asleep. The brain is metabolically expensive; it would be bizarre for evolution to build a machine that runs at ten percent.

There is no peer-reviewed source for the ten-percent figure. It appears to be a twentieth-century self-help invention that refused to die.

*Receipt: standard neuroscience; no supporting peer-reviewed study.*""",
"""You use virtually all of it. Most of it is active most of the time, even when you are asleep. The brain is metabolically expensive: about 2% of body weight but roughly 20% of the body's energy. An organ running at ten percent would be a strange thing to evolve.

There is no peer-reviewed source for the ten-percent figure. The idea is usually traced to a vague line by William James — that we use only a small part of our mental resources — which was repeated by self-help writers and turned into a hard number.

*Receipt: standard neuroscience; no supporting peer-reviewed study; William James, The Energies of Men, 1907.*"""),
])

apply("manuscript/09-extras-quarantine.md", [
("""There was no single catastrophic fire. Its decline was gradual: budget cuts, neglect, the loss of royal patronage, and repeated damage over centuries.

The library was part of the Mouseion, a research institution attached to the royal court. It collected scrolls, employed scholars, and produced work in astronomy, geography, and mathematics. It declined as the Ptolemies declined, and it was damaged in the fighting between Caesar and Pompey, in the third century, and again in later conflicts. The Serapeum, a daughter library, was destroyed by a Christian mob in 391 CE.

*Receipt: scholarship on the Mouseion and the Serapeum.*""",
"""There was no single catastrophic fire. Its decline was gradual: budget cuts, neglect, the loss of royal patronage, and repeated damage over centuries.

The library was part of the Mouseion, a research institution attached to the royal court. It collected scrolls, employed scholars, and produced work in astronomy, geography, and mathematics. It declined as the Ptolemies declined, and it was damaged in the fighting between Caesar and Pompey in 48 BCE, in the third century, and again in later conflicts.

The Serapeum, a daughter library, was destroyed by a Christian mob in 391 CE. By then the institution had been shrinking for centuries. The dramatic story of one fire is a later simplification.

*Receipt: scholarship on the Mouseion and the Serapeum; Plutarch, Caesar; Ammianus Marcellinus.*"""),
])

apply("manuscript/04b-filler.md", [
("""Hughes died in 1976. His will left the estate to the Howard Hughes Medical Institute. Within months, a queue of people appeared claiming to be heirs, including a gas-station owner from Utah who produced a handwritten will.

Hughes was an aviator, filmmaker, and industrialist who became a recluse. He set records flying around the world, ran TWA, and built a reputation for eccentricity. His estate was vast and his affairs were tangled. The institute became one of the largest medical philanthropies in the world.

The would-be heirs mostly did not.

*Receipt: Hughes estate records; contemporaneous reporting.*""",
"""Hughes died in 1976. His will left the estate to the Howard Hughes Medical Institute. Within months, a queue of people appeared claiming to be heirs, including a gas-station owner from Utah who produced a handwritten will.

Hughes was an aviator, filmmaker, and industrialist who became a recluse. He set a round-the-world flight record in 1938, ran TWA, built the Spruce Goose, and spent his last years in darkened hotel rooms, addicted to codeine. His estate was vast and his affairs were tangled.

The institute became one of the largest medical philanthropies in the world. The would-be heirs mostly did not.

*Receipt: Hughes estate records; contemporaneous reporting; biographies.*"""),
])

print("done editorial")
