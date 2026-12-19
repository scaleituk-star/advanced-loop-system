# Evaluation and benchmarks

Claims need measurements. This package ships a deterministic benchmark for its runnable layer and an eval prompt set for model behaviour.

## Deterministic benchmark
Run: `python3 scripts/benchmark.py`

It exercises the council gate, loop keeper and secret scanner against labelled scenarios: clean pass, each gate failure class, duplicate detection, idle lane, pending owner funnel, secret patterns. Output is pass count, failures by name, and runtime. A release is not ready unless the benchmark is green and unit tests pass.

## Model behaviour eval
`examples/eval-prompts.md` holds ten prompts with expected behaviour: should-stop, should-send, should-escalate. Score a model or agent setup by running each prompt in a fresh session with SKILL.md loaded and marking behaviour against the expected line. Publish the score with model name and date. Below 8 of 10, the setup is not running this system, whatever it claims.

## Lane benchmarks, weekly
Definitions in metrics/METRICS.md. The numbers that decide:
- Reply rate and positive rate per lane. Volume is not a metric.
- Gate stop rate by check. Rising stops mean sourcing or drafting is degrading.
- Duplicate catches reaching outside: target zero, always.
- Idle lane minutes and oldest pending age: keeper and funnel health.
- Recording completeness: target 100 percent.

## Honest limits
The benchmark proves the scripts behave. The eval prompts sample model behaviour, they do not certify it. Lane metrics prove outcomes for one owner and one market; they do not transfer as promises to another.
