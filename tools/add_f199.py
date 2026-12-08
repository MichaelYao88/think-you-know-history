#!/usr/bin/env python3
import re
from pathlib import Path

F199 = """## Häagen-Dazs isn't European.
<!-- code: F199 -->

Reuben and Rose Mattus, Polish-Jewish immigrants, founded Häagen-Dazs in the Bronx in 1960. Reuben had been in the ice cream business since the 1920s, selling pops and bars under the name Senator Frozen Products. By the late 1950s, price wars were squeezing small makers, so he went the other way: a rich, high-butterfat ice cream with less air and fewer ingredients, sold in a small pint at a premium price.

The name was pure marketing. "Häagen-Dazs" is not Danish, or any language; the umlaut is not Danish, and the "zs" is not a Danish combination. Mattus said he wanted a Danish-sounding name as a tribute to Denmark's protection of its Jewish population during the Second World War, and early cartons carried a map of Denmark. The foreign branding worked: Americans treated a Bronx product as an imported luxury.

Rose Mattus sold the ice cream by handing out samples at supermarkets and universities, and the brand moved into upscale groceries and scoop shops. The first Häagen-Dazs store opened in Brooklyn in 1976. Pillsbury bought the company in 1983 for $70 million. Today General Mills owns the brand internationally, while Froneri (Nestlé and PAI Partners) runs it in the US and Canada.

The company later sued a copycat, Frusen Glädjé, for using a fake-Swedish name — a fight about foreign branding, fought by the people who had done it first.

*Receipt: Reuben and Rose Mattus interviews; Häagen-Dazs company history; Wikipedia; Pillsbury and General Mills records.*"""

p = Path("manuscript/01-ch1-2.md")
s = p.read_text(encoding="utf-8")
m = re.search(r"(?ms)^## The sandwich is named after a gambler.*?(?=^## |\Z)", s)
assert m, "F025 block not found"
s = s[:m.end()] + "\n\n" + F199 + "\n" + s[m.end():]
p.write_text(s, encoding="utf-8")

p = Path("tools/build_site.py")
s = p.read_text(encoding="utf-8")
old = '    "F025",\n'
new = '    "F025",\n    "F199",\n'
assert old in s
s = s.replace(old, new, 1)
p.write_text(s, encoding="utf-8")
print("added F199")
