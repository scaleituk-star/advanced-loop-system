# Architecture

Five parts, one owner per item, results and decisions reported.

```mermaid
flowchart TD
    OWNER[Person in charge: results and decisions] <--> MAIN[Decision queue]
    MAIN --> GATE[Quality gate: fit, facts, duplicate check, route, cost]
    GATE --> L1[Lane: outreach]
    GATE --> L2[Lane: email]
    GATE --> L3[Lane: applications]
    GATE --> L4[Lane: content]
    SUPERVISOR[Supervisor: checks every lane on a cycle] --> L1
    SUPERVISOR --> L2
    SUPERVISOR --> L3
    SUPERVISOR --> L4
    FACTS[Verified facts] --> GATE
    RULES[Rules file] --> GATE
    RULES --> SUPERVISOR
    LEARN[Lessons] --> GATE
    L1 --> TRACK[Trackers and ledgers]
    L2 --> TRACK
    L3 --> TRACK
    L4 --> TRACK
    TRACK --> SUPERVISOR
    SUPERVISOR --> MAIN
```

## How one item moves
1. Assignment record written first: what, which item, time, owner agent.
2. The quality gate checks the item. A fail stops that item only, with the reason in one tracker line.
3. The workstream owner does the work. A receipt proves it happened.
4. The outcome is recorded in the same session, in tracker and ledger.
5. The supervisor verifies completed work, writes the next assignment, and moves pending decisions to the decision queue.
6. The person in charge sees results and decisions only.

## Why it holds at volume
- One owner per item prevents duplication.
- Exact duplicate keys prevent repeat sends across agents and shared trackers.
- Live route checks remove dead queue entries.
- The decision queue prevents silent blocks.
- A lesson counts only when a check prevents the repeat.
