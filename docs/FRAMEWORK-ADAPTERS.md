# Framework adapters

This system is the operating layer above a runtime, not a runtime. Keep your framework for execution, checkpointing and tracing. Use this layer for what the agent is allowed to do, in what order, with what proof.

| Advanced Loop System | LangGraph | CrewAI | OpenAI Agents SDK |
|---|---|---|---|
| Quality gate before sending | interrupt() before the send node | task guardrail plus human feedback | needs_approval on the send tool |
| Decision queue | interrupt payload carries context and yes or no | human feedback request | approval request in the decision queue |
| Assignment record first | write state before node runs | task created with a named owner | run state serialised before tool call |
| Exact duplicate key | checkpointer lookup by key | shared memory lookup by key | guardrail checks tracker by key |
| Supervisor | scheduled graph reading workstream state | supervisor crew on a cycle | scheduled agent reading workstream state |
| Reporting results and decisions only | final node filters routine counts | manager agent summarises results | output guardrail strips routine noise |

The framework decides how a step runs. The quality gate decides whether it may run at all.
