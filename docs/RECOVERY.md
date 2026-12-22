# Recovery playbook

Plan for crashes, timeouts, rate limits and half-finished sends.

## Interrupted action, unknown outcome
1. Do not repeat it. First establish whether it took effect: sent folder, tracker, receipt, live page.
2. Effect confirmed: record it, continue from the next assignment.
3. No effect: rerun once through the quality gate.
4. Still unknown: mark unverified and send it to the decision queue with the evidence. Never resend blind.

## Workstream crash or stopped worker
- The supervisor detects idle over sixty minutes or missing next assignment.
- Read the assignment record and tracker to find the last confirmed result.
- Write a new assignment from that point, one owner, duplicate check rechecked. The written assignment prevents duplicate work after a crash.

## Rate limit or platform warning
- Stop sends on that line at once. Park remaining items with reason and earliest safe retry.
- When the window has clearly passed, one test send, verify, then resume paced.
- A fallback sender is used only after one verified test send, with the same checks.

## Bad rule or wrong fact propagated
- Correct the rules or verified-facts file first, and mark the old rule replaced.
- Update every workstream instruction, tracker header, template and scheduled job in the same session.
- Search for examples created under the wrong rule. Fix or withdraw them, record what changed, report once.

## Secret or personal data pushed
- Rotate the secret first, then remove it from the repository. Rewriting history alone is not rotation.
- Run the secret scan, find how the check missed it, add the pattern, and record the lesson.

## Schedule failure
- Inspect the saved status and last result. Repair it or disable it and report.
- A schedule is not proof of delivery. Verify the result the job was meant to produce.
