# Positioning: what this system adds

Agent frameworks already handle execution well. This system adds
the operating discipline around execution: what may go out, with
what proof, owned by whom, and what the person in charge sees.

## Established patterns it builds on
- Parallel agents and supervisors: standard in every framework.
- Human approval before a tool call: LangGraph interrupts, OpenAI
  Agents SDK approval flags, CrewAI human feedback.
- Guardrails, output checks, checkpointing, tracing and evaluation
  tools: built into frameworks, and stronger there than here.
- Trackers, ledgers and checklists: standard operations practice.

## What is different here
1. **Ordered quality gate.** Ten checks in a fixed order. Any
   failure stops that item only, and other work continues. The
   route and the live page are verified in the same session as
   submission, so a queue entry is never assumed ready.
2. **Exact duplicate check across every surface.** Identity is
   company, role and location, or a unique ID, never title alone.
   It is checked against the tracker, sent mail, drafts and shared
   sheets, with a name-and-time claim so two agents never work the
   same item.
3. **Assignment written before work starts.** Unrecorded work is
   what the next run duplicates. Finishing a task writes the next
   assignment, and an hour idle forces a new assignment or a
   recorded reason.
4. **Decision queue.** Decisions arrive complete, with context and
   what yes and no each mean. Approvals are batched, an approval
   given once counts everywhere, and nothing pending stays buried
   in a workstream.
5. **Lessons must become checks.** A lesson counts only when a
   named check prevents the repeat. The same failure twice is a
   missing check, fixed that day.
6. **Rate limits and unclear outcomes.** A limit stops sends,
   parks the rest with a retry time, and resumes with one test
   send. An unclear submission result is unverified and is never
   resent blind.
7. **Reporting filter.** Routine counts are not reported as
   progress. The person in charge sees replies, meetings, wins
   and decisions, with pending age measured.

## In one line
An operating layer above any agent runtime: what may go out, with
what proof, owned by whom, recovered how, and what the person in
charge sees.
