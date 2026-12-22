---
title: "One Claude Is Not Enough. I Spawned an AI Team and Let It Manage Itself"
source: "System Design One"
date: 2026-09-21
topic: llm-usage
tags: [claude-code, subagents, multi-agent, coding-agents, agent-orchestration]
link: "https://newsletter.systemdesign.one/p/claude-code-subagents-vs-agent-teams"
gmail_thread: "1a0c3f21733e93b0"
---

## Summary

Part 3 of the "Claude Code 24/7" series, by guest author Gencay. It contrasts the two ways to run several Claudes at once: subagents (isolated workers with their own context window that report back to the main session) and experimental agent teams (teammates that pass work to each other in sequence). The free part shows a two-subagent parallel website check and a three-teammate research, verify and build pipeline for a boids flocking demo; the comparison, git worktrees, shared CLAUDE.md coordination, hooks and the writer/reviewer pattern are for paid members, so this is a free preview only. The sponsor webinar is left out.

## Key takeaways

- Use subagents for independent side tasks that can run in parallel: each gets its own context window and returns a short report, which keeps the main session clean and token use low.
- Example prompt pattern: "Create two subagents and run them in parallel", each checking one page in Chrome for layout or console errors and reporting separately.
- Use an agent team when work has real hand-offs: one teammate researches into a file, a second verifies each claim and marks it confirmed or wrong, a third builds only from confirmed findings.
- Agent teams are experimental and off by default; they are enabled with `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` in settings.json and cost more tokens than parallel subagents.
- A verifier step between research and build is a cheap way to stop an agent pipeline building on wrong claims.

## Links

- [One Claude Is Not Enough](https://newsletter.systemdesign.one/p/claude-code-subagents-vs-agent-teams) — The post itself; the free part stops at "Subagents vs orchestration" (not read: from issue text).

## Packages and tools

- [Claude Code](https://docs.anthropic.com/en/docs/claude-code/overview) — Anthropic's coding agent; supports subagents and experimental agent teams · area: ai-llm

## Worth learning next

- Split a backend-plus-frontend feature across subagents working in separate git worktrees.
- Add a reviewer agent or hook that validates another agent's output before it is merged.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/claude-code-subagents-vs-agent-teams
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0c3f21733e93b0)
