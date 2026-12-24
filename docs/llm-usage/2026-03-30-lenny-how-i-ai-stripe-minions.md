---
title: "This week on How I AI: How Stripe built minions, AI coding agents that ship 1,300 PRs per week"
source: "Lenny's Newsletter (How I AI)"
date: 2026-03-30
topic: llm-usage
tags: [coding-agents, background-agents, developer-experience, agent-permissions, agent-payments, claude-code]
link: "https://www.lennysnewsletter.com/p/this-week-on-how-i-ai-how-stripe"
gmail_thread: "19d3f4bb33b1926a"
---

## Summary

Episode notes for two How I AI episodes. Stripe engineer Steve Kaliski explains "minions", Stripe's AI coding agents that ship about 1,300 PRs a week, often triggered by a Slack emoji reaction, and why cloud dev environments, strong developer experience and automated confidence signals make that safe; he also demos agents paying other APIs per use. Hilary Gridley shows how she runs her life admin and planning from Claude Code with an "anti-system": narrating her day to the agent and letting it learn her preferences from behaviour.

## Key takeaways

- What helps human developers helps agents: Stripe's docs for common tasks ("how to add an API field"), blessed paths and solid CI/CD directly raise agent success rates.
- The bottleneck is activation energy, not typing code: starting work from a Slack thread, doc or ticket with one emoji cuts the gap between idea and PR.
- Parallel agents need cloud dev environments that boot in seconds, run isolated and never sleep; laptops can't host dozens of agents.
- Stripe still reviews every AI PR, relying on test coverage, synthetic end-to-end tests and blue-green deploys for fast rollback; review capacity, then idea supply, become the constraints.
- Give agents progressive trust like new hires and partition data per agent (a finance agent can read statements but not send messages) to limit leakage.
- Hilary's rules: automate a task unless being 10x better at it gives 10x impact; let complexity earn its keep by running a "janky" version (screenshots, dictation) for a week first; only about 20% of her workflows survive.

## Links

- [How Stripe's AI 'Minions' ship 1,300 PRs weekly from a Slack emoji (ChatPRD)](https://www.chatprd.ai/how-i-ai/stripes-ai-minions-ship-1300-prs-weekly-from-a-slack-emoji) — Written walkthrough of the Stripe episode's workflows. (not read: fetch limit)
- [How to build an autonomous AI agent that pays for services](https://www.chatprd.ai/how-i-ai/workflows/how-to-build-an-autonomous-ai-agent-that-pays-for-services-to-complete-tasks) — Steve's demo where Claude Code pays Browserbase, Parallel AI and a postal service per call to finish a task with no human sign-ups. (not read: fetch limit)
- [How to automate code generation from a Slack message into a pull request](https://www.chatprd.ai/how-i-ai/workflows/how-to-automate-code-generation-from-a-slack-message-into-a-pull-request) — Steps for the Slack-reaction-to-PR flow. (not read: fetch limit)
- [Hilary Gridley's "anti-system" for automating life with Claude Code](https://www.chatprd.ai/how-i-ai/gridleys-anti-system-for-automating-life-with-claude-code) — Walkthrough of the second episode. (not read: fetch limit)
- [Create a privacy-protecting demo mode for your personal AI](https://www.chatprd.ai/how-i-ai/workflows/create-a-privacy-protecting-demo-mode-for-your-personal-ai) — How to show a personal agent setup without exposing real data. (not read: fetch limit)
- [Build custom AI automations by having a conversation with Claude](https://www.chatprd.ai/how-i-ai/workflows/build-custom-ai-automations-by-having-a-conversation-with-claude) — Describing a problem and letting Claude build the skill, e.g. a returns reminder that checks policies. (not read: fetch limit)
- [Automate your daily planning with Claude Code and an iPhone Shortcut](https://www.chatprd.ai/how-i-ai/workflows/automate-your-daily-planning-with-claude-code-and-an-iphone-shortcut) — Capturing tasks via a shortcut and having Claude put them on the calendar. (not read: fetch limit)

## Packages and tools

- [Claude Code](https://docs.anthropic.com/en/docs/claude-code/overview) — Coding agent used for the paying-agent demo and as a personal operating system · area: ai-llm
- [Browserbase](https://www.browserbase.com/) — Hosted headless browsers, paid per use by the agent in the demo · area: devops-infra
- [Parallel AI](https://parallel.ai/) — Web research API the agent paid for in the demo · area: ai-llm

## Worth learning next

- Blue-green deployments and synthetic end-to-end tests as the safety net that makes high-volume (human or AI) PRs reviewable.
- Per-agent permission scoping and isolated environments for background coding agents.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/this-week-on-how-i-ai-how-stripe
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d3f4bb33b1926a)
