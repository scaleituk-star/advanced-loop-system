# Failure modes and the check that stops each one

Each failure below is common in agent operations. Each one has a named check.

| Failure | What it costs | Check |
|---|---|---|
| Duplicate send or application | Lost lead, restricted account | Exact duplicate check key, sent check before and after, one owner per item |
| Invented fact on a form or letter | Trust lost, opportunity lost | Verified facts only, facts check, false answer stops the item |
| Blocked task sitting silent | Workstream stalled for days | Supervisor cycle, idle workstream gets new assignment in the same session |
| Approval buried in a workstream chat | Person in charge never sees it | Decision queue at once, complete, with what yes and no mean |
| Rate limit retried into a ban | Account restricted | Limit stops sends at once, park with retry time, one test send |
| Queue entry with dead route | Wasted batch, false readiness | Live route and live posting check in the same run |
| Same mistake twice | Same failure repeats | Lesson counts only when a check prevents the repeat |
| Routine counts reported as progress | Reports stop being read | Report results and decisions; counts are routine |
| Rule written in one place | Workstreams clash | Rules file first, updated everywhere in the same session |
| Silent autopilot claim | Work cannot be verified | Visibility check: browser, tracker line, or report when work lands |
| Price quoted cold | Wrong expectation set, lead lost | Complete first reply, price decision in the decision queue |
| Guessed email address | Bounce, spam flag | Published addresses only, verified recipient before send |
| One approval stalls a workstream | Other work waits unnecessarily | Batch approvals; work that needs no approval runs first |
| Out-of-date dashboard | Decisions made on old facts | Sync from trackers; mark missed goals accurately |

The same failure twice means a check is missing or broken. Stop that workstream, fix the check the same day, and report once.
