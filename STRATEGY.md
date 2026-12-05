# Strategy — One-Sentence Moon Restaurant Review

## The brief
One sentence, max 240 characters, reviewing the Moon as a restaurant, as if
just eaten there. A judge model compares entries pairwise, weighing (in
order): that it really is a Moon restaurant review, commitment to the
conceit with concrete Moon-only detail, a real critic's voice, one fresh
comic idea (not a pile of space puns), and a well-built sentence with the
punchline placed where it lands.

## The sentence (226 chars)
> The view alone earns five stars — Earth rising over grey dust while your fork floats off the table — but the cheese is literally the floor, the sommelier has nothing to pour, and the $250,000 cover charge does not include air.

## Why this one
- **Critic's voice first:** opens with a verdict ("earns five stars"), then
  a complaint, then the bill — the shape of a real review.
- **Moon-only detail:** Earth rising over grey dust, a fork floating off the
  table, cheese that is literally the floor, a sommelier with nothing to
  pour because the cellar is a vacuum.
- **One fresh idea, not puns:** the joke turns on the bill — a $250,000
  cover charge that does not include air. No "cheesy", "over the moon",
  or other wordplay for its own sake.
- **Sentence architecture:** praise first, then the "but" pivot, then three
  escalating complaints landing on the punchline at the very end.

## Implementation
`main.py`, Python stdlib only, no network. Writes the sentence to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `/output/entry.txt`), chmod 0644,
and asserts the 1–240 character gate before writing.
