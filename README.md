# Litmus Trade skills for Claude

**Know the odds before you trade.** Three free Claude skills from [Litmus Trade](https://litmustrade.live),
the site that tests trading YouTubers' strategies on years of real prices and rates them **Proof** or **Hype**.

| command | what it does |
| --- | --- |
| `/litmus-odds` | Type a market, buy or sell, entry, stop and target. It replays the rest of the trade **10,000 times** from real past minutes, then places the same stop and target on **every past session** (up to 500), after spread, slippage and fees. One verdict: **Proof, Coin flip or Hype.** |
| `/litmus-check` | Name a trading YouTuber (or paste a link). See whether their strategy held up in our test: Proof, Hype, Breakeven or Can't test yet, with the claim and the full test. 1,400+ channels. |
| `/litmus-size` | How many lots, contracts, coins or shares, so a stop-out costs only what you planned. Rounds down, works offline. |

Markets for `/litmus-odds`: Bitcoin, Ethereum, Solana, gold, EUR/USD, GBP/USD, USD/JPY, AUD/USD, USD/CAD,
GBP/JPY, Nasdaq 100, S&P 500, Dow 30, SPY, QQQ, and 50 liquid US stocks (TSLA, NVDA, AAPL, AMD, META...).

Plain Python 3.8+, nothing to pip install. Nothing here can place an order.

## Install

Paste this into Claude:

```
https://github.com/litmustrade/litmus-trade-skill

install skill
```

Or as a plugin in Claude Code:

```
/plugin marketplace add litmustrade/litmus-trade-skill
/plugin install litmus-trade-skill@litmus-trade-skill
```

Or copy the folders:

```bash
git clone https://github.com/litmustrade/litmus-trade-skill.git
cp -r litmus-trade-skill/litmus-* ~/.claude/skills/
```

## Example

```
> /litmus-odds nq buy, entry 25800, stop 25700, target 26000

Nasdaq 100 BUY  entry 25800  stop 25700  target 26000  (2.0R, risk 0.388%)

10,000 replays (seed 19, last 60 sessions):
  target first 27%   stop first 67%   neither 5.9%
  average -0.11R per trade after costs

Real history: same time of day, same % stop and target, 401 sessions:
  48 target, 163 stop.  Won 44.1%.  Average -0.04R

VERDICT: Coin flip. No clear edge after costs.
```

Most trades come out a coin flip. That is the honest answer, and it is worth knowing before the money goes in.

## Free and paid

- **Free, no key:** `/litmus-check` and `/litmus-size` always. `/litmus-odds`: 3 checks a day on crypto, gold, forex and US indexes.
- **Builder plan** ([litmustrade.live/developers](https://litmustrade.live/developers/)): set `LITMUS_API_KEY=lt_...`
  for 200 Odds checks a day, the 50 US stocks, and the full Litmus API (every test, every trade, strategy tests on request).
- On the web: the same Odds tool is on the free [Litmus Desk](https://litmustrade.live/desk/).

## How the odds are worked out

1. **Replays.** Each minute after your entry is a real past minute from the same time of day (plus or minus 5 minutes),
   taken from the last 60 sessions and scaled to your price. Inside every minute the stop is checked before the target.
   A gap through your stop fills at the open, not at your stop.
2. **Real history.** Your stop and target distances (in % of price) are placed at the same time of day on every past
   session we have and walked through the real 1-minute bars. That is what really happened, not a simulation.
3. **Costs.** Spread, slippage and fees for that market come off every trade.
4. **Verdict.** Proof = clearly positive after costs in both. Hype = clearly negative. Anything else is a Coin flip.

Not a prediction. News, earnings and halts can do things the past never did.

## Credit

The replay idea comes from the Time Machine in
[Jakeschincariol/day-trader-skill](https://github.com/Jakeschincariol/day-trader-skill) (MIT, (c) 2026 Jake Schincariol).
Litmus Odds rebuilds it on 1-minute bars, adds the real-history check, per-market costs and forex, gold, crypto and index
markets. Thank you, Jake.

MIT licence. Made by Litmus Trade.
