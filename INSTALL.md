# Install

## Muse / Muse
Copy this folder to ~/workspace/custom-skills/advanced-loop-system/ so SKILL.md sits inside it. Ask Muse: "Use the advanced-loop-system skill. Set up my facts file, lanes, loop keeper and sweeps."

## Claude Projects / Claude Code
Upload SKILL.md plus templates/ to the project knowledge, or copy the folder to .claude/skills/advanced-loop-system/. Start with: "Follow SKILL.md. Build my facts file first, then lanes."

## ChatGPT Custom GPT / Projects
Upload SKILL.md, templates and lanes as knowledge files. Instructions: "You run the Advanced Loop System in SKILL.md. Council gate every item. Results only reporting."

## Cursor / Codex / Windsurf
Copy the folder into the repo as .ai/skills/advanced-loop-system/ and reference SKILL.md from your rules file (AGENTS.md, .cursorrules). One lane file per agent task.

## Gemini Gems / AI Studio
Paste SKILL.md into the Gem instructions, attach templates. Same start prompt as Claude.

## Any agent framework
SKILL.md is plain markdown with YAML frontmatter. Load it as the system prompt. Create one agent per file in lanes/. Run schedules/ as cron jobs or framework timers: loop keeper every 5 minutes, sweeps morning and evening, reply watch twice daily.

## First run, every platform
1. Fill OWNER-FACTS.md. No invented facts.
2. Create RULES-REGISTRY.md, LEARNINGS.md, one tracker per lane.
3. Connect email, calendar, socials. Verify each connection live.
4. One test item through the council checklist.
5. Go parallel.
