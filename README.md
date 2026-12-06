# Think You Know History — Fact Repository

Source of truth for two books:

| Book | Audience | Format | Status |
|---|---|---|---|
| **Stocking Stuffer** — *Think You Know History?* | Dads, history buffs, gift buyers | 5.5×8.5, ~140 pp, 75 facts, $12.99 | drafting |
| **The Receipts** — heavy counter-history | Readers, self-purchase | 6×9, ~200 pp, 30–40 entries, $18.99 | outline |

## Layout

```
data/facts.yaml     every fact, with source, tier, and book assignment
data/triage.md      verification notes — what's solid, what needs work, what's cut
books/              chapter outlines per book
assets/covers/      cover art
```

## Fact schema

```yaml
- id: SS-001
  book: stocking        # stocking | receipts
  chapter: Party Tricks
  hook: one-line question
  fact: the claim, 2–3 sentences
  receipt: source you could hand a hostile reviewer
  turn: one sentence — why it matters
  tier: A              # A documented | B contested, frame carefully | C cut
  status: draft        # draft | verified | cut
```

## Tiers

- **A** — documented and safe to state plainly.
- **B** — real but contested, or true only with precise framing. Keep the caveat in the text.
- **C** — distorted, unsourced, or commercially radioactive. Do not publish.

## Rules

1. No fact ships without a receipt.
2. Tier B facts carry their caveat in the prose, not just the notes.
3. Tier C stays in the repo as a record of why it was cut.
4. The stocking stuffer is gift-safe: no incest, no religious scandal, no atrocity detail. Those go to *The Receipts*.
