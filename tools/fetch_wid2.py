#!/usr/bin/env python3
import json
import urllib.request

countries = {"US": "United States", "BR": "Brazil", "GB": "United Kingdom", "DE": "Germany", "JP": "Japan", "CN": "China"}
vars = {"top1": "shweal_p99p100_999_", "bottom50": "shweal_p0p50_999_"}
base = "https://d3t2nddjdn2vht.cloudfront.net/prod/countries-variables?countries={c}&variables={v}"

for key, prefix in vars.items():
    print(key)
    for c, name in countries.items():
        suffix = "i" if c == "US" else "j"
        code = prefix + suffix
        url = base.format(c=c, v=code)
        with urllib.request.urlopen(url, timeout=30) as r:
            data = json.loads(r.read().decode("utf-8"))
        entry = data[code][0].get(c, {})
        vals = entry.get("values", [])
        if not vals:
            print(f"  {name}: no data")
            continue
        latest = max(vals, key=lambda x: x["y"])
        print(f"  {name}: {latest['y']} {latest['v']*100:.2f}%")
