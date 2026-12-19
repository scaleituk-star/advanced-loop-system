# Worked example: one loop keeper cycle

Fictional lanes, real checks. The same checks run in scripts/loop_keeper.py.

Cycle start. Read every lane: last landing, active worker, next dispatch.

- Outreach: landed 12 minutes ago, next dispatch written. Moving.
- Email: reply sweep done, one genuine lead routed, zero owed. Moving.
- Applications: last landing 95 minutes ago, no next dispatch. Idle over 60. Fresh dispatch written this run from the ready queue, live route checked first.
- Content: blocked on a platform warning. Item parked with reason and retry time. Line keeps moving on the next piece.
- Pending: one exact text approval waiting in a lane chat for two hours. Funnelled to main chat now, finished, with context.
- Learnings: one new learning from applications touches outreach dedup. Passed to outreach this cycle.

Report to owner: only the pending approval and any result. Routine lane counts stay in the tracker.
