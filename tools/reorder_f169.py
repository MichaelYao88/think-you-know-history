#!/usr/bin/env python3
from pathlib import Path
p = Path("manuscript/09-extras-quarantine.md")
s = p.read_text(encoding="utf-8")
old = """The Mouseion was a royal institution, paid for by the Ptolemies. The budget cuts were real: as the dynasty weakened, the royal stipend that paid the scholars and bought scrolls shrank. In 145 BCE, Ptolemy VIII purged Alexandria's intellectual elite, and many scholars left. Under Roman rule, the Mouseion became a public institution with less patronage; acquisitions slowed and the collection was no longer maintained at the same scale. The decline was administrative before it was physical.

The library was part of the Mouseion, a research institution attached to the royal court. It collected scrolls, employed scholars, and produced work in astronomy, geography, and mathematics. It declined as the Ptolemies declined, and it was damaged in the fighting between Caesar and Pompey in 48 BCE, in the third century, and again in later conflicts."""
new = """The library was part of the Mouseion, a research institution attached to the royal court. It collected scrolls, employed scholars, and produced work in astronomy, geography, and mathematics. It declined as the Ptolemies declined, and it was damaged in the fighting between Caesar and Pompey in 48 BCE, in the third century, and again in later conflicts.

The Mouseion was a royal institution, paid for by the Ptolemies. The budget cuts were real: as the dynasty weakened, the royal stipend that paid the scholars and bought scrolls shrank. In 145 BCE, Ptolemy VIII purged Alexandria's intellectual elite, and many scholars left. Under Roman rule, the Mouseion became a public institution with less patronage; acquisitions slowed and the collection was no longer maintained at the same scale. The decline was administrative before it was physical."""
assert old in s
s = s.replace(old, new, 1)
p.write_text(s, encoding="utf-8")
print("F169 reordered")
