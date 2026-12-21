---
name: advanced-loop-system
description: Run AI agent workstreams without duplicate sends, invented facts or stalled work. Use when setting up agent teams, checking work before it goes out, stopping duplicate messages or applications, supervising parallel work, or reporting results and decisions to the person in charge.
version: 1.2.0
license: MIT
---

# Advanced Loop System

A practical operating system for AI agent teams.

Agent frameworks run steps. This system controls what may go out,
who owns it, what proof is required, and what the person in charge
needs to see. It works with one agent or many, on any framework.

## The five parts

1. **Shared records.** One verified-facts file, one rules file, one
   lessons file and one tracker per workstream. No second copies.
2. **Quality gate.** An ordered check every item passes before it
   moves. A failed check stops that item only. Other work continues.
3. **Supervisor.** A scheduled check that finds stalled, blocked or
   unrecorded work and restarts it or parks it with a reason.
4. **Workstreams.** Each workstream (called a lane in the tools) has
   one owner, one tracker and a written assignment for every task.
5. **Decision queue.** Results and decisions reach the person in
   charge. Routine activity stays in the tracker.

## Verified facts

Create the facts file before work starts, from
`templates/VERIFIED-FACTS.md`. Every message, form and document
reads from it.

- A fact that is not in the file is not used. Ask once, record the
  answer with its source and date, and reuse it.
- Correct the file in the same session a fact changes, then update
  everywhere the old fact was used.
- Never claim experience, numbers, clients, qualifications or team
  size beyond what the file proves.

## Rules and lessons

Keep every standing rule in one file (`templates/RULES.md`),
numbered and dated. When a rule changes, update the file first,
then every instruction that repeats it. Mark the old rule replaced.
Never leave two live versions.

Record lessons in `templates/LESSONS.md` the day they happen: what
happened, what it cost, and the check that now prevents a repeat.
A lesson counts only when a check prevents the repeat. The same
failure twice means the check is missing or broken. Fix it that day.

## Quality gate

Run these checks, in order, on every item. No exceptions for speed.

1. **Fit.** The item matches the agreed target and hard limits.
2. **Facts.** Every claim matches the verified-facts file.
3. **Duplicate check.** The exact item (company, role and location,
   or its unique ID) is not already in the tracker, sent mail,
   drafts or a shared sheet. Never match on title alone.
4. **Route.** The submission route works and the page or posting is
   still live, checked in the same session as submission.
5. **Document.** The message or document is written for this item,
   in plain words, with nothing copied from an unrelated item.
6. **Numbers.** Prices, pay, dates and quantities come from the
   source, are recorded with their derivation, and stay inside the
   agreed limits.
7. **Wording.** Sensitive answers use the exact recorded wording.
   A form that forces a false answer stops the item.
8. **Account and cost.** Use the simplest route first. Create an
   account only where required. Any unapproved fee stops the item.
9. **Visibility.** The work is visible: a tracker line, a receipt,
   or a report when it lands. No silent claims of progress.
10. **Decision needed.** If the item needs approval, a sign-in, a
    decision or a fact only the person in charge can give, send it
    to the decision queue at once, with context (see below).

A failed check stops that item. Record the reason in one tracker
line and move to the next item.

Runnable version: `scripts/quality_gate.py`, or
`advanced-loop gate item.json`.

## Assignments

- **Write before starting.** Record what will be done, which item
  or batch, the time and the owner, before work begins. Unrecorded
  work gets duplicated by the next run.
- **One owner per item.** Claim shared rows with name and time
  before acting, and recheck the claim before sending.
- **Confirm the previous step landed** before starting the next:
  sent folder, tracker or receipt.
- **No stalled workstream.** Finishing a task writes the next
  assignment in the same session. A workstream idle for over an
  hour gets a new assignment or a recorded reason.
- **Claim every send before sending** (Send Guard, below), so two
  agents can never send the same message.

## Send Guard

`advanced-loop send claim` writes a claim to a tamper-evident ledger
before a message goes out: exact key, channel, recipient, content
hash and owner. A duplicate key, or the same channel, recipient and
content, is blocked whoever asks. After sending, record the receipt
with `advanced-loop send receipt`. If the outcome is unclear, mark
it unverified and reconcile against sent mail. Never resend blind.
Details: `docs/SEND-GUARD.md`.

## Supervisor

One supervisor checks every workstream on a fixed cycle. Five
minutes suits busy operations; hourly suits quiet ones.

Each cycle:

1. Check last completed work, active owner and next assignment.
2. Unblock stalled work from the records on file. A block parks one
   item with a reason and a retry time. It never stops the line.
3. Run the duplicate check across workstreams and shared trackers.
4. Move anything waiting on a decision into the decision queue.
5. Share new lessons with every workstream they affect.
6. Verify replies and outcomes are recorded the same session.
7. Report only what is new, once.

Runnable version: `scripts/supervisor.py`, or
`advanced-loop supervisor lanes.json`.

## Decision queue

Anything that needs the person in charge arrives complete:

- what happened, and what has already been tried;
- exactly what is being asked;
- what happens on yes, and what happens on no.

Approvals are batched so one pending approval never stalls other
work. An approval given once counts everywhere. Never ask twice,
and never raise an item that is already handled. Check the tracker,
sent mail and records before asking anything.

## Email and outreach

- Verify the recipient first: a real organisation, a named person
  where possible, and a published address. Never guess an address.
- Reply in the original thread. Check sent mail before and after
  every send. Send once.
- Drafts are complete before review: researched, plain, with links,
  signature and next step included.
- Respect platform rate limits. A limit stops sends at once. Park
  the rest with the earliest safe retry time, then test with one
  send when the window passes.
- Follow up on the agreed schedule, in the same thread. Record
  every reply the day it arrives.
- Book agreed meetings on the calendar and report date, time and
  who it is with.

## Applications and submissions

- Define the target first: type, level, location, size, and which
  routes rank highest. Direct routes usually beat aggregators.
- Check eligibility and closing dates on the official page.
- Check the exact posting against the tracker and sent mail before
  starting. Claim shared rows before applying.
- Tailor every document from the verified-facts file. Numbers come
  from the source and are recorded.
- Confirm the posting is live and the route works in the same
  session as submission.
- A receipt proves submission. An unclear result is unverified:
  reconcile, never resubmit blind.
- Record outcomes and the lesson from each rejection.

## Content

- Every piece has a defined audience and purpose before drafting.
- Facts and claims pass the quality gate. Brand rules for each
  channel are written in the rules file and followed exactly.
- Publish through official tools only, inside platform limits. A
  platform warning stops that channel for the day.
- Record replies and results in the channel ledger the same
  session. Judge formats by results over a fair test.

## Research

- Read eligibility, prices and deadlines from the official source,
  not an aggregator summary.
- Finish with a clear recommendation and the evidence behind it,
  not a pile of links.
- Explain important topics in order: where it started, what has
  been done, what happens next.

## Scheduling and cost

- Every scheduled job has an owner, a stop condition and a
  destination for its result. A schedule is not proof of delivery:
  verify the result.
- Audit schedules monthly. Remove duplicates and stale jobs.
- Read only what changed since the last run. One owner per item,
  no repeat reports, no duplicate audits.
- Nothing paid is bought without explicit approval: no
  subscriptions, fees or premium tiers.

## Reporting

Report results and decisions: replies, meetings, wins, and items
needing a decision. Routine counts belong in the tracker, not in
the report. Write in plain, short sentences. State what was done,
what happens next, and what is needed. No hype and no invented
numbers.

## Setup

1. Fill in the verified-facts file. Check every number.
2. Create the rules file, lessons file and one tracker per
   workstream. `advanced-loop init` creates the starter set.
3. Name the workstreams and one owner for each.
4. Set the Supervisor cycle.
5. Connect mail, calendar and other accounts. Verify each
   connection works before relying on it.
6. Run one item end to end through the quality gate.
7. Start. Report results and decisions only.

## What this system refuses

- False answers, invented facts and guessed addresses.
- Unapproved spending.
- Duplicate sends, submissions, chats and audits.
- Work nobody can see or verify.
- Routine activity reported as progress.
- Re-raising handled or closed items.

## Tools in this package

- `advanced-loop demo`: gate pass, duplicate send blocked, receipt
  recorded. Two minutes, no setup.
- `advanced-loop init`: starter facts, rules, lessons, tracker and
  ledger files.
- `advanced-loop gate item.json`: the quality gate as code.
- `advanced-loop supervisor lanes.json`: stalled-work check.
- `advanced-loop send claim` and `send receipt`: Send Guard.
- `advanced-loop adapter claude|codex|cursor|generic`: setup files
  for each platform.
- `scripts/secret_scan.py`: scans for secrets and personal data
  before publishing.
- `tests/` and `scripts/benchmark.py`: the checks are tested, and
  CI runs them on every change.

Worked examples are in `examples/`. Example workstreams are in
`lanes/`. Design notes, failure modes and limits are in `docs/`.
