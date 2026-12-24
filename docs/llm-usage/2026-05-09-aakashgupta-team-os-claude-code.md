---
title: "I've spent the last week building you a Team OS in Claude Code"
source: "Product Growth (Aakash Gupta)"
date: 2026-05-09
topic: llm-usage
tags: [claude-code, knowledge-management, context-engineering, onboarding, personal-os]
link: "https://www.news.aakashg.com/p/team-os-cc"
gmail_thread: "19e09ea1add4fbb3"
---

## Summary

Aakash Gupta argues that a team's decisions, customer notes and saved queries are effectively invisible when they live in Slack threads or one person's notes: neither a coding agent nor a new hire can find them. His fix is a "Team OS": a shared Markdown repo where each function checks in its context and anyone can query it in natural language through Claude Code (or Codex, Cursor, Copilot). He looked at four builds (DoorDash, Pendo, Google and a solo builder) and says they all landed on the same layered architecture. The free part covers the motivation and numbers; the architecture, four-week rollout and starter repo sit behind the paywall.

## Key takeaways

- A personal AI setup only makes you faster; a shared, agent-readable context repo makes the whole team faster, because people stop pinging the one person who remembers.
- OpenAI's harness-engineering point applies beyond code: if a decision isn't discoverable by the agent, it is as unknown as it would be to a hire who joins later.
- In the DoorDash example a query answered using about 3% of the context window, and a new engineer got the reasoning behind a three-month-old decision in about 15 seconds without asking anyone.
- Cost of not doing it: about 10 context questions a day at roughly 10 lost minutes each is over 8 hours a week per person.
- Because the store is plain Markdown in git, it is portable across agents and tools rather than tied to one vendor.
- Onboarding numbers quoted: 6 to 7 months for a hire to feel settled, 12% of employees rate their company's onboarding well, 47% of companies name knowledge loss as their top offboarding problem.

## Links

- [Harness engineering (OpenAI)](https://openai.com/index/harness-engineering/) — OpenAI's post on building the harness around coding agents, quoted here for the idea that undiscoverable context is lost context. (not read: fetch limit)
- [How to build a Team OS in Claude Code (podcast with Hannah Stulberg)](https://www.news.aakashg.com/p/how-to-build-a-team-os-in-claude) — The earlier episode where a DoorDash PM demos the shared context repo. (not read: fetch limit)
- [I spent 100s of hours building a PM OS](https://www.news.aakashg.com/p/i-spent-100s-of-hours-building-a) — The author's personal setup with 41 skills, a context library and sub-agents. (not read: fetch limit)
- [This CPO uses Claude Code to run his team (Dave Killeen)](https://www.news.aakashg.com/p/this-cpo-uses-claude-code-to-run) — One of the four Team OS implementations studied, at Pendo. (not read: fetch limit)
- [How to build a full AI dev team (Gabor Meyer)](https://www.news.aakashg.com/p/how-to-build-a-full-ai-dev-team-in) — The Google implementation in the comparison. (not read: fetch limit)
- [How to turn Claude Code into an operating system (Carl Vellotti)](https://www.news.aakashg.com/p/how-to-turn-claude-code-into-an-operating) — The solo builder's version of the same architecture. (not read: fetch limit)
- [In the Weeds (Hannah Stulberg)](https://hannahstulberg.substack.com/) — The co-author's newsletter. (not read: fetch limit)
- [Claude Code for Everything series](https://hannahstulberg.substack.com/s/claude-code-for-everything) — Her series on using Claude Code for non-coding work. (not read: fetch limit)
- [Onboarding statistics (Insight Global)](https://www.insightglobal.com/blog/onboarding-statistics/) — Source for the 6 to 7 months it takes new hires to settle. (not read: fetch limit)
- [Why the onboarding experience is key for retention (Gallup)](https://www.gallup.com/workplace/235121/why-onboarding-experience-key-retention.aspx) — Source for only 12% of employees saying onboarding is done well. (not read: fetch limit)
- [Employee engagement onboarding stats (Enboarder)](https://enboarder.com/blog/employee-engagement-onboarding-stats/) — Source for the 47% knowledge-loss figure. (not read: fetch limit)

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's terminal coding agent, used here to query the shared team context repo. · area: ai-llm
- [OpenAI Codex](https://github.com/openai/codex) — OpenAI's coding agent CLI; named as an alternative host for the same Markdown repo. · area: ai-llm
- [Cursor](https://cursor.com) — AI code editor; another tool that can read the same repo. · area: ai-llm
- [GitHub Copilot](https://github.com/features/copilot) — GitHub's AI assistant; also listed as compatible. · area: ai-llm

## Worth learning next

- Structuring a team knowledge repo for agents: CLAUDE.md / AGENTS.md files, folder layout per function, and keeping decision records (ADRs) current.
- Context engineering: retrieving only the relevant files so queries stay cheap on context.

## Source

- Issue on the web: https://www.news.aakashg.com/p/team-os-cc
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e09ea1add4fbb3)
