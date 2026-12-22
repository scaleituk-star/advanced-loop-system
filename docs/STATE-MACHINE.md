# Item state machine

Every item moves through named states. No state is skipped. Every change writes a tracker line with time and owner.

```mermaid
stateDiagram-v2
    [*] --> sourced
    sourced --> checked: quality gate passed
    sourced --> dropped: hard limit or failed check
    checked --> assigned: assignment record written, claim held
    assigned --> sent: sent check before and after
    assigned --> submitted: receipt recorded
    assigned --> parked: block or rate limit, retry time written
    parked --> assigned: retry window passed, one test first
    sent --> replied
    submitted --> replied
    replied --> meeting
    replied --> closed
    meeting --> closed
    assigned --> unverified: ambiguous result, never blind resend
    unverified --> submitted: receipt found
    unverified --> dropped: no receipt, reported
    dropped --> [*]
    closed --> [*]
```

## Invariants
- One owner per item in every state. The claim is name plus time, rechecked before sending or submitting.
- `checked` requires all ten quality checks recorded as passed. A queue entry without a live route check is still `sourced`.
- `sent` and `submitted` require evidence: sent folder entry or receipt ID. No evidence, no transition.
- `parked` requires a reason and an earliest safe retry time. Parked items are checked every supervisor cycle.
- `dropped` requires a reason. Drafts for the item are removed the same day. One tracker line remains.
- Closed and dropped items are never re-raised.
