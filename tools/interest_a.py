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

apply("manuscript/07-receipts.md", [
("""It happened during the Second World War. Policy and war logistics were major factors.

The Japanese had taken Burma, cutting off rice imports. The British colonial government prioritised military needs and the cities. Rice was diverted, hoarded, and priced out of reach. Cyclones and crop failures made it worse. People died in the streets of Calcutta and in the villages.

Winston Churchill's government refused repeated requests for food relief. The famine was not a natural disaster. It was a distribution failure with a body count.

*Receipt: Famine inquiry commission, 1945; modern scholarship.*""",
"""It happened during the Second World War. Policy and war logistics were major factors.

The Japanese had taken Burma, cutting off rice imports. In 1942, the British colonial government launched a "denial policy" in Bengal — destroying boats and rice stocks to deny them to a possible Japanese invasion. That removed the transport and reserves that rural people depended on.

Then the military took priority. Rice was diverted to the army and the cities. Hoarding and price rises put food out of reach. A cyclone and crop failures made it worse. People died in the streets of Calcutta and in the villages.

Winston Churchill's government refused repeated requests for food relief. The Famine Inquiry Commission reported in 1945. The famine was not a natural disaster. It was a distribution failure with a body count.

*Receipt: Famine Inquiry Commission, 1945; modern scholarship on the Bengal famine.*"""),

("""The CIA overthrew elected president Jacobo Árbenz after his land reform took unused land from the United Fruit Company. The operation was code-named PBSuccess.

Árbenz had legalised the Communist Party and redistributed uncultivated land, including United Fruit's holdings. The company lobbied Washington; the Eisenhower administration saw a Soviet foothold. The CIA trained and supplied a small exile force, ran propaganda, and bombed the capital. Árbenz resigned.

The banana company was a foreign policy actor.

*Receipt: CIA declassified history; PBSuccess files.*""",
"""The CIA overthrew elected president Jacobo Árbenz after his land reform took unused land from the United Fruit Company. The operation was code-named PBSuccess.

Árbenz's Decree 900 in 1952 expropriated unused land and distributed it to peasants. United Fruit lost about 400,000 acres; the compensation was based on the company's own tax valuation, which it had undervalued. The company lobbied Washington. The Eisenhower administration saw a Soviet foothold.

The CIA spent a few million dollars, trained a small exile force under Castillo Armas, ran a radio propaganda campaign, and bombed the capital. Árbenz resigned in June 1954. Castillo Armas took power, reversed the land reform, and the country slid into a civil war that killed about 200,000 people.

The banana company was a foreign policy actor.

*Receipt: CIA declassified history; PBSuccess files; Nick Cullather, Secret History."""),
])

apply("manuscript/04-ch8-9.md", [
("""A white mob destroyed the Greenwood district of Tulsa — a thriving Black neighbourhood known as "Black Wall Street." Hundreds were killed; thousands were left homeless. For decades, it was barely mentioned in public memory.

The district was prosperous: businesses, doctors, lawyers, a community built against the odds. It was destroyed in hours. The official response was to blame the victims, and then to forget. The story resurfaced decades later, and the city is still arguing about reparations.

*Receipt: Oklahoma Commission to Study the Tulsa Race Riot, 2001.*""",
"""A white mob destroyed the Greenwood district of Tulsa — a thriving Black neighbourhood known as "Black Wall Street." Hundreds were killed; thousands were left homeless. For decades, it was barely mentioned in public memory.

The trigger was a familiar lie: a Black teenager was accused of assaulting a white woman in an elevator. A white mob gathered, and the violence escalated. Greenwood was burned block by block. Estimates of the dead run from dozens to several hundred; about 10,000 people were left homeless. Some accounts describe airplanes dropping firebombs on the neighbourhood.

The official response was to blame the victims, then to bury the story. The 2001 commission documented the destruction and called for reparations. The city is still arguing about them.

*Receipt: Oklahoma Commission to Study the Tulsa Race Riot, 2001.*"""),

("""In 1849, while serving in Congress, Lincoln received Patent No. 6,469 for "A Device for Buoying Vessels Over Shoals." It was a set of inflatable air chambers attached to a boat's hull, designed to lift it over shallow water.

The patent was never commercialized. The device was never built. Lincoln is the only US president to hold a patent.

*Receipt: US Patent 6,469, 22 May 1849.*""",
"""In 1849, while serving in Congress, Lincoln received Patent No. 6,469 for "A Device for Buoying Vessels Over Shoals." It was a set of inflatable air chambers attached to a boat's hull, designed to lift it over shallow water.

The idea came from his flatboat trips on the Mississippi and the Great Lakes, where boats had to be unloaded or dragged over sandbars. The patent model — a small wooden boat with adjustable floats — is in the Smithsonian.

The device was never built or commercialized. Lincoln is the only US president to hold a patent.

*Receipt: US Patent 6,469, 22 May 1849; Smithsonian National Museum of American History.*"""),
])

print("done A")
