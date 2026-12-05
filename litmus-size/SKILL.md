---
name: litmus-size
description: >-
  Trade size calculator. Works out how many lots, contracts, coins or shares
  to trade so that hitting the stop costs exactly the % of the account the
  user planned (rounded down). Gold, silver, forex, Nasdaq/S&P futures and
  micros, index CFDs, Bitcoin, Ethereum, stocks. Offline. Use when the user
  asks "how many lots", "position size", "how big should I trade", "lot
  size for gold", or after /litmus-odds when they still want the trade.
argument-hint: "[market --account N --risk % --entry P --stop P]"
---

# litmus-size

```bash
python3 "${CLAUDE_SKILL_DIR}/size.py" gold --account 10000 --risk 1 --entry 3590 --stop 3580
python3 "${CLAUDE_SKILL_DIR}/size.py" mnq --account 50000 --risk 0.5 --entry 25800 --stop 25760
python3 "${CLAUDE_SKILL_DIR}/size.py" stock --account 5000 --risk 1 --entry 180 --stop 177.5
```

1. Get account size, risk % (suggest 1% if they have none), entry and stop.
2. Run it and give the size exactly as printed. It rounds down on purpose.
3. If the size rounds to zero, say so and suggest a micro contract or a
   closer stop. Never round up.
