#!/usr/bin/env python3
"""Secret and personal data scan. Run before every push.

Usage: python3 scripts/secret_scan.py [path ...]   (default: current folder)
Exit code 0 = clean, 1 = findings. Never push on findings.
"""
import os
import re
import sys

PATTERNS = [
    ("private key", re.compile(r"BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY")),
    ("github token", re.compile(r"(ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})")),
    ("openai style key", re.compile(r"sk-[A-Za-z0-9]{20,}")),
    ("aws key", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("assigned secret", re.compile(r"(?i)(api[_-]?key|secret|password|token)\s*[:=]\s*['\"][^'\"]{8,}['\"]")),
    ("email address", re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")),
    ("uk phone", re.compile(r"(\+44|0)7\d{3}[\s-]?\d{6}")),
]
ALLOW = ("example.com", "your-email", "owner@example")
SKIP_DIRS = {".git", "__pycache__", "node_modules"}


def scan_file(path):
    findings = []
    try:
        with open(path, encoding="utf-8", errors="ignore") as fh:
            for number, line in enumerate(fh, 1):
                if any(marker in line for marker in ALLOW):
                    continue
                for label, pattern in PATTERNS:
                    if pattern.search(line):
                        findings.append(f"{path}:{number}: {label}")
    except OSError:
        pass
    return findings


def scan(paths):
    findings = []
    for base in paths:
        if os.path.isfile(base):
            findings += scan_file(base)
            continue
        for root, dirs, files in os.walk(base):
            dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
            for name in files:
                findings += scan_file(os.path.join(root, name))
    return findings


def main():
    findings = scan(sys.argv[1:] or ["."])
    if findings:
        print("SCAN FAILED. Do not push.")
        for finding in findings:
            print(f"  - {finding}")
        return 1
    print("SCAN CLEAN. No secrets or personal data patterns found.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
