---
title: "This Free Claude Skill Makes 100 Agents Fight So You Never See a Bad Response"
source: "AI Action Letter (Abhijay Vuyyuru)"
date: 2026-11-10
topic: llm-usage
tags: [claude-code, multi-agent, prompting, llm-cost]
link: "https://abhijayvuyyuru.substack.com/p/this-free-claude-skill-makes-100"
gmail_thread: "1a1c2c8edd427593"
---

## Summary
When repeated "try again" prompts make Claude lose earlier constraints, the author first recommends a fresh session with a short, complete brief. If the answer still feels like a first idea, the post introduces Arena, a free Claude Code skill that runs several Claude agents with different strategies on the same brief, has them critique and revise each other's answers, and uses a judge to pick a winner in a tournament. It covers setup, a small four-agent run, how quickly calls multiply, and when the cost is worth it.

## Key takeaways
- Long correction chains drop earlier constraints; restarting with a self-contained brief of goal, constraints and required content is often enough.
- Arena agents get the same brief but different approach instructions, then critique and revise each other before a judge scores them.
- The judge is the same model family, so all agents can share a blind spot (for example, a wrong assumption in the brief).
- Cost grows fast: 4 agents schedule 19 calls, 8 schedule 43, and a default 100-agent run schedules 595 calls.
- A bare /arena runs the full tournament, so set the size flag before pressing Enter.
- Use it only when you can define "better": a reproducible bug with a test, a hard-to-undo migration with rollback, or a plan with hard limits.

## Links

- [Arena scoring rules (rubric.md)](https://github.com/Jakeschincariol/arena-skill/blob/main/skills/arena/rubric.md) — The judge's rubric: five criteria scored 0 to 10 and weighted (correctness 30, completeness 25, robustness 20, specificity 15, clarity 10) into a 0 to 100 total, and an answer with a verified fatal flaw can never beat one without.
- [Claude Code quickstart](https://code.claude.com/docs/en/quickstart) — Anthropic's getting-started guide: install the CLI, sign in on first run, ask questions about a project, make a first code change, use Git conversationally and learn the core shell and session commands.
- [Python downloads](https://www.python.org/downloads/) — Official installers for current Python releases; the post points here if `python3 --version` shows Python is missing or older than 3.8. (summary from the article)
- [arena-skill on GitHub](https://github.com/Jakeschincariol/arena-skill) — The MIT-licensed `/arena` skill: sub-agents get the same task plus different strategy cards, attack and defend in a single-elimination bracket, and a rubric-driven judge keeps the winner until one answer is left.
- [arena-skill: What it costs](https://github.com/Jakeschincariol/arena-skill#what-it-costs) — The README's cost table of planned sub-agent calls per size, from 43 for 8 agents and 91 for `--quick` (16) up to 595 for the default 100, plus one call when there is an earlier answer to beat.
- [Arena SKILL.md](https://github.com/Jakeschincariol/arena-skill/blob/main/skills/arena/SKILL.md) — The orchestrator instructions: write a standalone task file, spawn the competitors, run the bracket and present the survivor; when the user asks for Arena by name it announces the size in one line and starts, otherwise it first asks whether to run full, quick or a plain retry.

## Packages and tools

- [arena-skill](https://github.com/Jakeschincariol/arena-skill) — Free Claude Code skill that runs a tournament of sub-agents with critiques, revisions and a judge to produce one strongest answer. · area: ai-llm
- [Claude Code](https://code.claude.com/docs/en/quickstart) — Anthropic's agentic coding CLI; Arena relies on its ability to start separate sub-agents, and `/usage` shows how much allowance or API budget a run used. · area: ai-llm
- [Python](https://www.python.org/downloads/) — Arena needs Python 3.8 or newer on the machine. · area: runtime

## Worth learning next
- Practice writing self-contained task briefs for coding agents (goal, constraints, acceptance test) before reaching for multi-agent tools.
- Compare one "find the weakest part and fix it" self-critique prompt against a small multi-agent run on a real bug, and measure the token cost.

## Source

- Issue on the web: https://abhijayvuyyuru.substack.com/p/this-free-claude-skill-makes-100
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1c2c8edd427593)
