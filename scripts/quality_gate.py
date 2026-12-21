#!/usr/bin/env python3
"""quality gate validator for the Advanced Loop System.

Checks one item before it moves. Any failed check stops that item only.
Usage:
  python3 scripts/quality_gate.py item.json [--tracker tracker.md]

Item JSON fields:
  id, title, lane, fit (bool), facts_verified (bool), route_live (bool),
  document_ready (bool), numbers_recorded (bool), wording_exact (bool),
  cost_free (bool), visible (bool), decision_needed (bool),
  duplicate_key (string, exact identity e.g. "company|role|location")
Exit code 0 = pass, 1 = stopped, with reasons printed.
"""
import argparse
import json
import sys

CHECKS = [
    ("fit", "Fit: item does not match target profile or hits a hard bar"),
    ("facts_verified", "Facts: a claim is not verified against the facts file"),
    ("route_live", "Route: submission route or posting not live-checked this run"),
    ("document_ready", "Document: draft not tailored or not plain human words"),
    ("numbers_recorded", "Numbers: salary or price not derived and recorded"),
    ("wording_exact", "Wording: sensitive answer not using exact recorded wording"),
    ("cost_free", "Cost: a fee or paid step is involved"),
    ("visible", "Visibility: owner cannot see this work"),
]


def check_item(item, tracker_text=""):
    failures = []
    for field, reason in CHECKS:
        if not item.get(field):
            failures.append(reason)
    key = (item.get("duplicate_key") or "").strip()
    if not key:
        failures.append("duplicate check: no exact duplicate_key given")
    elif tracker_text and key.lower() in tracker_text.lower():
        failures.append(f"duplicate check: '{key}' already exists in tracker")
    return failures


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("item", help="Path to item JSON file")
    parser.add_argument("--tracker", help="Path to tracker file for duplicate check check")
    args = parser.parse_args()
    with open(args.item, encoding="utf-8") as fh:
        item = json.load(fh)
    tracker_text = ""
    if args.tracker:
        with open(args.tracker, encoding="utf-8") as fh:
            tracker_text = fh.read()
    failures = check_item(item, tracker_text)
    if item.get("decision_needed"):
        print("DECISION NEEDED: send this item complete to the decision queue.")
    if failures:
        print(f"STOPPED: {item.get('id', '?')} {item.get('title', '')}")
        for failure in failures:
            print(f"  - {failure}")
        print("Record one tracker line with the reason. Move to the next item.")
        return 1
    print(f"PASS: {item.get('id', '?')} {item.get('title', '')} clears the quality gate.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
