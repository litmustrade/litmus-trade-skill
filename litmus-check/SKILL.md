---
name: litmus-check
description: >-
  Litmus Check. Looks up whether a trading YouTuber's strategy held up when
  Litmus Trade tested it on years of real prices after costs: Proof, Hype,
  Breakeven or Can't test yet, with the claim and a link to the full test.
  1,400+ channels. Use when the user names a trading YouTuber or pastes a
  YouTube channel or video link and asks "does this work", "is this guy
  legit", "is this strategy real", "proof or hype", or "has anyone tested
  this", or asks for "strategies that actually passed".
argument-hint: "[channel name, @handle or YouTube link]"
---

# litmus-check

```bash
python3 "${CLAUDE_SKILL_DIR}/check.py" "@TheMovingAverage"
python3 "${CLAUDE_SKILL_DIR}/check.py" "https://www.youtube.com/@SomeTrader/videos"
python3 "${CLAUDE_SKILL_DIR}/check.py" --verdict Proof --top 20
```

## Steps

1. Run `check.py` with the name, handle or link the user gave.
2. Say the verdict first, then the channel's claim, then the link to the full
   test. Read the verdict exactly as printed. Never upgrade a Hype or a
   Breakeven.
3. If there is no test yet, say so and give the link to ask for one.
4. If the user wants to take one of the channel's trades, offer
   `/litmus-odds` with their entry, stop and target.

Verdicts come from Litmus Trade's tests of each channel's own rules on years
of real prices, after spread, slippage and fees. Free, no key.
