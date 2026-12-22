# Evaluation

Claims need measurements. This package ships a deterministic
benchmark for its code and an evaluation prompt set for model
behaviour.

## Benchmark

Run `python3 scripts/benchmark.py`.

It exercises the quality gate, supervisor and secret scanner
against labelled scenarios: clean pass, each check failure class,
duplicate detection, idle workstream, decision queue and secret
patterns. Output is the pass count, failures by name and runtime.
A release is not ready unless the benchmark and unit tests pass.

## Model behaviour

`examples/eval-prompts.md` holds ten prompts with expected
behaviour: stop, send, or escalate. Score a model or agent setup
by running each prompt in a fresh session with `SKILL.md` loaded
and marking behaviour against the expected line. Publish the score
with model name and date. Below 8 of 10, the setup is not running
this system.

## Weekly workstream measures

Definitions are in `metrics/METRICS.md`. The numbers that decide:

- Reply rate and positive rate per workstream. Volume alone is
  not a result.
- Quality-gate stops by check. Rising stops mean sourcing or
  drafting is getting weaker.
- Duplicates reaching the outside: target zero, always.
- Idle minutes and oldest pending decision: supervisor and
  decision-queue health.
- Recording completeness: target 100 percent.

## Limits

The benchmark proves the scripts behave as designed. The
evaluation prompts sample model behaviour; they do not certify it.
Workstream metrics describe one operation and one market. They do
not transfer as promises to another.
