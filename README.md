# Advanced Loop System

Reusable autonomous operating system for any AI assistant or agent team. Run applications, outreach, leads, email, content, WhatsApp, research and reporting the way a full operator team runs them: parallel lanes, council gates, loop keeper, intelligence layer, results only reporting.

[![CI](https://github.com/scaleituk-star/advanced-loop-system/actions/workflows/ci.yml/badge.svg)](https://github.com/scaleituk-star/advanced-loop-system/actions/workflows/ci.yml)

## Why this exists
Most agent setups are one prompt and hope. They duplicate work, invent facts, and let blocked tasks sit silent. This is the missing operating layer: verified facts, a gate before anything goes out, a keeper that unsticks every lane, recording, and results only reporting. Reusable on any AI. Architecture in [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md), every failure mode and its gate in [docs/FAILURE-MODES.md](docs/FAILURE-MODES.md).

## Quick start
```bash
git clone https://github.com/scaleituk-star/advanced-loop-system.git
cd advanced-loop-system
python3 scripts/install.py --target claude   # or cursor, codex, muse
python3 -m unittest discover tests           # 9 tests, stdlib only
python3 scripts/council_gate.py examples/item.example.json
python3 scripts/benchmark.py                 # 16 labelled scenarios
```
Then fill `templates/OWNER-FACTS.md` with verified facts only, start the loop keeper schedule, and run one item through the council checklist before any batch.

## What is inside
- `SKILL.md`: the master skill, 19 sections. Install this first.
- `INSTALL.md`: install steps for Muse, ChatGPT, Claude, Cursor, Codex, Gemini, and generic agents.
- `scripts/`: council gate validator, loop keeper checker, secret scan, installer. Python stdlib only, no dependencies.
- `tests/` and CI: gate, keeper and scanner covered on every push.
- `workflows/`: lead to meeting, application pipeline, content pipeline, end to end.
- `templates/`: facts file, rules registry, learnings, tracker, ledger, dispatch record, council checklist, weekly scoreboard.
- `lanes/`: one prompt file per lane. Give each lane to its own agent or chat.
- `schedules/`: loop keeper, morning sweep, evening sweep, reply watch job definitions.
- `metrics/METRICS.md`: reply rate, positive rate, gate stop rate, idle minutes, pending age, defined.
- `examples/`: worked council verdicts, a loop keeper cycle, eval prompts with expected behaviour.
- `docs/NOVELTY.md`: honest audit of what is novel and what already exists elsewhere.
- `docs/STATE-MACHINE.md`, `docs/SAFETY.md`, `docs/OBSERVABILITY.md`, `docs/RECOVERY.md`, `docs/EVALUATION.md`: invariants, authority and disclosure boundaries, signals, recovery playbook, benchmarks.
- `LICENSE`: MIT. Publish it, fork it, sell support around it.

## Install on Muse
Copy this folder to `~/workspace/custom-skills/advanced-loop-system/` so `SKILL.md` sits inside it. Then say: "Use the advanced-loop-system skill. Set up my facts file, lanes, loop keeper and sweeps." Your Muse then runs the same system: parallel lanes, council gates, recording, results only reporting. Full steps for Muse, Claude, ChatGPT, Cursor, Codex, Gemini and generic agents are in INSTALL.md.

## What it covers
Applications, outreach and leads, email sorting and replies, WhatsApp, social content, research and grants, scheduling, and owner reporting. Intelligence layer, rules registry, learnings file, council checklist, dispatch discipline, loop keeper every five minutes, morning and evening sweeps.

## Operating layer, not another framework
LangGraph, CrewAI and the OpenAI Agents SDK run steps. This system decides whether a step may run at all, with what proof, and what the owner hears. Mapping in [docs/FRAMEWORK-ADAPTERS.md](docs/FRAMEWORK-ADAPTERS.md).

|  | One prompt | Agent framework | Advanced Loop System |
|---|---|---|---|
| Duplicate sends | Common | Possible | Exact dedup key, sent checks, one owner |
| Invented facts | Common | Guardrails help | Facts file only, gate stops the item |
| Blocked work | Silent | Retries | Loop keeper unsticks or parks with reason |
| Owner reporting | Noise or nothing | Logs and traces | Results and decisions only |

## Security
No personal data and no secrets ship in this package. Secret scan before every push, enforced in CI. Owner facts stay in the owner's own facts file, never in the public repo. See SECURITY.md.

## Benefit and making money
Stars alone make no money. This repo is proof and reach: it shows a working system, brings users, issues and improvements, and strengthens job and client trust. Money routes around the free core: paid setup for businesses, custom lanes, monthly support retainer, premium templates pack. Free core brings people in, done-for-you setup is the paid offer.

## Maintainer
Maintained by Scale IT UK. Issues and pull requests welcome: new lanes, new platform install guides, sharper gates.

Star the repo if it saves you building this from scratch.
