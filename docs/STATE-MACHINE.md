# Item state machine

Every item in every lane moves through named states. No state is skipped. Every transition writes a tracker line with time and owner agent.

```mermaid
stateDiagram-v2
    [*] --> sourced
    sourced --> gated: council pass
    sourced --> dropped: hard bar or gate fail
    gated --> dispatched: dispatch record written, claim held
    dispatched --> sent: sent check before and after
    dispatched --> submitted: receipt recorded
    dispatched --> parked: block or rate limit, retry time written
    parked --> dispatched: retry window passed, one test first
    sent --> replied
    submitted --> replied
    replied --> meeting
    replied --> closed
    meeting --> closed
    dispatched --> unverified: ambiguous result, never blind resend
    unverified --> submitted: receipt found
    unverified --> dropped: no receipt, owner informed
    dropped --> [*]
    closed --> [*]
```

## Invariants
- One owner agent per item in every state. Claim is name plus time, rechecked before send or submit.
- `gated` requires all ten council checks recorded pass. A queue entry without a live route check is not `gated`, it is `sourced`.
- `sent` and `submitted` require evidence: sent folder entry or receipt ID. No evidence, no transition.
- `parked` requires a reason and an earliest safe retry time. Parked items are checked every loop keeper cycle.
- `dropped` requires a reason and same-day scrub of pack, drafts and mirrors. One tracker line survives.
- Terminal states are never re-raised. A closed or dropped item returning is a gate failure.
