#!/usr/bin/env python3
"""Loop keeper checker for the Advanced Loop System.

Reads a lanes status JSON file and reports, per lane: idle time,
blocked items, pending owner items, and whether the next dispatch is written.
Usage:
  python3 scripts/loop_keeper.py lanes.json [--idle-minutes 60]

lanes.json shape:
  {"lanes": [{"name": "outreach", "last_landing": "2026-01-01T09:00:00Z",
              "next_dispatch": "batch 12", "blocked": ["item 4: rate limit"],
              "pending_owner": ["approve exact text for lead 9"]}]}
Exit code 0 = all lanes moving, 1 = attention needed.
"""
import argparse
import json
import sys
from datetime import datetime, timezone


def parse_time(value):
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def check_lanes(data, idle_minutes=60, now=None):
    now = now or datetime.now(timezone.utc)
    problems = []
    for lane in data.get("lanes", []):
        name = lane.get("name", "?")
        last = lane.get("last_landing")
        if last:
            idle = (now - parse_time(last)).total_seconds() / 60
            if idle > idle_minutes:
                problems.append(f"{name}: idle {int(idle)} minutes, fresh dispatch needed this run")
        else:
            problems.append(f"{name}: no last landing recorded")
        if not lane.get("next_dispatch"):
            problems.append(f"{name}: next dispatch not written")
        for blocked in lane.get("blocked", []):
            problems.append(f"{name}: blocked item parked, line keeps moving: {blocked}")
        for pending in lane.get("pending_owner", []):
            problems.append(f"{name}: PENDING OWNER, funnel to main chat now: {pending}")
    return problems


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lanes", help="Path to lanes status JSON")
    parser.add_argument("--idle-minutes", type=int, default=60)
    args = parser.parse_args()
    with open(args.lanes, encoding="utf-8") as fh:
        data = json.load(fh)
    problems = check_lanes(data, idle_minutes=args.idle_minutes)
    if problems:
        print("LOOP KEEPER: attention needed")
        for problem in problems:
            print(f"  - {problem}")
        return 1
    print("LOOP KEEPER: all lanes moving, next dispatches written, nothing pending.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
