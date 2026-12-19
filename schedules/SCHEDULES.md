# Schedules
Every job has an owner, a completion or stop condition, and a delivery destination. A schedule is not proof of delivery: verify execution and result. Failed job is repaired inside its scope, or disabled and reported.

| Job | Cron, owner timezone | Owner | Stop condition | Delivers to |
|---|---|---|---|---|
| Loop keeper | */5 * * * * | keeper agent | Never, 24/7 | Main chat, new results only |
| Morning sweep | 0 5 * * * | email lane | Inbox noted and routed | Lane trackers, hot items to main |
| Evening sweep | 0 21 * * * | email lane | Filing done, next dispatches written | Trackers |
| Reply watch | 0 9,17 * * * | each lane | Every live thread checked | Ledger, hot replies to main |
| Channel supervisors | */5, offset 2 to 3 minutes | channel lane | Slate verified | Channel ledger |
| Schedule audit | 0 9 1 * * | keeper agent | Duplicates killed, stale jobs named | Main chat once |

Job card format: name, cron, owner agent, inputs, checks, stop condition, delivery, last run verified at, last result.
Monthly audit: kill duplicates, fix stale jobs, one job per purpose.
