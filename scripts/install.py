#!/usr/bin/env python3
"""Install the Advanced Loop System skill into your AI tool.

Usage:
  python3 scripts/install.py --target claude    # ~/.claude/skills/
  python3 scripts/install.py --target cursor    # ./.ai/skills/ in current project
  python3 scripts/install.py --target codex     # ./.ai/skills/ in current project
  python3 scripts/install.py --target muse      # ~/workspace/custom-skills/
  python3 scripts/install.py --target generic --dest /path/to/skills
Add --dry-run to preview. Nothing is overwritten without --force.
"""
import argparse
import os
import shutil
import sys

TARGETS = {
    "claude": os.path.expanduser("~/.claude/skills/advanced-loop-system"),
    "cursor": os.path.join(os.getcwd(), ".ai/skills/advanced-loop-system"),
    "codex": os.path.join(os.getcwd(), ".ai/skills/advanced-loop-system"),
    "muse": os.path.expanduser("~/workspace/custom-skills/advanced-loop-system"),
}
SKIP = {".git", "__pycache__", ".github"}


def install(source, dest, dry_run=False, force=False):
    if os.path.exists(dest) and not force:
        print(f"Refusing to overwrite {dest}. Use --force if you mean it.")
        return 1
    copied = []
    for root, dirs, files in os.walk(source):
        dirs[:] = [d for d in dirs if d not in SKIP]
        for name in files:
            src = os.path.join(root, name)
            rel = os.path.relpath(src, source)
            copied.append(rel)
            if not dry_run:
                target = os.path.join(dest, rel)
                os.makedirs(os.path.dirname(target), exist_ok=True)
                shutil.copy2(src, target)
    verb = "Would copy" if dry_run else "Copied"
    print(f"{verb} {len(copied)} files to {dest}")
    print("Next: fill templates/OWNER-FACTS.md, then run one item through the council gate.")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", choices=list(TARGETS) + ["generic"], required=True)
    parser.add_argument("--dest", help="Destination folder for --target generic")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()
    source = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    dest = args.dest if args.target == "generic" else TARGETS[args.target]
    if not dest:
        parser.error("--dest is required for --target generic")
    return install(source, os.path.join(dest, "advanced-loop-system")
                   if args.target == "generic" and not dest.endswith("advanced-loop-system")
                   else dest, dry_run=args.dry_run, force=args.force)


if __name__ == "__main__":
    sys.exit(main())
