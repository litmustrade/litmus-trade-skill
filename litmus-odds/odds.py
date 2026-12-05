#!/usr/bin/env python3
"""Litmus Odds: check one trade before you take it. Calls litmustrade.live (no pip installs, Python 3.8+).

Free: 3 checks a day on crypto, gold, forex and US indexes, no key.
Builder plan: set LITMUS_API_KEY=lt_... for 200 checks a day and 50 US stocks (https://litmustrade.live/developers/).
"""
import argparse, json, os, sys, urllib.request, urllib.error

BASE = "https://litmustrade.live"


def call(path, body=None):
    key = os.environ.get("LITMUS_API_KEY", "").strip()
    url = BASE + ("/api/v1/odds" if key else path)
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json", "User-Agent": "litmus-trade-skill/1.0"})
    if key: req.add_header("Authorization", "Bearer " + key)
    try:
        with urllib.request.urlopen(req, timeout=40) as r: return json.loads(r.read())
    except urllib.error.HTTPError as e:
        try: return json.loads(e.read())
        except Exception: return {"error": f"HTTP {e.code}"}
    except Exception as e:
        return {"error": f"Could not reach litmustrade.live: {e}"}


def show(r):
    if r.get("error"):
        print("Error:", r["error"] + (f" See {BASE}{r['upgrade']}" if r.get("upgrade") else "")); return 1
    m, h, v = r["replays"], r["history"], r["verdict"]
    print(f"{r['label']} {r['side'].upper()}  entry {r['entry']:g}  stop {r['stop']:g}  target {r['target']:g}  ({r['rr']}R, risk {r['risk_pct']}%)")
    print(f"Entry time {r['entry_slot']}, hold up to {r['hold_minutes']} min. Costs {r['cost_r']}R a trade. Data up to {r['data_until']}.")
    print(f"\n{m['n']:,} replays (seed {m['seed']}, last {m['pool_sessions']} sessions):")
    print(f"  target first {m['target_first']}%   stop first {m['stop_first']}%   neither {m['neither']}%   green {m['green']}%")
    print(f"  price at the end: median {m['end_median']:g}, 90% between {m['end_p5']:g} and {m['end_p95']:g}")
    print(f"  average {m['avg_r']:+.3f}R per trade after costs")
    if h["n"]:
        print(f"\nReal history: same time of day, same % stop and target, {h['n']} sessions ({h['since']} to {h['until']}):")
        print(f"  {h['target']} target, {h['stop']} stop, {h['neither']} still open.  Won {h['win']}%.  Average {h['avg_r']:+.3f}R, total {h['total_r']:+.1f}R")
    if r.get("actual"):
        a = r["actual"]; print("\nWhat really happened:", a["note"] if a.get("far") else f"hit the {a['result']} after {a['minutes']} min, {a['r']:+.2f}R")
    print(f"\nVERDICT: {v['label']}. {v['line']}")
    for n in v["notes"]: print("  -", n)
    print(f"\nNot a prediction. Full method: {BASE}/desk/  ·  open in the app: {BASE}/app/#desk/odds")
    if "left_today" in r: print(f"Checks left today: {r['left_today']}")
    return 0


def main():
    ap = argparse.ArgumentParser(description="Litmus Odds: Proof, Coin flip or Hype for one trade")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("markets", help="list the markets")
    c = sub.add_parser("check", help="check one trade")
    c.add_argument("market"); c.add_argument("side", choices=["buy", "sell"])
    c.add_argument("--entry", type=float, required=True); c.add_argument("--stop", type=float, required=True); c.add_argument("--target", type=float, required=True)
    c.add_argument("--hold", type=int, help="minutes, max 4320 (US stocks always close at 4 PM New York)")
    c.add_argument("--when", help="entry time, ISO e.g. 2026-11-24T10:00-05:00 (default: now)")
    c.add_argument("--json", action="store_true")
    a = ap.parse_args()
    if a.cmd == "markets":
        r = call("/api/odds/markets")
        if r.get("error"): print("Error:", r["error"]); return 1
        g = {}
        for m in r["markets"]: g.setdefault(m["group"], []).append(f"{m['id']} ({m['label']})")
        for k, v in g.items(): print(f"{k}: " + ", ".join(v))
        return 0
    body = dict(market=a.market.lower(), side=a.side, entry=a.entry, stop=a.stop, target=a.target)
    if a.hold: body["hold"] = a.hold
    if a.when: body["when"] = a.when
    r = call("/api/odds/check", body)
    if a.json: print(json.dumps(r, indent=1)); return 0 if not r.get("error") else 1
    return show(r)


if __name__ == "__main__":
    sys.exit(main())
