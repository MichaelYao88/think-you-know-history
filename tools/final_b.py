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

apply("manuscript/04b-filler.md", [
("""There was collaboration, and there are letters. But the popular claim that she did the mathematics behind relativity is not supported by historians of physics.

Mileva Marić was a gifted physics student at Zurich Polytechnic, where she met Einstein. They married in 1903. Their letters show a shared intellectual life and a troubled marriage. The claim that she co-wrote the 1905 papers is a modern invention, not a documented fact.""",
"""There was collaboration, and there are letters. But the popular claim that she did the mathematics behind relativity is not supported by historians of physics.

Mileva Marić was a gifted physics student at Zurich Polytechnic, where she met Einstein. They married in 1903. Their letters show a shared intellectual life and a troubled marriage. They divorced in 1919; she raised their sons.

The claim that she co-wrote the 1905 papers is a modern invention, not a documented fact. The historians who have looked at the notebooks and letters do not support it."""),

("""He made the money in steel, using the Bessemer process and vertical integration. About 2,500 libraries, plus Carnegie Hall, the Peace Palace at The Hague, and a pile of universities and pensions.""",
"""He made the money in steel, using the Bessemer process and vertical integration. His mills were profitable and brutal: the Homestead strike of 1892 turned into a battle between strikers and Pinkertons.

He spent the later years giving it away — about 2,500 libraries, plus Carnegie Hall, the Peace Palace at The Hague, and a pile of universities and pensions.

The library is the monument. The steel is the footnote."""),

("""The royal family controls the government, and the government owns the oil revenue. The Brunei Investment Agency manages the overseas assets — hotels, property, equities. The line between the state's money and the family's money is thin.

The 7,000 cars are a rounding error on the balance sheet.""",
"""The royal family controls the government, and the government owns the oil revenue. The Seria oilfield, discovered in 1929, made the sultanate rich. The Brunei Investment Agency manages the overseas assets — hotels, property, equities — including the Beverly Hills Hotel.

The line between the state's money and the family's money is thin. The sultan is both the head of state and the head of the family that owns the revenue.

The 7,000 cars are a rounding error on the balance sheet."""),
])

print("done E")
