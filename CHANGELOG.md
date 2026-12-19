# Changelog

## 1.1.0
Runnable layer added. The gates are now code, not only words.
- scripts/council_gate.py: validates one item against council checks and exact dedup key.
- scripts/loop_keeper.py: flags idle lanes, missing dispatch, blocked and pending owner items.
- scripts/secret_scan.py: secret and personal data scan before every push.
- scripts/install.py: installer for Claude, Cursor, Codex, Muse and generic targets.
- tests/ plus GitHub Actions CI: tests and secret scan on every push.
- workflows/: lead to meeting, application pipeline, content pipeline.
- metrics/METRICS.md and templates/SCOREBOARD.md: defined metrics, weekly scoreboard.
- docs/ARCHITECTURE.md with diagram, docs/FAILURE-MODES.md with the gate for every failure.
- examples/: worked council verdicts, loop keeper cycle, sample item and lanes JSON.
- SECURITY.md, ROADMAP.md, issue templates, real CONTRIBUTING checklist.
- All 7 lane files rewritten with real lane depth, templates filled with status vocabulary and example rows, schedules with cron and job cards.
- LICENSE restored to full standard MIT text.
- scripts/validate_skill.py, docs/FRAMEWORK-ADAPTERS.md, examples/eval-prompts.md.
- README rebuilt with quick start commands, CI badge and framework comparison table.
- Depth layer: docs/NOVELTY.md honest novelty audit, STATE-MACHINE, SAFETY, OBSERVABILITY, RECOVERY, EVALUATION, scripts/benchmark.py with 16 labelled scenarios.

## 1.0.0
First public release. SKILL.md, install guides, templates, lanes, schedules, MIT licence.
