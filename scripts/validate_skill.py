#!/usr/bin/env python3
"""Validate the skill package: frontmatter, required files, internal links.
Usage: python3 scripts/validate_skill.py [package-dir]
Exit 0 = valid, 1 = problems listed.
"""
import os
import re
import sys

REQUIRED = [
    "SKILL.md", "README.md", "INSTALL.md", "LICENSE", "CHANGELOG.md",
    "scripts/council_gate.py", "scripts/loop_keeper.py",
    "scripts/secret_scan.py", "scripts/install.py",
    "templates/OWNER-FACTS.md", "templates/TRACKER.md",
    "lanes/loop-keeper.md", "workflows/lead-to-meeting.md",
    "metrics/METRICS.md", "docs/ARCHITECTURE.md",
]


def validate(root):
    problems = []
    for rel in REQUIRED:
        if not os.path.isfile(os.path.join(root, rel)):
            problems.append(f"missing required file: {rel}")
    skill = os.path.join(root, "SKILL.md")
    if os.path.isfile(skill):
        text = open(skill, encoding="utf-8").read()
        if not text.startswith("---"):
            problems.append("SKILL.md has no frontmatter")
        for field in ("name:", "description:", "version:", "license:"):
            if field not in text.split("---")[1] if text.count("---") >= 2 else True:
                problems.append(f"SKILL.md frontmatter missing {field}")
    for base, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in (".git", "__pycache__")]
        for name in files:
            if not name.endswith(".md"):
                continue
            path = os.path.join(base, name)
            text = open(path, encoding="utf-8", errors="ignore").read()
            for target in re.findall(r"\]\(([^)]+)\)", text):
                if target.startswith(("http", "#", "mailto:")):
                    continue
                clean = target.split("#")[0]
                if clean and not os.path.exists(os.path.join(base, clean)):
                    problems.append(f"broken link in {os.path.relpath(path, root)}: {target}")
    return problems


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    problems = validate(root)
    if problems:
        print("INVALID package:")
        for problem in problems:
            print(f"  - {problem}")
        return 1
    print("VALID package: frontmatter, required files and internal links pass.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
