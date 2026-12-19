# Architecture

Five parts. One owner. Results only.

```mermaid
flowchart TD
    OWNER[Owner: results and decisions only] <--> MAIN[Main chat: pending funnel]
    MAIN --> COUNCIL[Council gate: fit, facts, dedup, route, cost]
    COUNCIL --> L1[Lane: outreach]
    COUNCIL --> L2[Lane: email]
    COUNCIL --> L3[Lane: applications]
    COUNCIL --> L4[Lane: content]
    KEEPER[Loop keeper: checks every lane on a cycle] --> L1
    KEEPER --> L2
    KEEPER --> L3
    KEEPER --> L4
    FACTS[Facts file] --> COUNCIL
    RULES[Rules registry] --> COUNCIL
    RULES --> KEEPER
    LEARN[Learnings file] --> COUNCIL
    L1 --> TRACK[Trackers and ledgers]
    L2 --> TRACK
    L3 --> TRACK
    L4 --> TRACK
    TRACK --> KEEPER
    KEEPER --> MAIN
```

## How one item moves
1. Dispatch record written first: what, which item, time, owner agent.
2. Council gate checks the item. Fail stops that item only, reason in one tracker line.
3. Lane owner executes. Receipt or it did not happen.
4. Outcome recorded same session in tracker and ledger.
5. Loop keeper verifies landing, writes the next dispatch, chases pending owner items.
6. Owner hears only results: reply, meeting, win, or a decision only they can make.

## Why it holds at volume
- One owner per item kills duplication.
- Exact dedup keys kill repeat sends across agents and shared trackers.
- Live route checks kill dead queue entries.
- The pending funnel kills silent blocks.
- Learnings only count when a gate stops the repeat, so the same failure cannot recur quietly.
