#!/usr/bin/env python3
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MS = ROOT / "manuscript"

new_facts = r"""

### S26. Modern horoscope astrology is recent — and it was born in England
<!-- code: F204 -->

Astrology is ancient. Babylonians, Greeks and Indians were casting charts long before England had a printing press. So the claim is not that England invented astrology. It is that the popular modern version was built there.

Alan Leo, born William Frederick Allan in 1860, did much of the building. He was a Theosophist, a publisher and a salesman. He launched *The Astrologer's Magazine* in 1889, then *Modern Astrology* in 1895, and wrote a shelf of simple textbooks. He took a technical craft and made it a self-help system: character, temperament, spiritual growth. People now call him the father of modern astrology.

The newspaper horoscope came next. In 1930, R. H. Naylor wrote "What the Stars Foretell for the New Princess" for the *Sunday Express*, timed to Princess Margaret's birth. The piece did well enough that Naylor got a regular column. Other papers copied it. Sun-sign columns — the twelve little boxes that tell you your love life and your luck — became a newspaper fixture.

Linda Goodman's *Sun Signs*, published in Britain in 1968, turned the system into a global business. Today the average horoscope reader is not asking for a full chart. They want to know whether Mercury is in retrograde and whether Tuesday is a good day to text their ex.

That is the English invention: not astrology itself, but the friendly, simplified, mass-market version of it.

*Receipt: Kim Farnell on Alan Leo and early modern astrology; R. H. Naylor, Sunday Express, 24 August 1930; Smithsonian Magazine on the history of horoscopes; Linda Goodman, Sun Signs, 1968.*

### S27. Meat lovers: the country that eats the most of each kind
<!-- code: F205 -->

Per person, not total tonnage. These are FAO food-supply figures for 2024, which measure what is available to eat, not what actually lands on a plate. Small countries can be skewed by imports, tourism and a bad harvest, so treat the numbers as a ranking, not a diet diary.

| Kind | Champion | kg per person per year | Runners-up |
|---|---|---:|---|
| Sheep and goat | Mongolia | 58.1 | Bahrain 23.5; Tonga 19.8 |
| Beef | Argentina | 47.6 | Zimbabwe 46.7; United States 38.2 |
| Horse | Kazakhstan | 7.6 (2025) | Central Asia dominates |
| Freshwater fish | Cambodia | 29.1 | Laos 26.6; Myanmar 25.8 |
| Seafood (all aquatic animals) | Iceland | 86.4 | Kiribati 72.8; Hong Kong 69.4 |
| Chicken | Tonga | 102.1 | Saint Vincent 87.3; Guyana 82.0 |

Mongolia's win makes more sense when you remember the livestock outnumber the people. Sheep and goats are not a special-occasion food there; they are the food system. The figure still swings from year to year, but it is far ahead of everyone else.

Argentina is asado country: grass-fed cattle, weekend grills and a national preference for beef. Zimbabwe is close behind. The United States is third, which is high for a country that also eats a lot of chicken.

Kazakhstan leads horse meat. Kazy, beshbarmak and kumis are not novelties there; they are ordinary food. The 7.6 kg figure is from 2025 national statistics. The FAO's broader "other meat" category hides horses inside game and camel, so it is worth naming separately.

Cambodia and Laos are freshwater powers. The Mekong and Tonle Sap supply fish paste, dried fish and daily protein. That is why the fish category here is freshwater and diadromous fish, not all seafood.

Iceland leads seafood overall. The fishing industry is enormous, but fish is also a normal part of the Icelandic diet. Tonga's chicken number is the one to be careful with. Tiny island states can be inflated by imports and tourism. Israel is the larger-country champion at 70.3 kg; the United States is 55.7 kg.

*Receipt: FAOSTAT Food Balance Sheets, 2024, food supply quantity (kg/capita/yr); Kazakhstan national statistics via Xinhua, 2026. Beef means bovine meat; sheep means mutton and goat; fish means freshwater and diadromous fish; seafood means all aquatic animals.*

### S28. The biggest drinkers — and why they drink so much
<!-- code: F206 -->

On the WHO's total-alcohol measure, the top three in 2018 were Seychelles at 20.5 litres of pure alcohol per adult, Uganda at 15.1, and the Czech Republic at 14.45. That is pure alcohol, not litres of beer. A standard drink contains about 14 grams of it.

Seychelles is a small island state with a lot of visitors. The total includes unrecorded alcohol and tourist consumption, so a busy tourist year can push a small country up the table. It is not proof that every resident drinks twice as much as the next person.

Uganda's number is powered by home brewing. Banana beer, millet beer and waragi, a strong banana spirit, are made and sold outside the formal market. The WHO tries to estimate unrecorded alcohol, and Uganda has a lot of it. The drinks are local, cheap and often strong.

Czechia is beer. The country has the highest beer consumption per person in the world, and the pub is a daily institution rather than a special occasion. Pilsner Urquell and Budvar are the famous names, but the important part is the culture: beer is cheap, widely available and drunk with food.

The ranking changes if you count only recorded sales. Then the European drinking countries crowd the top. The top three are not one story. One is tourism, one is home brewing, and one is beer.

*Receipt: WHO Global Information System on Alcohol and Health, total alcohol per capita, 2018; WHO estimates of unrecorded and tourist consumption; Czech beer-consumption statistics.*

"""

p = MS / "08-unplaced.md"
s = p.read_text(encoding="utf-8")
assert "<!-- code: F204 -->" not in s
s = s.rstrip() + new_facts
p.write_text(s, encoding="utf-8")
print("F204-F206 added")

p = ROOT / "tools" / "build_site.py"
s = p.read_text(encoding="utf-8")
m = re.search(r"BOOK_ORDER = \[(.*?)\n\]", s, re.S)
order = re.findall(r'"(F\d+)"', m.group(1))
assert "F146" in order and "F020" in order
order.insert(order.index("F146") + 1, "F204")
idx = order.index("F020")
order[idx + 1:idx + 1] = ["F205", "F206"]
assert len(order) == len(set(order))
block = "BOOK_ORDER = [\n" + "".join(f'    "{c}",\n' for c in order) + "]"
s = s[:m.start()] + block + s[m.end():]

# Theme overrides for the three new facts.
needle = '    "F202": "body",   # ABCC11 body odor and submarines'
assert needle in s
s = s.replace(
    needle,
    needle + '\n    "F204": "belief", # modern horoscope astrology\n    "F205": "food",   # meat consumption by country\n    "F206": "food",   # alcohol consumption by country',
    1,
)
p.write_text(s, encoding="utf-8")
print("BOOK_ORDER count", len(order))
