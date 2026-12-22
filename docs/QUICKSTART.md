# Quickstart

Two minutes:

```bash
pip install .
advanced-loop demo
advanced-loop init .advanced-loop
advanced-loop adapter claude .   # or codex, cursor, generic
advanced-loop gate .advanced-loop/item.example.json
advanced-loop supervisor .advanced-loop/lanes.json
```

The demo runs an item through the quality gate, blocks a duplicate
send and records a receipt. Setup creates starter verified-facts,
rules, lessons, tracker and send-ledger files.

Fill in `VERIFIED-FACTS.md` with checked facts only. Claim every
send before sending it:

```bash
advanced-loop send claim --key lead-1 --channel email \
  --recipient owner@example.com --content "Exact approved text" \
  --owner agent-a --approved-text "Exact approved text"
advanced-loop send receipt --key lead-1 --receipt sent-folder-id
```

A duplicate claim is blocked. If a send outcome is unclear, mark
it unverified and reconcile against sent mail. Never resend blind.
