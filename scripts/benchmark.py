#!/usr/bin/env python3
"""Deterministic benchmark for the Advanced Loop System runnable layer.

Runs labelled scenarios against the council gate, loop keeper and secret
scanner. Exit 0 only when every scenario behaves as labelled.
Usage: python3 scripts/benchmark.py
"""
import os
import sys
import tempfile
import time
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import council_gate
import loop_keeper
import secret_scan

BASE = {
    "id": "bench", "title": "Benchmark item", "lane": "outreach", "fit": True,
    "facts_verified": True, "route_live": True, "document_ready": True,
    "numbers_recorded": True, "wording_exact": True, "cost_free": True,
    "visible": True, "owner_dependency": False,
    "dedup_key": "example-co|owner|town",
}
NOW = datetime(2026, 1, 1, 9, 30, tzinfo=timezone.utc)


def scenarios():
    cases = []
    cases.append(("gate: clean item passes", council_gate.check_item(BASE) == []))
    for field in ("fit", "facts_verified", "route_live", "document_ready",
                  "numbers_recorded", "wording_exact", "cost_free", "visible"):
        item = dict(BASE, **{field: False})
        cases.append((f"gate: {field} failure stops item",
                      len(council_gate.check_item(item)) == 1))
    cases.append(("gate: duplicate key stops item",
                  bool(council_gate.check_item(BASE, "example-co|owner|town sent"))))
    cases.append(("gate: missing dedup key stops item",
                  bool(council_gate.check_item(dict(BASE, dedup_key="")))))
    moving = {"lanes": [{"name": "outreach", "last_landing": "2026-01-01T09:00:00Z",
                         "next_dispatch": "batch 2"}]}
    cases.append(("keeper: moving lane clean",
                  loop_keeper.check_lanes(moving, now=NOW) == []))
    idle = {"lanes": [{"name": "outreach", "last_landing": "2026-01-01T07:00:00Z",
                       "next_dispatch": "batch 2"}]}
    cases.append(("keeper: idle lane flagged",
                  any("idle" in p for p in loop_keeper.check_lanes(idle, now=NOW))))
    pending = {"lanes": [{"name": "email", "last_landing": "2026-01-01T09:00:00Z",
                          "next_dispatch": "sweep", "pending_owner": ["approve"]}]}
    cases.append(("keeper: pending owner funnelled",
                  any("PENDING OWNER" in p for p in loop_keeper.check_lanes(pending, now=NOW))))
    with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False) as fh:
        fh.write("clean text\n")
        clean = fh.name
    with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False) as fh:
        fh.write("token = 'ghp_" + "b" * 24 + "'\n")
        dirty = fh.name
    cases.append(("scan: clean file passes", secret_scan.scan([clean]) == []))
    cases.append(("scan: token caught", bool(secret_scan.scan([dirty]))))
    os.unlink(clean)
    os.unlink(dirty)
    return cases


def main():
    start = time.time()
    cases = scenarios()
    failed = [name for name, ok in cases if not ok]
    for name, ok in cases:
        print(f"{'PASS' if ok else 'FAIL'}  {name}")
    print(f"\n{len(cases) - len(failed)}/{len(cases)} scenarios pass "
          f"in {time.time() - start:.2f}s")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
