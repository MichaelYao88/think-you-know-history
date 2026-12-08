#!/usr/bin/env python3
import re
from pathlib import Path

p = Path("manuscript/08-unplaced.md")
s = p.read_text(encoding="utf-8")

m = re.search(r"### S9\..*?(?=\n### |\Z)", s, re.S)
if not m:
    raise SystemExit("MISS: S9 block")

new = """### S9. Immigrants commit far less crimes than citizens in Texas

Texas is the only state that records criminal convictions by immigration status. A Cato Institute analysis of Texas Department of Public Safety data for 2019 found that legal immigrants had the lowest conviction rate, undocumented immigrants next, and native-born Americans the highest.

| Group | Population (2019) | Convictions | Rate per 100,000 | vs. native-born |
|---|---:|---:|---:|---:|
| Native-born | 24,046,883 | 286,248 | 1,190 | — |
| Legal immigrants | 3,077,883 | 15,692 | 510 | −57.2% |
| Illegal immigrants | 1,871,115 | 14,010 | 749 | −37.1% |

Illegal immigrants were 37.1 percent less likely to be convicted than native-born Americans; legal immigrants were 57.2 percent less likely. The pattern held for homicide too: 3.1 homicide convictions per 100,000 native-born, 2.2 for illegal immigrants, and 1.3 for legal immigrants.

Arrest rates point the same way, which undercuts the "immigrant privilege" argument — that immigrants are arrested more but convicted less. Police arrested 2,895.7 native-born residents per 100,000, 1,948.3 illegal immigrants, and 1,433.6 legal immigrants.

The caveats matter. This measures convictions, not all crime, and convictions reflect policing and prosecution as well as offending. The population estimates for illegal and legal immigrants are modelled; Cato's "legal immigrant" category includes naturalised citizens and temporary visa holders. Cato is an advocacy-adjacent source. A robustness check using Texas Department of Criminal Justice data raised the illegal-immigrant rate to 756.4 per 100,000 — still below the native-born rate. The direction is consistent with peer-reviewed research.

*Receipt: Alex Nowrasteh, "Criminal Immigrants in Texas in 2019," Cato Institute, 2021; Texas Department of Public Safety data.*
"""

s = s[: m.start()] + new + s[m.end():]
p.write_text(s, encoding="utf-8")
print("done")
