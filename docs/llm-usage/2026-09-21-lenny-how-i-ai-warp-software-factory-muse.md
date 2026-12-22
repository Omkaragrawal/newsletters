---
title: "How I AI: Meta's Muse review + How Warp ships 2,000 PRs a month with AI factories"
source: "Lenny's Newsletter (How I AI)"
date: 2026-09-21
topic: llm-usage
tags: [software-factory, coding-agents, agent-evals, ai-code-review, personal-agents]
link: "https://www.lennysnewsletter.com/p/how-i-ai-metas-muse-review-how-warp"
gmail_thread: "1a0c48704326ea7f"
---

## Summary

Two How I AI episodes. In the more engineering-relevant one, Warp CEO Zach Lloyd demos "Wilson", Warp's software factory that takes a Slack request through triage, a Linear ticket, implementation, a pull request, computer-use QA and merge, and explains how Warp measures and improves it. In the other, Claire Vo reviews Meta's Muse consumer agent and draws lessons on permission prompts, activity feeds and plain-language product vocabulary. Sponsor slots are left out.

## Key takeaways

- Measure "human interactions per pull request" (follow-up prompts, ticket clarifications, review corrections): agent speed is irrelevant if a human is still the rate limiter.
- At Warp the agent takes about 35 minutes from kickoff to PR but the first human review lands 3.5 hours later; letting the person who prompted the agent do the review removed one delay.
- Benchmark models on your own past jobs, not public leaderboards: Warp replays real factory tasks with different model configs, scores them with the production judge and plots cost vs quality on a Pareto chart; model choice was by far the biggest cost lever, context management a distant second.
- Keep the factory's agent definitions in code so an observer agent can analyse batches of 20-25 failed runs and propose changes to them.
- Score every run with an AI judge on several dimensions, including redundant tests that only pin current behaviour; use a mid-tier judge model and a tunable sampling rate so evaluation cost does not eat the savings.
- For agents that touch personal data, ask for permission at the moment it becomes relevant, summarise what was found and confirm again before acting; an activity feed of tool calls and steps builds trust for power users.
- Browser-based shopping is still the weak point for consumer agents (wrong items, failed checkouts).

## Links

- [Meta Muse Review: A Personal AI Agent for Family Life](https://www.chatprd.ai/how-i-ai/meta-muse-review-personal-ai-agent) — Write-up of the Muse episode (not read: from issue text).
- [How to Create a Printable Family Newsletter with Meta Muse](https://www.chatprd.ai/how-i-ai/workflows/meta-muse-printable-family-newsletter) — Workflow walkthrough from the episode (not read: from issue text).
- [How to Set Personal Goals and Reminders with Meta Muse](https://www.chatprd.ai/how-i-ai/workflows/meta-muse-personal-goals-reminders) — Workflow walkthrough for multi-turn goal tracking (not read: from issue text).
- [How to Find and Buy Movie Tickets with Meta Muse](https://www.chatprd.ai/how-i-ai/workflows/meta-muse-movie-tickets) — Walkthrough of the browser-purchase test (not read: from issue text).
- [Inside Warp's Software Factory](https://www.chatprd.ai/how-i-ai/inside-warps-software-factory) — Write-up of the Warp episode (not read: from issue text).
- [How to Build an Automated Software Factory](https://www.chatprd.ai/how-i-ai/workflows/how-to-build-an-automated-software-factory) — Steps from Slack request to merged PR (not read: from issue text).
- [How to Build an AI-Powered CEO Toolkit](https://www.chatprd.ai/how-i-ai/workflows/how-to-build-an-ai-powered-ceo-toolkit) — The parallel Figma, Granola and Sheets tasks from the demo (not read: from issue text).
- [How to Measure and Self-Improve Your AI Software Development Factory](https://www.chatprd.ai/how-i-ai/workflows/how-to-measure-and-self-improve-your-ai-software-development-factory) — Run scoring, replays and the observer-agent improvement loop (not read: from issue text).

## Packages and tools

- [Warp](https://www.warp.dev/) — Agentic development platform; its factory runs the full lifecycle from Slack to merge · area: ai-llm
- [Linear](https://linear.app/) — Issue tracker the factory creates tickets in · area: devops-infra
- [SWE-bench](https://www.swebench.com/) — Public coding-agent benchmark Warp contrasts with replaying its own tasks · area: ai-llm
- [Terminal-Bench](https://www.tbench.ai/) — Public benchmark for terminal agents, also contrasted with in-house replays · area: ai-llm
- [Granola](https://www.granola.ai/) — Meeting-notes tool whose transcripts were mined for common sales questions · area: utilities

## Worth learning next

- Track human touches per agent-authored PR on your own team.
- Build a replay set from past tickets to compare models on cost and quality.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/how-i-ai-metas-muse-review-how-warp
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0c48704326ea7f)
