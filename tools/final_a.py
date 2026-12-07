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

apply("manuscript/04-ch8-9.md", [
("""The school list — sight, hearing, smell, taste, touch — is a simplification. Proprioception is the sense of where your body parts are; it is how you can touch your nose with your eyes closed. Balance is the vestibular system, in the inner ear. Temperature, pain, and interoception (the sense of your internal organs) are separate systems.

The count depends on how you define a sense. Some lists run past twenty. The five-sense list is a useful teaching tool, not a census.""",
"""The school list — sight, hearing, smell, taste, touch — is a simplification. Proprioception is the sense of where your body parts are; it is how you can touch your nose with your eyes closed. Balance is the vestibular system, in the inner ear.

Then there is nociception (pain), thermoception (temperature), interoception (the state of your internal organs), and the sense of hunger and thirst. Some lists include magnetoreception or the sense of time.

The count depends on how you define a sense. Some lists run past twenty. The five-sense list is a useful teaching tool, not a census."""),

("""Arab and Persian scholars, including al-Khwarizmi, carried them to the West. The word "algorithm" comes from his name.

The numerals — including the zero — were developed in India and spread through the Islamic world. Europe learned them from Arab scholars, and called them "Arabic" because that is where they came from, not where they were invented.""",
"""Arab and Persian scholars, including al-Khwarizmi, carried them to the West. The word "algorithm" comes from his name.

The numerals — including the zero — were developed in India and spread through the Islamic world. Europe learned them from Arab scholars, and called them "Arabic" because that is where they came from, not where they were invented.

Fibonacci's *Liber Abaci* (1202) helped popularise them in Europe. The zero was the breakthrough: a placeholder that made positional notation work. Before it, arithmetic was done with an abacus or with clumsy Roman numerals."""),

("""In a 1966 Gallup poll, 63% of Americans viewed him unfavourably. About a third viewed him favourably.

He was a controversial figure, disliked by much of the country, and monitored by the FBI. The national holiday came later, after the assassination, after the myth.

The 1966 poll came after the Selma marches and the Voting Rights Act. He was seen as a agitator by many white Americans, and as too moderate by some Black activists.""",
"""In a 1966 Gallup poll, 63% of Americans viewed him unfavourably. About a third viewed him favourably.

He was a controversial figure, disliked by much of the country, and monitored by the FBI. J. Edgar Hoover's bureau tapped his phones and tried to discredit him. The national holiday came later: it was signed into law in 1983, after a long campaign, and first observed in 1986.

The 1966 poll came after the Selma marches and the Voting Rights Act. He was seen as an agitator by many white Americans, and as too moderate by some Black activists."""),
])

apply("manuscript/07-receipts.md", [
("""The order came after the Balangiga massacre, in which Filipino fighters killed dozens of US soldiers. Smith told his men that Samar was to be turned into a "howling wilderness." His subordinates carried out killings and burnings. The court-martial found him guilty and recommended dismissal; the army forced him to retire.

The order was punished with a pension.""",
"""The order came after the Balangiga massacre of 1901, in which Filipino fighters killed dozens of US soldiers. Smith told his men that Samar was to be turned into a "howling wilderness." His subordinates carried out killings and burnings. The court-martial found him guilty and recommended dismissal; the army forced him to retire.

The order was punished with a pension."""),

("""The spraying was part of Operation Ranch Hand. The herbicide was contaminated with dioxin, which persists in soil and in the food chain. Vietnamese and US veterans have both claimed health effects; the US has paid some veterans and cleaned up some sites, but the civilian claims remain contested.""",
"""The spraying was part of Operation Ranch Hand, which ran from 1961 to 1971. The herbicide was contaminated with dioxin, which persists in soil and in the food chain. Vietnamese and US veterans have both claimed health effects; the US has paid some veterans and cleaned up some sites, but the civilian claims remain contested.

The Red Cross estimate is a range, not a body count. The science on dioxin and disease is strong; the politics of compensation is not."""),

("""The US annexed the Philippines after the Spanish-American War, paying Spain $20 million. Emilio Aguinaldo's forces had already declared independence and fought the Spanish; they turned on the Americans. The war became a guerrilla conflict, and the US response included village burnings, reconcentration camps, and torture.""",
"""The US annexed the Philippines after the Spanish-American War, paying Spain $20 million in the Treaty of Paris (1898). Emilio Aguinaldo's forces had already declared independence and fought the Spanish; they turned on the Americans in 1899. The war became a guerrilla conflict, and the US response included village burnings, reconcentration camps, and torture.

The war was declared over in 1902, but resistance continued for years."""),

("""Sheol is a shadowy place where the dead go, good and bad alike. The idea of a place of punishment for the wicked appears in texts like 1 Enoch, Daniel, and 2 Maccabees, and develops further in the New Testament. Gehenna, the valley outside Jerusalem, became a metaphor for it.""",
"""Sheol is a shadowy place where the dead go, good and bad alike. The idea of a place of punishment for the wicked appears in texts like 1 Enoch, Daniel, and 2 Maccabees, and develops further in the New Testament. Gehenna, the valley outside Jerusalem, became a metaphor for it.

The timeline matters: the Hebrew Bible has Sheol, not hell. The fire-and-torment version is a Second Temple development, shaped by apocalyptic literature and, some scholars argue, Persian dualism."""),
])

apply("manuscript/08-unplaced.md", [
("""Francis Bellamy was a Baptist minister and a Christian socialist. The words "under God" were not added until 1954.

Bellamy wrote it for a children's magazine campaign to sell flags to schools. The original salute was a raised arm, changed during the Second World War because it looked like a fascist salute. "Under God" was added during the Cold War, after a campaign by the Knights of Columbus.""",
"""Francis Bellamy was a Baptist minister and a Christian socialist. The words "under God" were not added until 1954.

Bellamy wrote it in 1892 for a children's magazine campaign — the *Youth's Companion* — to sell flags to schools for the 400th anniversary of Columbus. The original salute was a raised arm, changed during the Second World War because it looked like a fascist salute. "Under God" was added during the Cold War, after a campaign by the Knights of Columbus."""),

("""The song was popular as a patriotic tune for a century before Congress made it official. It is notoriously hard to sing because the melody was written for a trained club singer, not a stadium crowd.""",
"""The song was popular as a patriotic tune for a century before Congress made it official in 1931. It is notoriously hard to sing because the melody was written for a trained club singer, not a stadium crowd.

Key wrote the words in 1814, after watching the British bombardment of Fort McHenry. The tune is "To Anacreon in Heaven," a drinking song from a London gentlemen's club."""),

("""International drug surveys consistently put Canada near the top for cannabis use and Australia near the top for cocaine. The rankings depend on the survey and the year.

Canada legalised cannabis in 2018, which makes self-reporting more reliable and use more visible. Australia's cocaine use is concentrated in cities and among young adults. The surveys measure self-reported use, so culture and legality shape the numbers.""",
"""International drug surveys consistently put Canada near the top for cannabis use and Australia near the top for cocaine. The rankings depend on the survey and the year.

Canada legalised cannabis in 2018, which makes self-reporting more reliable and use more visible. Australia's cocaine use is concentrated in cities and among young adults. The UNODC's World Drug Report and national household surveys are the main sources.

The surveys measure self-reported use, so culture and legality shape the numbers. "Most" depends on what you measure and who answers the questionnaire."""),

("""The garlic-heavy Italian food most Americans know is southern Italian, and it spread through Italian-American immigration. Northern Italy — the more populous half — uses relatively little garlic.

Northern cooking leans on butter, cream, rice, and polenta. Southern cooking leans on olive oil, tomatoes, and garlic. The immigrants who built Italian-American restaurants in New York and Chicago mostly came from the south, so their food became "Italian" in America.""",
"""The garlic-heavy Italian food most Americans know is southern Italian, and it spread through Italian-American immigration. Northern Italy — the more populous half — uses relatively little garlic.

Northern cooking leans on butter, cream, rice, and polenta. Southern cooking leans on olive oil, tomatoes, and garlic. The immigrants who built Italian-American restaurants in New York and Chicago mostly came from the south, so their food became "Italian" in America.

The big wave came between 1880 and 1920, mostly from Sicily, Campania, and Calabria — the poorest, most garlic-forward regions."""),
])

print("done D")
