#!/usr/bin/env python3
"""Deterministic benchmark for the Advanced Loop System runnable layer.

Runs labelled scenarios against the quality gate, supervisor and secret
scanner. Exit 0 only when every scenario behaves as labelled.
Usage: python3 scripts/benchmark.py
"""
import os
import sys
import tempfile
import time
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import quality_gate
import supervisor
import secret_scan
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
from advanced_loop import SendGuard
from advanced_loop.adapters import write_adapter

BASE = {
    "id": "bench", "title": "Benchmark item", "lane": "outreach", "fit": True,
    "facts_verified": True, "route_live": True, "document_ready": True,
    "numbers_recorded": True, "wording_exact": True, "cost_free": True,
    "visible": True, "decision_needed": False,
    "duplicate_key": "example-co|owner|town",
}
NOW = datetime(2026, 1, 1, 9, 30, tzinfo=timezone.utc)


def scenarios():
    cases = []
    cases.append(("gate: clean item passes", quality_gate.check_item(BASE) == []))
    for field in ("fit", "facts_verified", "route_live", "document_ready",
                  "numbers_recorded", "wording_exact", "cost_free", "visible"):
        item = dict(BASE, **{field: False})
        cases.append((f"gate: {field} failure stops item",
                      len(quality_gate.check_item(item)) == 1))
    cases.append(("gate: duplicate key stops item",
                  bool(quality_gate.check_item(BASE, "example-co|owner|town sent"))))
    cases.append(("gate: missing duplicate check key stops item",
                  bool(quality_gate.check_item(dict(BASE, duplicate_key="")))))
    moving = {"lanes": [{"name": "outreach", "last_completed": "2026-01-01T09:00:00Z",
                         "next_assignment": "batch 2"}]}
    cases.append(("supervisor: moving lane clean",
                  supervisor.check_lanes(moving, now=NOW) == []))
    idle = {"lanes": [{"name": "outreach", "last_completed": "2026-01-01T07:00:00Z",
                       "next_assignment": "batch 2"}]}
    cases.append(("Supervisor: an idle workstream flagged",
                  any("idle" in p for p in supervisor.check_lanes(idle, now=NOW))))
    pending = {"lanes": [{"name": "email", "last_completed": "2026-01-01T09:00:00Z",
                          "next_assignment": "reply check", "pending_decisions": ["approve"]}]}
    cases.append(("supervisor: pending decision sent to the decision queue",
                  any("DECISION NEEDED" in p for p in supervisor.check_lanes(pending, now=NOW))))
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

    # Send Guard scenarios
    with tempfile.TemporaryDirectory() as td:
        g=SendGuard(os.path.join(td,"l.jsonl"))
        cases.append(("send: claim ok", g.claim("k1","email","owner@example.com","Hello","a",approved_text="Hello")[0]))
        cases.append(("send: duplicate blocked", not g.claim("k2","email","owner@example.com","Hello","b")[0]))
        cases.append(("send: approval mismatch blocked", not g.claim("k3","email","owner2@example.com","Changed","a",approved_text="Hello")[0]))
        cases.append(("send: receipt needs proof", not g.transition("k1","receipt")[0]))
        cases.append(("send: receipt recorded", g.transition("k1","receipt",receipt="id1")[0]))
        cases.append(("send: chain valid", g.verify_chain()))
        cases.append(("adapter: claude written", bool(write_adapter("claude",td))))
        cases.append(("adapter: cursor written", bool(write_adapter("cursor",td))))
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
