# Recovery playbook

Assume crashes, timeouts, rate limits and half-finished sends. Recovery is designed, not improvised.

## Interrupted action, unknown outcome
1. Do not repeat it. First establish whether it took effect: sent folder, tracker, receipt, live page.
2. Effect confirmed: record it, continue from the next dispatch.
3. No effect: rerun once through the council gate.
4. Still unknown: mark unverified, funnel to owner with evidence. Never blind resend.

## Lane crash or dead worker
- Loop keeper detects idle over sixty minutes or missing next dispatch.
- Read the dispatch record and tracker to find the last confirmed landing.
- Fresh dispatch from that point, one owner, dedup rechecked. The crash creates no duplicate because dispatch was written first.

## Rate limit or platform warning
- Stop sends on that line at once. Park remaining items with reason and earliest safe retry.
- When the window has clearly passed, one test send, verify, then resume paced.
- Fallback sender only after one verified test send. Same signature, same checks.

## Bad rule or wrong fact propagated
- Correct the registry or facts file first, mark the old line superseded.
- Push the correction to every lane, tracker header, template and scheduled job in the same run.
- Search for artefacts created under the wrong rule. Fix or withdraw them, record what changed, report once.

## Secret or personal data pushed
- Rotate the secret first, remove from repo second, discuss third. History rewrite alone is not rotation.
- Run the secret scan, find how the gate missed it, add the pattern, record the learning.

## Schedule failure
- Inspect saved status and last result. Repair inside scope or disable and report.
- A schedule is not proof of delivery. Verify the artefact the job was meant to produce.
