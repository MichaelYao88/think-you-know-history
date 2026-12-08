#!/usr/bin/env python3
from pathlib import Path

p = Path("tools/build_site.py")
s = p.read_text(encoding="utf-8")
marker = "TAG_EXTRAS = {"
assert marker in s
override = '''THEME_OVERRIDES = {
    "F007": "money",  # AAirpass story is about money, not food/words
}

'''
s = s.replace(marker, override + marker, 1)

old = '''            f["themes"] = assign_themes(f)
            f["theme"] = f["themes"][0][0]'''
new = '''            f["themes"] = assign_themes(f)
            if f["code"] in THEME_OVERRIDES:
                slug = THEME_OVERRIDES[f["code"]]
                t, d = THEME_BY_SLUG[slug]
                f["themes"] = [(slug, t, d)]
            f["theme"] = f["themes"][0][0]'''
assert old in s
s = s.replace(old, new, 1)
p.write_text(s, encoding="utf-8")
print("theme override added")

p = Path("manuscript/01-ch1-2.md")
s = p.read_text(encoding="utf-8")
old = "*Receipt: American Airlines AAirpass; Wikipedia, \"AAirpass\"; press coverage, 2008–2012.*"
new = "*Receipt: American Airlines AAirpass; Wikipedia, \"AAirpass\"; press coverage, 2008–2012; Los Angeles Times, 2012; court records.*"
assert old in s
s = s.replace(old, new, 1)
p.write_text(s, encoding="utf-8")
print("F007 receipt updated")
