#!/usr/bin/env python3
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FACT = r"""
### The History of Chess
<!-- code: F203 -->

The queen used to be one of the weakest pieces in chess. That is the short version of the game's history: the pieces and the rules kept changing as chess travelled.

It started in India as *chaturanga*, a war game played on an 8×8 board by the sixth century. The name means "four divisions": infantry, cavalry, elephants and chariots. Those became the pawns, knights, bishops and rooks. The king and his adviser sat beside them. The knight jumped just as it does now. The pawn moved one square at a time. The adviser moved one diagonal step, and the elephant moved two diagonal steps but could leap over a piece.

Persia turned the game into *chatrang*, then *shatranj*. Players called "Shah!" when they attacked the king and "Shah mat!" when he could not escape, which is where "checkmate" comes from. Muslim armies and traders carried the game through North Africa and into Spain and Sicily. By the year 1000 it was around Europe. Alfonso X's *Book of Games* (1283) contains chess problems a modern player can still read.

The big change came in Valencia in 1475, when the poem *Scachs d'amor* shows the queen moving as she does today. Before that she had been a weak adviser, one diagonal square at a time. Now she could sweep the board. The bishop got its long diagonal move around the same time. This "mad queen chess" made the game faster and much more aggressive.

Other rules arrived piecemeal. Pawns got a two-square opening move, and *en passant* followed so that the new jump was not a free pass. Castling began as a king's leap to safety and only later settled into the modern rook-and-king move. White did not always move first; that convention was fixed in the nineteenth century. Stalemate, which had counted as a win or a loss, became a draw by the eighteenth century.

Then chess got a timer. A match at Bristol in 1861 used sandglasses, and the 1883 London tournament introduced proper chess clocks and a new way to lose: on time. FIDE, the international federation, was founded in Paris in 1924, and the world title had an official home. Computers changed the last part. Deep Blue beat Garry Kasparov in 1997, and now engines sit in every pocket, finding moves no human would try.

*Receipt: H. J. R. Murray, A History of Chess; Hooper and Whyld, The Oxford Companion to Chess; David Shenk, The Immortal Game; Scachs d'amor (1475); FIDE Laws of Chess.*
""".strip()

p = ROOT / "manuscript" / "08-unplaced.md"
s = p.read_text(encoding="utf-8")
assert "<!-- code: F203 -->" not in s
p.write_text(s.rstrip() + "\n\n" + FACT + "\n", encoding="utf-8")
print("F203 added")

p = ROOT / "tools" / "build_site.py"
s = p.read_text(encoding="utf-8")
m = re.search(r"BOOK_ORDER = \[(.*?)\n\]", s, re.S)
order = re.findall(r'"(F\d+)"', m.group(1))
assert "F203" not in order
order.insert(0, "F203")
block = "BOOK_ORDER = [\n" + "".join(f'    "{c}",\n' for c in order) + "]"
s = s[:m.start()] + block + s[m.end():]
p.write_text(s, encoding="utf-8")
print("F203 moved to front; count", len(order))
