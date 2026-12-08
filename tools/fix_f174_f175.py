#!/usr/bin/env python3
from pathlib import Path
p = Path("tools/build_site.py")
s = p.read_text(encoding="utf-8")
s = s.replace('    "F145", "F165", "F166", "F171", "F172", "F174", "F175",',
              '    "F145", "F165", "F166", "F171", "F172",')
s = s.replace('    "F121": ["war"],  # Bengal famine / WWII\n}',
              '    "F121": ["war"],  # Bengal famine / WWII\n    "F174": ["filler"],  # disputed appendix\n    "F175": ["filler"],  # disputed appendix\n}')
p.write_text(s, encoding="utf-8")
print("updated")
