# Security

- No personal data and no secrets ship in this package.
- Run `python3 scripts/secret_scan.py` before every push. CI runs it on every push and pull request.
- Owner facts, credentials and client data stay in the owner's private files, never in a public repo.
- Scripts are Python standard library only. No network calls, no telemetry.
- Found a secret or personal data in this repo? Open an issue titled "security" without quoting the value, and it will be removed and rotated first, discussed after.
