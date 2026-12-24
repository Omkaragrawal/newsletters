---
title: "Agentic Engineering, Clearly Explained in 60 Min by an Ex-Meta L8 Engineer | Kun Chen"
source: "Peter Yang (Behind the Craft)"
date: 2026-06-07
topic: llm-usage
tags: [agentic-engineering, coding-agents, parallel-agents, ai-code-review, specs, podcast]
link: "https://creatoreconomy.so/p/how-this-ex-meta-l8-engineer-ships-40-prs-a-day-with-ai-kun-chen"
gmail_thread: "19ea271ad72c3997"
---

## Summary

Show notes and the start of the host's takeaways for a Behind the Craft episode with Kun Chen, a former L8 principal engineer at Meta who says he ships up to 40 PRs a day while rarely reading code himself. He frames his job as managing an always-on team of agents through three phases (plan, implement, validate) and demos his free tools: Lavish for visual planning in HTML, Treehouse for running agents in parallel, and No Mistakes for catching AI errors before they reach production. The episode also covers turning a rough idea into an AI-ready spec, running 20 to 30 agents at once and what he checks before merging. The mail cuts off after the first takeaway; the web page was not opened (fetch limit).

## Key takeaways

- Plan quality sets how long an agent can run unattended: a one-line prompt buys minutes of useful work, a detailed plan can keep it going for hours, so most human time should go into planning.
- Treat the workflow as plan, implement, validate: agents write almost all the code and check their own work first, escalating to the human only when validation fails.
- Plans written as HTML (visual, structured pages) rather than markdown make it easier to review intent before any code is written.
- Running 20 to 30 agents in parallel needs isolation tooling (separate worktrees or sandboxes) and an automated review gate in place of reading every diff.
- Skipping manual review only works with strong automated checks before merge; the guest built a dedicated AI review step for that.

## Links

- [Episode on YouTube, Apple Podcasts and Spotify](https://creatoreconomy.so/p/how-this-ex-meta-l8-engineer-ships-40-prs-a-day-with-ai-kun-chen) — The full post links all three players; listen links were tracking redirects. (not read: fetch limit)

## Packages and tools

- [no-mistakes](https://github.com/kunchenguid/no-mistakes) — Kun Chen's free tool that runs an AI review gate on a push to catch agent mistakes before they reach production · area: ai-llm
- [Treehouse](https://github.com/kunchenguid/treehouse) — His tool for running many coding agents in parallel · area: ai-llm
- [Lavish](https://github.com/kunchenguid) — His tool for visual planning in HTML before handing work to agents · area: ai-llm
- [Linear Agent](https://linear.app) — Linear's workspace-aware agent for specs and progress summaries (episode sponsor) · area: utilities

## Worth learning next

- Writing AI-ready specs for Node.js backend changes, with acceptance checks agents can run themselves
- Git worktrees and sandboxing for running several coding agents at once
- Designing an automated pre-merge review gate for agent-written PRs

## Source

- Issue on the web: https://creatoreconomy.so/p/how-this-ex-meta-l8-engineer-ships-40-prs-a-day-with-ai-kun-chen
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ea271ad72c3997)
