# Advanced Loop System

An operating system for AI agent teams, usable with any assistant
or agent framework.

![Advanced Loop System demo: quality gate passes, duplicate send blocked, receipt recorded](assets/demo.gif)

Agent frameworks run steps. This system controls what may go out,
who owns it, what proof is required, and what the person in charge
needs to see. It stops the failures that make agent teams
unreliable in real work: duplicate sends, invented facts, blocked
tasks sitting silent, and routine activity reported as progress.

Terms used in this package:

- **Workstream** (called a lane in the tools): one stream of work
  with one owner.
- **Quality gate:** an ordered check every item passes before it
  goes out. A failed check stops that item only.
- **Supervisor:** a scheduled check that finds stalled or blocked
  work and restarts it, or parks it with a reason and retry time.
- **Duplicate check:** matching an item by its exact key (company,
  role and location, or unique ID) against the tracker, sent mail
  and shared sheets, so the same work is never done twice.
- **Decision queue:** where results and decisions wait for the
  person in charge, complete with context.

[![CI](https://github.com/scaleituk-star/advanced-loop-system/actions/workflows/ci.yml/badge.svg)](https://github.com/scaleituk-star/advanced-loop-system/actions/workflows/ci.yml)

## Quick start

Two minutes, no setup:

```bash
pip install .
advanced-loop demo
```

The demo runs an item through the quality gate, blocks a duplicate
send, and records a receipt. Then set up your own records:

```bash
advanced-loop init .advanced-loop
advanced-loop adapter claude .   # or codex, cursor, generic
advanced-loop gate .advanced-loop/item.example.json
advanced-loop supervisor .advanced-loop/lanes.json
```

Fill in `VERIFIED-FACTS.md` with checked facts only. Claim every
send before sending it. Full guide:
[docs/QUICKSTART.md](docs/QUICKSTART.md). Without pip,
`python3 examples/run_demo.py` runs the same demo from a clone.

## Send Guard

Send Guard stops duplicate messages across agents and channels.
Before sending, an agent claims the message in a tamper-evident
ledger: exact key, channel, recipient, content hash and owner. A
duplicate key, or the same channel, recipient and content, is
blocked whoever asks. After sending, the receipt is recorded. An
unclear outcome is marked unverified and reconciled against sent
mail, never resent blind.

```bash
advanced-loop send claim --key lead-1 --channel email \
  --recipient owner@example.com --content "Exact approved text" \
  --owner agent-a --approved-text "Exact approved text"
advanced-loop send receipt --key lead-1 --receipt sent-folder-id
```

Details: [docs/SEND-GUARD.md](docs/SEND-GUARD.md).

## What is inside

- `SKILL.md`: the operating instructions for an agent. Start here.
- `INSTALL.md`: setup for Muse, ChatGPT, Claude, Cursor, Codex,
  Gemini and generic agents.
- `src/advanced_loop/`: the pip package and `advanced-loop`
  command (init, demo, gate, supervisor, send, adapter). Python
  standard library only, no dependencies.
- `scripts/`: quality gate, supervisor check, secret scan and
  installer, runnable without installing the package.
- `lanes/`: example workstreams (outreach, email, applications,
  content, research, messaging, supervisor). Give each one to its
  own agent and adapt it.
- `workflows/`: lead to meeting, applications and content, end to
  end.
- `templates/`: verified facts, rules, lessons, tracker, reply
  ledger, assignment record, quality checklist, weekly scoreboard.
- `schedules/`: supervisor, inbox checks and reply watch.
- `metrics/METRICS.md`: reply rate, positive rate, quality-gate
  stop rate, idle minutes and pending age, defined.
- `examples/`: quality gate examples, a supervisor cycle, and
  evaluation prompts with expected behaviour.
- `docs/`: architecture, failure modes, positioning against agent
  frameworks, item states, safety boundaries, signals, recovery
  and evaluation.
- `tests/` and CI: gate, supervisor, Send Guard and secret scan
  covered on every change.

## What it covers

Outreach and leads, email and replies, applications and
submissions, content, research, messaging, scheduling and
reporting. Each workstream runs in parallel under the same rules:
verified facts, one owner per item, quality gate before anything
goes out, supervisor keeping work moving, and results and
decisions reported to the person in charge.

## Operating layer, not another framework

LangGraph, CrewAI and the OpenAI Agents SDK run steps. This system
decides whether a step may run at all, with what proof, and what
the person in charge sees. Mapping:
[docs/FRAMEWORK-ADAPTERS.md](docs/FRAMEWORK-ADAPTERS.md).

|  | One prompt | Agent framework | Advanced Loop System |
|---|---|---|---|
| Duplicate sends | Common | Possible | Exact duplicate key, send claim, one owner |
| Invented facts | Common | Guardrails help | Verified-facts file only, gate stops the item |
| Blocked work | Silent | Retries | Supervisor restarts or parks with reason |
| Reporting | Noise or nothing | Logs and traces | Results and decisions only |

## Security

No personal data and no secrets ship in this package. A secret scan
runs before publishing and in CI. Your facts stay in your own
verified-facts file, never in a public repository. See
[SECURITY.md](SECURITY.md).

## Maintainer

Maintained by Scale IT UK. Issues and pull requests welcome:
worked workstream examples, platform setup guides and better
checks. See [CONTRIBUTING.md](CONTRIBUTING.md).

MIT licence. See [LICENSE](LICENSE).
