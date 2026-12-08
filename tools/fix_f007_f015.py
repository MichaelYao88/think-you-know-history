#!/usr/bin/env python3
from pathlib import Path
p = Path("manuscript/01-ch1-2.md")
s = p.read_text(encoding="utf-8")

old = """In 1981, American Airlines launched the AAirpass: a lifetime unlimited first-class ticket for $250,000, with an optional companion pass for $150,000.

Steven Rothstein bought one and used it aggressively — reportedly more than 10,000 flights. He booked flights to earn miles and used the companion pass to bring guests. American revoked his pass in 2008, accusing him of fraud. The company sued; a jury found for American.

The exact flight count is widely reported but not independently verified. The pass, the price, and the revocation are documented.

Video: Half as Interesting, ~6.3M views. Verdict: documented, with disputed details."""
new = """In 1981, American Airlines was losing money and looking for cash. Its president, Robert Crandall, tried an unusual fundraiser: sell the airline's best customers a lifetime unlimited first-class ticket. The price was $250,000, with a companion pass for another $150,000. Only a few dozen people bought one before the airline discontinued the offer in 1994.

Steven Rothstein, a Chicago investment banker, was one of them. He paid $383,000 for the pass and the companion seat in 1987. Over the next two decades he took more than 10,000 flights and flew millions of miles. He went to London a dozen times a month, flew to Ontario for a sandwich, and used the companion seat to bring friends, family, and sometimes strangers.

The contract said unlimited, and Rothstein treated it that way. He made thousands of reservations and canceled most of them. American's revenue integrity team later calculated that he and another pass holder, Jacques Vroom, were costing the airline about $1 million a year each. In 2008 the airline revoked Rothstein's pass for fraudulent use, including booking companion seats under fictitious names and giving them to strangers at the gate. Vroom was accused of selling his companion seat.

Rothstein sued. American filed for Chapter 11 bankruptcy in 2011, which stalled the case, and the two sides settled out of court by the end of 2012. The exact flight count is widely reported but not independently verified. The pass, the price, the revocation, and the fake-name accusation are documented.

The bankruptcy in the story belongs to American, which filed for Chapter 11 in 2011. Rothstein has said he wishes he had never bought the thing."""
assert old in s
s = s.replace(old, new, 1)

s = s.replace(
    "## Fortune cookies were invented by Japanese Americans, not Chinese Americans",
    "## Fortune cookies aren't Chinese or even Chinese-American",
    1,
)
old2 = """They are not Chinese. They were popularised by Japanese immigrants in California — most accounts point to Makoto Hagiwara at the Japanese Tea Garden in Golden Gate Park around 1914 — and were later adopted by Chinese restaurants."""
new2 = """They are not Chinese, and they are not Chinese-American. They were popularised by Japanese immigrants in California — most accounts point to Makoto Hagiwara at the Japanese Tea Garden in Golden Gate Park around 1914 — and were later adopted by Chinese restaurants. The cookie is Japanese-American."""
assert old2 in s
s = s.replace(old2, new2, 1)

p.write_text(s, encoding="utf-8")
print("F007 and F015 updated")
