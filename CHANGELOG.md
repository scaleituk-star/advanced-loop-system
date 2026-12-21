# Changelog

## 1.2.0

- Installable package: `pyproject.toml`, pip install, and the
  `advanced-loop` command.
- One-command demo and setup: quality gate pass, duplicate send
  blocked, receipt recorded, starter records created.
- Send Guard: claim ledger written before sending, exact-text
  approval hash, receipt states, unverified outcome never resent,
  tamper-evident audit log.
- Platform adapters for Claude, Codex, Cursor and generic agents.
- Plain-language naming throughout: quality gate, supervisor,
  decision queue, lessons and verified facts. Scripts, templates
  and JSON fields renamed to match (`quality_gate.py`,
  `supervisor.py`, `duplicate_key`, `decision_needed`,
  `last_completed`, `next_assignment`, `pending_decisions`).
- Quickstart and Send Guard guides, runnable demo script.
- 18 tests, benchmark 24 of 24 scenarios.

## 1.1.0

- Quality gate and supervisor as runnable scripts.
- Secret and personal-data scan before publishing, enforced in CI.
- Installer for Claude, Cursor, Codex, Muse and generic targets.
- Example workstreams, workflows, schedules and metrics with
  defined terms.
- Architecture, failure modes, positioning, item states, safety,
  signals, recovery and evaluation guides.
- Benchmark with 16 labelled scenarios, tests and GitHub Actions
  CI.
- Security policy, roadmap, issue templates and contributing
  checklist.
- Full MIT licence text.

## 1.0.0

First public release: skill instructions, install guides,
templates, example workstreams, schedules, MIT licence.
