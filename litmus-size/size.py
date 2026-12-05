#!/usr/bin/env python3
"""Litmus trade size: how big to trade so a stop-out costs only what you planned. Offline, no installs."""
import argparse, sys

# market -> (point value per 1 lot / 1 unit in USD for 1.0 price move, unit name)
SPEC = {"gold": (100, "lots (100 oz)"), "silver": (5000, "lots (5,000 oz)"), "eurusd": (100000, "lots"), "gbpusd": (100000, "lots"),
        "audusd": (100000, "lots"), "nzdusd": (100000, "lots"), "usdjpy": (None, "lots"), "usdcad": (None, "lots"), "usdchf": (None, "lots"),
        "nq": (20, "NQ contracts ($20/pt)"), "mnq": (2, "MNQ contracts ($2/pt)"), "es": (50, "ES contracts ($50/pt)"), "mes": (5, "MES contracts ($5/pt)"),
        "us30": (1, "CFD units ($1/pt)"), "nas100": (1, "CFD units ($1/pt)"), "spx500": (1, "CFD units ($1/pt)"), "btc": (1, "BTC"), "eth": (1, "ETH"), "stock": (1, "shares")}


def main():
    ap = argparse.ArgumentParser(description="Position size from account, risk % and stop")
    ap.add_argument("market", help=", ".join(SPEC)); ap.add_argument("--account", type=float, required=True); ap.add_argument("--risk", type=float, default=1.0, help="%% of account")
    ap.add_argument("--entry", type=float, required=True); ap.add_argument("--stop", type=float, required=True)
    a = ap.parse_args(); mk = a.market.lower()
    if mk not in SPEC: print("Unknown market. Use one of:", ", ".join(SPEC)); return 1
    pv, unit = SPEC[mk]; dist = abs(a.entry - a.stop)
    if dist <= 0: print("Stop must differ from entry."); return 1
    if pv is None: pv = 100000 / a.entry   # USD-base pairs: P/L is in the quote currency, convert at the entry price
    risk_usd = a.account * a.risk / 100; size = risk_usd / (dist * pv)
    dec = 2 if "lots" in unit else 0 if unit in ("shares",) or "contracts" in unit else 4
    rounded = int(size * 10**dec) / 10**dec if dec else int(size)
    print(f"Risk {a.risk:g}% of {a.account:,.2f} = {risk_usd:,.2f} USD. Stop is {dist:g} away.")
    print(f"Trade size: {rounded:,} {unit} (exact {size:.4f}; rounded DOWN so you never risk more than planned).")
    if rounded == 0: print("That's below the smallest size. Use a smaller instrument (micro contract, mini lot) or a closer stop.")
    print("Check the odds of the trade first: /litmus-odds")
    return 0


if __name__ == "__main__":
    sys.exit(main())
