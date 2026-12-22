# Send Guard
Claim ledger + receipt state machine, the module that stops duplicate sends across agents and channels.
- Claim written before sending: exact key, channel, recipient, content hash, owner.
- Duplicate key or same channel+recipient+content blocks, any owner.
- Content must match approved exact text hash when approval is given.
- States claimed, sent, receipt, unverified, failed. Receipt needs proof. Receipt is terminal.
- Unverified never resends. Reconcile against Sent/history first.
- Append-only JSONL, hash-chained, tamper-evident. Verify with SendGuard.verify_chain().
Python: `from advanced_loop import SendGuard`.
