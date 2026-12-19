# Worked example: council verdicts

Fictional items, real gate logic. Run them with scripts/council_gate.py.

## Item that passes
A warm lead asked for a call. Business verified from its website, address published, no duplicate in tracker, draft plain with call context, no price quoted, owner can see the thread.
Verdict: PASS. Send once, sent check after, follow up dates written.

## Item stopped on facts
A draft claims a client count and revenue figure that are not in the facts file.
Verdict: STOPPED, facts check. Rewrite from verified facts or drop the claim. Record one tracker line.

## Item stopped on dedup
Same company, same role, same location already submitted through another board, found by exact dedup key.
Verdict: STOPPED, dedup check. One owner, one route. Never submit twice.

## Item funnelled to owner
A reply asks for a decision only the owner can make on price.
Verdict: OWNER FUNNEL. Bring it finished: context, what happened before, the exact question, what yes and no each mean. Nothing pending stays in the lane.
