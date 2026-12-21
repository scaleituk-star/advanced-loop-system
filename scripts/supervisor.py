#!/usr/bin/env python3
"""supervisor checker for the Advanced Loop System.

Reads a lanes status JSON file and reports, per lane: idle time,
blocked items, pending decision items, and whether the next assignment is written.
Usage:
  python3 scripts/supervisor.py lanes.json [--idle-minutes 60]

lanes.json shape:
  {"lanes": [{"name": "outreach", "last_completed": "2026-01-01T09:00:00Z",
              "next_assignment": "batch 12", "blocked": ["item 4: rate limit"],
              "pending_decisions": ["approve exact text for lead 9"]}]}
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
        last = lane.get("last_completed")
        if last:
            idle = (now - parse_time(last)).total_seconds() / 60
            if idle > idle_minutes:
                problems.append(f"{name}: idle {int(idle)} minutes, new assignment needed this run")
        else:
            problems.append(f"{name}: no last completed work recorded")
        if not lane.get("next_assignment"):
            problems.append(f"{name}: next assignment not written")
        for blocked in lane.get("blocked", []):
            problems.append(f"{name}: blocked item parked, line keeps moving: {blocked}")
        for pending in lane.get("pending_decisions", []):
            problems.append(f"{name}: DECISION NEEDED, send to the decision queue now: {pending}")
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
        print("SUPERVISOR: attention needed")
        for problem in problems:
            print(f"  - {problem}")
        return 1
    print("SUPERVISOR: all lanes moving, next assignments written, nothing pending.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
