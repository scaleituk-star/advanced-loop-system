# Framework adapters

This system is the operating layer above a runtime, not a runtime. Keep your framework for execution, checkpointing and tracing. Use this layer for what the agent is allowed to do, in what order, with what proof.

| Advanced Loop System | LangGraph | CrewAI | OpenAI Agents SDK |
|---|---|---|---|
| Council gate before send | interrupt() before the send node | task guardrail plus human feedback | needs_approval on the send tool |
| Pending funnel | interrupt payload carries context and yes or no | human feedback request | approval request to owner channel |
| Dispatch record first | write state before node runs | task created with owner agent | run state serialised before tool call |
| Dedup exact key | checkpointer lookup by key | shared memory lookup by key | guardrail checks tracker by key |
| Loop keeper | scheduled graph reading lane state | supervisor crew on a cycle | scheduled agent reading lane state |
| Results only reporting | final node filters routine counts | manager agent summarises results | output guardrail strips routine noise |

Rule: the framework decides how a step runs. The council decides whether it may run at all.
