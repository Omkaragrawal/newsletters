---
title: "How I AI: Grok Bot + Grok 4.6 & Lessons from spending $20,000 on Devin"
source: "Lenny's Newsletter (How I AI)"
date: 2026-08-24
topic: llm-usage
tags: [coding-agents, ai-workflows, model-comparison, devin, codex, podcast]
link: "https://www.lennysnewsletter.com/p/how-i-ai-grok-bot-grok-46whats-great"
gmail_thread: "1a03452f1b920f0b"
---

## Summary

The weekly How I AI digest covers two episodes. In a solo episode Claire Vo tests Grok Bot (xAI's personal agent), Cursor Origin (an agent-native GitHub alternative) and Grok 4.6, and finds multi-account connectors the standout, Origin not ready to replace GitHub, and Grok 4.6 a real frontier competitor in her blind evals. In the second, solo founder Ryan Carson explains how he runs 10 to 15 Devin threads and ships up to 40 pull requests a day for his legal SaaS, using agents for engineering, QA, customer health checks and investor updates, while arguing that more output doesn't make a better product. Sponsor slots (Bolt.new, Jira, WorkOS) are left out.

## Key takeaways

- Manage agents like direct reports: Carson sorts Devin threads into P0, P1, P2 and Bugs folders, gives each a clear goal and priority, and avoids hand-holding; a handwritten list of the week's three priorities stops overnight agent output from setting his agenda.
- A "Watchdog" playbook works as an AI customer-success team: for each customer account it pulls recent activity and errors from Sentry and internal logs, picks the top three problems and checks whether a recent PR already fixed them, all in one thread.
- Pick the agent by latency and feedback loop: cloud agents (Devin) for bugs, PRs and triage; a local agent (Codex) for visually complex frontend work where you need to inspect and refine the UI live.
- Split design work by model strength: Claude turned a Figma file into design tokens and a design.md spec, and Codex turned that spec into shared components across a monorepo.
- Run your own blind evals: Vo grades outputs herself and weights her judgement at 70%; Grok 4.6 landed at the top with GPT-5.6 Sol, ahead of Sonnet 5 and Opus 5, though her written review ranks it second behind GPT-5.6 Sol. Sonnet 5 is still her pick for concise, conversational agents.
- Hiring signal: Carson asks candidates to screen-record building a feature in an existing app, then reviews a replay of them working with Devin.
- Multi-account connectors (several Gmail accounts, several Slack workspaces in one bot) are a gap most agent platforms still ignore.

## Links

### Grok Bot, Cursor Origin and Grok 4.6

- [My hands-on review of GrokBot, Cursor Origin, and the Grok 4.6 model](https://www.chatprd.ai/how-i-ai/how-i-ai-my-hands-on-review-of-grokbot-cursor-origin-and-the-grok-46-model) — GrokBot is quick to set up and connects four Gmail accounts and seven Slack workspaces, but you can't choose its model; Origin is an early beta "to watch, not migrate to"; Grok 4.6 came second behind GPT-5.6 Sol in her weighted benchmark, strongest on open-ended design tasks.
- [How to automate knowledge work across multiple accounts with GrokBot](https://www.chatprd.ai/how-i-ai/workflows/how-to-automate-knowledge-work-across-multiple-accounts-with-grokbot) — Workflow write-up for connecting many mail and Slack accounts to one bot. (not read: fetch limit)

### Ryan Carson on Devin and Codex

- [How Ryan Carson manages 40 PRs a day with Devin and Codex](https://www.chatprd.ai/how-i-ai/how-ryan-carson-manages-40-prs-a-day-with-devin-and-codex) — Episode write-up on running many agent threads by priority folder. (not read: fetch limit)
- [Create a production-ready design system using Claude and Codex](https://www.chatprd.ai/how-i-ai/workflows/create-a-production-ready-design-system-using-claude-and-codex) — Figma to tokens and design.md with Claude, then shared monorepo components with Codex. (not read: fetch limit)
- [Scale code quality with an automated Land PR AI workflow](https://www.chatprd.ai/how-i-ai/workflows/scale-code-quality-with-an-automated-land-pr-ai-workflow) — An agent workflow for getting pull requests reviewed and merged. (not read: fetch limit)
- [Automate business health checks with a Watchdog AI agent playbook](https://www.chatprd.ai/how-i-ai/workflows/automate-business-health-checks-with-a-watchdog-ai-agent-playbook) — The per-account Sentry and log review playbook described above. (not read: fetch limit)

## Packages and tools

- [Devin](https://devin.ai/) — Cognition's cloud coding agent, run in many parallel threads · area: ai-llm
- [Codex](https://openai.com/codex/) — OpenAI's coding agent, used for close-in frontend work · area: ai-llm
- [Claude Code](https://www.anthropic.com/claude-code) — Anthropic's coding agent, also part of Carson's stack · area: ai-llm
- [Grok Bot](https://x.ai/) — xAI's personal agent with multi-account connectors · area: ai-llm
- [Cursor](https://cursor.com/) — AI code editor; its Origin code-hosting and Bugbot review tie into the PR flow · area: ai-llm
- [Sentry](https://sentry.io/) — Error monitoring, a data source for the Watchdog playbook · area: observability
- [OpenClaw](https://github.com/openclaw/openclaw) — Open-source personal agent framework Vo compares Grok Bot against · area: ai-llm

## Worth learning next

- Running several coding-agent threads in parallel with clear priorities and review gates.
- An agent playbook that joins error monitoring (Sentry) with recent PRs to spot unfixed customer issues.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/how-i-ai-grok-bot-grok-46whats-great
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a03452f1b920f0b)
