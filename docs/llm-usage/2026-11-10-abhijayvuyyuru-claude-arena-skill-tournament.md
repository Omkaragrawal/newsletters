---
title: "This Free Claude Skill Makes 100 Agents Fight So You Never See a Bad Response"
source: "AI Action Letter (Abhijay Vuyyuru)"
date: 2026-11-10
topic: llm-usage
tags: [claude-code, multi-agent, prompting, llm-cost]
link: "https://abhijayvuyyuru.substack.com/p/this-free-claude-skill-makes-100"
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

## Worth learning next
- Practice writing self-contained task briefs for coding agents (goal, constraints, acceptance test) before reaching for multi-agent tools.
- Compare one "find the weakest part and fix it" self-critique prompt against a small multi-agent run on a real bug, and measure the token cost.
