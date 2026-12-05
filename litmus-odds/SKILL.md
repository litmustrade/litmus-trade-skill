---
name: litmus-odds
description: >-
  Litmus Odds. Checks one trade before you risk money: give the market, buy or
  sell, entry, stop and target, and it replays the rest of the trade 10,000
  times from real past minutes at the same time of day, then places the same
  stop and target on every past session (up to 500), after spread, slippage
  and fees. Ends with one verdict: Proof, Coin flip or Hype. Bitcoin, Ethereum,
  Solana, gold, forex, Nasdaq 100, S&P 500, Dow, SPY, QQQ, and 50 US stocks
  (stocks with a Builder key). Use when the user says "what are the odds",
  "check this trade", "should I take this trade", "is this setup any good",
  "replay this trade", "monte carlo this", "backtest this entry", or gives an
  entry, stop and target.
argument-hint: "[market buy|sell entry stop target]"
---

# litmus-odds

Before a trade, ask one honest question: if this plays out like the past,
how often does this exact entry, stop and target win, after costs?

`${CLAUDE_SKILL_DIR}` is this skill's folder.

```bash
python3 "${CLAUDE_SKILL_DIR}/odds.py" markets
python3 "${CLAUDE_SKILL_DIR}/odds.py" check btc buy --entry 90000 --stop 89100 --target 91800
python3 "${CLAUDE_SKILL_DIR}/odds.py" check gold sell --entry 3590 --stop 3605 --target 3560 --hold 240
python3 "${CLAUDE_SKILL_DIR}/odds.py" check nvda buy --entry 180 --stop 178 --target 184 --when 2026-11-24T10:00-05:00
python3 "${CLAUDE_SKILL_DIR}/odds.py" check es buy --entry 6800 --stop 6790 --target 6820 --json
```

Free: 3 checks a day, no key, everything except US stocks. With a Builder
key (`LITMUS_API_KEY=lt_...`, from https://litmustrade.live/developers/):
200 checks a day and the 50 US stocks.

## Steps

1. Get the market, side, entry, stop and target from the user. If they gave
   only an idea ("buy gold on this pullback"), ask for the three prices. Do
   not invent them.
2. Run `odds.py check ...`. Add `--hold` if they say how long they will stay
   in, `--when` if the trade is in the past (then the tool also shows what
   really happened).
3. Tell the user, in this order: the verdict line, the replay odds (target
   first / stop first / neither), the real history line, then the notes
   exactly as printed. Say the seed.
4. If the verdict is Coin flip or Hype, say so plainly. Do not dress it up.
   If the replays and the history disagree, trust the history more and say so.
5. Say once that this is built from past prices and is not a prediction.

## How it works

- **Replays.** Each minute after the entry is a real past minute from the
  same time of day (plus or minus 5 minutes) out of the last 60 sessions,
  scaled to the current price. Inside every minute the stop is checked
  before the target. A gap through a level fills at the open, not the level.
- **Real history.** The same stop and target distances (in % of price) are
  placed at the same time of day on every past session we have and walked
  through the real 1-minute bars. That is what really happened.
- **Costs.** Spread, slippage and fees per market come off every trade.
- **Verdict.** Proof = both clearly positive after costs. Hype = clearly
  negative. Everything else is a Coin flip. Real history counts 60%, the
  replays 40%.

Data: Litmus Trade's clean 1-minute bars (crypto from Binance, gold and forex
from HistData/Dukascopy, US stocks from Alpaca SIP). Every result prints the date of the latest bar.

## Rules

- Never place orders. This skill only reads odds.
- Never present the result as a promise. The past can't know tomorrow's news.
