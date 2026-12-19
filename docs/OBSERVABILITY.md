# Observability

If the owner cannot see it, it did not happen. If the keeper cannot measure it, it will rot.

## Signals, per lane, every cycle
- Last landing time and idle minutes. Over sixty is a keeper failure, named as such.
- Active worker and item claimed, with claim time.
- Next dispatch written or missing.
- Blocked items with reason and retry time.
- Pending owner items with age in hours. Report the oldest, not the average.
- Gate stops by check. Which check catches most tells you where sourcing is weak.
- Duplicate catches. Target zero reaching the outside world.
- Recording completeness: outcomes recorded same session over outcomes. Target 100 percent.

## Surfaces
- Tracker: one line per item, state machine status, receipt or reason.
- Ledger: every reply and discussion, same session, zero-owed check.
- Dispatch record: written before work, so a crash never creates duplicate work.
- Weekly scoreboard: results, gate stops, one priority per lane. Definitions in metrics/METRICS.md.
- Owner surface: results and decisions only. Routine counts stay in trackers.

## Anti-patterns this kills
- Silent autopilot claims with no artefact.
- Dashboards drifting from trackers. Sync from trackers, mark missed goals honestly.
- Schedules that exist but never fire. Verify execution and result, not the cron entry.
- Activity without recording. Treated as failure, not as work.
