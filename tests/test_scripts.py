#!/usr/bin/env python3
"""Tests for the Advanced Loop System scripts. Run: python3 -m unittest discover tests"""
import os
import sys
import tempfile
import unittest
from datetime import datetime, timezone

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))

import quality_gate
import supervisor
import secret_scan

GOOD_ITEM = {
    "id": "1", "title": "Example lead", "lane": "outreach", "fit": True,
    "facts_verified": True, "route_live": True, "document_ready": True,
    "numbers_recorded": True, "wording_exact": True, "cost_free": True,
    "visible": True, "decision_needed": False,
    "duplicate_key": "acme|owner|leeds",
}


class QualityGateTests(unittest.TestCase):
    def test_good_item_passes(self):
        self.assertEqual(quality_gate.check_item(GOOD_ITEM), [])

    def test_failed_check_stops_item(self):
        item = dict(GOOD_ITEM, facts_verified=False)
        failures = quality_gate.check_item(item)
        self.assertEqual(len(failures), 1)
        self.assertIn("Facts", failures[0])

    def test_duplicate_stops_item(self):
        failures = quality_gate.check_item(GOOD_ITEM, tracker_text="acme|owner|leeds sent")
        self.assertTrue(any("duplicate check" in f for f in failures))

    def test_missing_duplicate_key_stops_item(self):
        item = dict(GOOD_ITEM, duplicate_key="")
        self.assertTrue(quality_gate.check_item(item))


class SupervisorTests(unittest.TestCase):
    def test_moving_lane_is_clean(self):
        data = {"lanes": [{"name": "outreach",
                           "last_completed": "2026-01-01T09:00:00Z",
                           "next_assignment": "batch 2"}]}
        now = datetime(2026, 1, 1, 9, 30, tzinfo=timezone.utc)
        self.assertEqual(supervisor.check_lanes(data, now=now), [])

    def test_idle_lane_flagged(self):
        data = {"lanes": [{"name": "outreach",
                           "last_completed": "2026-01-01T09:00:00Z",
                           "next_assignment": "batch 2"}]}
        now = datetime(2026, 1, 1, 11, 0, tzinfo=timezone.utc)
        problems = supervisor.check_lanes(data, now=now)
        self.assertTrue(any("idle" in p for p in problems))

    def test_pending_decisions_flagged(self):
        data = {"lanes": [{"name": "email",
                           "last_completed": "2026-01-01T09:00:00Z",
                           "next_assignment": "reply check",
                           "pending_decisions": ["approve draft"]}]}
        now = datetime(2026, 1, 1, 9, 10, tzinfo=timezone.utc)
        problems = supervisor.check_lanes(data, now=now)
        self.assertTrue(any("DECISION NEEDED" in p for p in problems))


class SecretScanTests(unittest.TestCase):
    def test_clean_file_passes(self):
        with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False) as fh:
            fh.write("Plain text, no secrets here.\n")
            path = fh.name
        self.assertEqual(secret_scan.scan([path]), [])
        os.unlink(path)

    def test_token_caught(self):
        with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False) as fh:
            fh.write("key = 'sk-" + "a" * 24 + "'\n")
            path = fh.name
        self.assertTrue(secret_scan.scan([path]))
        os.unlink(path)


if __name__ == "__main__":
    unittest.main()
