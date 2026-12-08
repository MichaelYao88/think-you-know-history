#!/usr/bin/env python3
import re
from pathlib import Path
p = Path("manuscript/07-receipts.md")
s = p.read_text(encoding="utf-8")

old = """He describes the march into Mexico as an invasion of a country that had not attacked the United States. He watched volunteers loot and burn towns, and he wrote that the army's presence was enough to make "the Mexicans... hate us." He was struck by the gap between the war's stated purpose and what he saw on the ground: a republic seizing territory from a weaker neighbour.

In his memoirs he also tied the war to slavery. The annexation of Texas, the border clash, and the seizure of California and the Southwest were, in his view, a land grab driven by the slave power. He called the conflict a war of conquest and said he had come to regard it as unjust."""

new = """He wrote that he was "bitterly opposed" to the annexation of Texas and that he regarded the war as "one of the most unjust ever waged by a stronger against a weaker nation." He called it "a war of conquest, in the interest of an institution" — slavery — and later wrote that "the Southern rebellion was largely the outgrowth of the Mexican war." He saw the war as a training ground for the Civil War and a land grab designed to extend slave territory.

Grant's indictment was not abstract. He had fought in the battles, marched through Mexican towns, and seen the war up close. His conclusion was that the United States had provoked a weak neighbour and taken its land to expand slavery."""

assert old in s
s = s.replace(old, new, 1)
p.write_text(s, encoding="utf-8")
print("F136 corrected")
