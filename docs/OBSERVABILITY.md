# Observability

If the work cannot be seen, it cannot be trusted. If it cannot be measured, it will drift.

## Signals, per workstream, every cycle
- Last completed-task time and idle minutes. Over sixty needs a new assignment or a recorded reason.
- Active worker and item claimed, with claim time.
- Next assignment written or missing.
- Blocked items with reason and retry time.
- Pending decisions with age in hours. Report the oldest, not the average.
- Quality-gate stops by check. The most common failed check shows where sourcing or drafting is weak.
- Duplicate catches. Target zero reaching the outside world.
- Recording completeness: outcomes recorded in the same session, divided by outcomes. Target 100 percent.

## Surfaces
- Tracker: one line per item, current state, receipt or reason.
- Ledger: every reply and discussion, same session, nothing owed an answer.
- Assignment record: written before work, so a crash never creates duplicate work.
- Weekly scoreboard: results, quality-gate stops, one priority per workstream. Definitions in metrics/METRICS.md.
- Report: results and decisions only. Routine counts stay in trackers.

## What this prevents
- Claims of progress with no evidence.
- Dashboards drifting from trackers. Sync from trackers and mark missed goals accurately.
- Schedules that exist but never run. Verify the result, not the schedule entry.
- Activity without recording is not counted as work.
