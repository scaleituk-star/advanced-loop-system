"""Generate adapter files for Claude, Codex, Cursor, generic agents."""
import os
RULES="""# Advanced Loop System rules
- Verified facts only. Never invent a fact, number, client or qualification.
- Quality gate every item before it moves. Failed check stops that item only.
- Exact duplicate check before any send. Claim in the send ledger before sending.
- Receipt or it did not happen. Ambiguous outcome = unverified, never resend.
- One owner per lane and per item. Assignment written before work starts.
- Supervisor: an idle workstream gets a new assignment in the same session; blocked parks with reason.
- Owner sees results and decisions only. Items needing a decision go to the decision queue complete.
- No paid step, no spam, no fake engagement without explicit owner approval.
Run: `advanced-loop gate item.json`, `advanced-loop supervisor lanes.json`,
`advanced-loop send claim ...`, `advanced-loop demo`.
"""
def write_adapter(target, root):
    files={}
    if target=="claude":
        files[".claude/skills/advanced-loop-system/SKILL.md"]="---\nname: advanced-loop-system\ndescription: Run agent lanes with gates, duplicate check, send ledger and results reporting.\n---\n\n"+RULES
        files["CLAUDE.md"]="\n## Advanced Loop System\nFollow .claude/skills/advanced-loop-system/SKILL.md for every lane.\n"
    elif target=="codex":
        files["AGENTS.md"]="\n"+RULES
    elif target=="cursor":
        files[".cursor/rules/advanced-loop.mdc"]="---\ndescription: Advanced Loop System gates and send ledger\nalwaysApply: true\n---\n\n"+RULES
    elif target=="generic":
        files["advanced-loop/AGENT-RULES.md"]=RULES
        files["advanced-loop/system-prompt.txt"]="You run the Advanced Loop System.\n"+RULES
    else: raise ValueError(f"unknown target {target}")
    written=[]
    for rel,content in files.items():
        path=os.path.join(root,rel); os.makedirs(os.path.dirname(path),exist_ok=True)
        mode="a" if os.path.exists(path) and rel in ("CLAUDE.md","AGENTS.md") else "w"
        with open(path,mode,encoding="utf-8") as fh: fh.write(content)
        written.append(rel)
    return written
