#!/usr/bin/env python3
import json
from pathlib import Path
data = json.loads(Path(r"C:\Users\Crims\AppData\Local\Temp\opencode\wid-wealth.json").read_text(encoding="utf-8"))
for var, entries in data.items():
    print(var)
    for entry in entries:
        for country, payload in entry.items():
            vals = payload.get("values", [])
            if not vals:
                continue
            latest = max(vals, key=lambda x: x["y"])
            print(f"  {country}: {latest['y']} {latest['v']*100:.1f}%")
