#!/usr/bin/env python3
"""Litmus Check: has Litmus Trade tested this trading YouTuber's strategy? Reads the public verdicts
at litmustrade.live (no key, no pip installs, Python 3.8+)."""
import json, re, sys, urllib.request

BASE = "https://litmustrade.live"
LABEL = {"Proof": "PROOF: passed our test after costs", "Hype": "HYPE: lost money in our test after costs"}


def load():
    req = urllib.request.Request(BASE + "/data/channels.json", headers={"User-Agent": "litmus-trade-skill/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r: return json.loads(r.read())


def slug(h): return re.sub(r"[^a-z0-9]", "", (h or "").lower())


def main():
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        print("usage: check.py NAME_OR_@HANDLE_OR_YOUTUBE_LINK   |   check.py --verdict Proof [--top 20]"); return 0
    try: C = load()
    except Exception as e: print("Could not reach litmustrade.live:", e); return 1
    if sys.argv[1] == "--verdict":
        v = sys.argv[2].lower(); n = int(sys.argv[4]) if len(sys.argv) > 4 else 20
        rows = sorted([c for c in C if c["verdict"].lower() == v], key=lambda c: -(c.get("subscribers") or 0))[:n]
        for c in rows: print(f"{c['channel']} ({c.get('handle')}): {c.get('headline_claim') or ''}  {BASE}/c/{slug(c.get('handle'))}/")
        print(f"\n{len([c for c in C if c['verdict'].lower() == v])} channels rated {sys.argv[2]}. All: {BASE}/c/"); return 0
    q = " ".join(sys.argv[1:]).strip()
    m = re.search(r"youtube\.com/(@[\w.-]+)", q); q = m.group(1) if m else q
    ql = q.lower().lstrip("@"); qs = slug(q)
    hits = [c for c in C if slug(c.get("handle")) == qs] or [c for c in C if ql in c["channel"].lower() or qs and qs in slug(c.get("handle"))]
    if not hits:
        print(f"No Litmus test for '{q}' yet. Ask for one (first test is cheap): {BASE}/test/"); return 0
    for c in hits[:5]:
        print(f"{c['channel']} ({c.get('handle')}, {c.get('subscribers') or 0:,} subscribers)")
        if c.get("headline_claim"): print(f"  Claim: {c['headline_claim']}")
        print(f"  Verdict: {LABEL.get(c['verdict'], c['verdict'])}" + (f" ({c['note']})" if c.get("note") else ""))
        print(f"  Full test, trades and rules: {BASE}/c/{slug(c.get('handle'))}/")
    if len(hits) > 5: print(f"...and {len(hits) - 5} more. Be more exact.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
