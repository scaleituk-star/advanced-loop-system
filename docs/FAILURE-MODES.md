# Failure modes and the gate that stops each one

Every failure below happened in real agent operations. Each one has a named gate.

| Failure | What it costs | Gate |
|---|---|---|
| Duplicate send or application | Burned lead, banned account | Exact dedup key, sent check before and after, one owner per item |
| Invented fact on a form or letter | Offer poisoned, trust lost | Facts file only, council facts check, false answer stops item |
| Blocked task sitting silent | Lane dead for days | Loop keeper cycle, idle lane gets fresh dispatch same run |
| Pending approval buried in a lane chat | Owner never sees it | Pending funnel to main chat at once, finished, with yes and no |
| Rate limit retried into a ban | Account restricted | Limit stops sends at once, park with retry time, one test send |
| Queue entry with dead route | Wasted batch, false readiness | Live route and live posting check in the same run |
| Same mistake twice | System never learns | Learning counts only when its gate stops the repeat |
| Routine counts reported as progress | Owner stops reading | Results only reporting, counts are not good news |
| Rule written in one place | Lanes clash, mess | Registry first, pushed everywhere same run |
| Silent autopilot claim | Owner cannot verify | Visibility check: browser, tracker line, or report on landing |
| Price quoted cold | Anchor set wrong, lead lost | No price in first contact, call with context first |
| Guessed email address | Bounce, spam flag | Published addresses only, verified recipient before send |
| Approval card stalls a lane | Whole line waits on one tap | Batch owner taps, no-card work first |
| Stale dashboard | Owner acts on old facts | Sync from trackers, missed goals marked honestly |

Second same failure is a gate failure: stop that lane, name the gate, fix it the same day, report once.
