#!/usr/bin/env python3
from pathlib import Path
p = Path("assets/charts/parenthood-happiness.svg")
s = p.read_text(encoding="utf-8")
s = s.replace('<text x="722" y="164.0" font-size="11.5" fill="#3d6b8e">Life satisfaction</text>',
              '<text x="640" y="154.0" font-size="11.5" fill="#3d6b8e" text-anchor="end">Life satisfaction</text>')
s = s.replace('<text x="722" y="180.0" font-size="11.5" fill="#c9353a">Momentary happiness</text>',
              '<text x="640" y="170.0" font-size="11.5" fill="#c9353a" text-anchor="end">Momentary happiness</text>')
p.write_text(s, encoding="utf-8")
print("labels fixed")
