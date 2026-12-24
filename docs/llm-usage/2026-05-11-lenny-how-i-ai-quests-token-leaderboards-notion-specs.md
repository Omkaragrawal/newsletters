---
title: "How I AI: Quests, token leaderboards, and the elite AI adoption playbook & Notion's spec-driven development"
source: "Lenny's Newsletter (How I AI)"
date: 2026-05-11
topic: llm-usage
tags: [ai-adoption, spec-driven-development, coding-agents, ci-cd, engineering-management]
link: "https://www.lennysnewsletter.com/p/how-i-ai-quests-token-leaderboards"
gmail_thread: "19e17d0ba171190e"
---

## Summary

A weekly roundup of two How I AI podcast episodes plus a short on Anthropic's "Code with Claude" announcements. Sendbird CEO John Kim explains how he runs company-wide AI adoption as an internal product: a gamified "quest" marketplace for automation requests, InfoSec-vetted app templates so non-engineers can ship, and token-usage tiers that make AI fluency visible. Notion's Ryan Nystrom shows an engineering workflow built on Markdown specs as the source of truth, background agents that turn a Notion task into a PR in about 20 minutes, AI-generated standup pre-reads, and a push to cut CI time so agents can iterate faster.

## Key takeaways

- CI speed caps agent velocity: a 3-minute CI allows about 20x more agent iterations than a 1-hour one, so Notion is cutting CI to a quarter of its current time.
- Keep Markdown specs in the repo (plain-English behaviour, code pointers, verification steps) and point the coding agent at a changed spec; the spec's history becomes the changelog.
- "Yap your spec": dictate how a feature should work, then give the transcript plus example specs to the agent to produce a full technical spec; speaking surfaces edge cases you skip when typing.
- When an agent proposes something you do not understand, tell it it is wrong and ask it to defend the change with evidence instead of asking "are you sure?".
- Pre-vetted templates with auth, environment, database and security already configured are what lets non-engineers ship safely to production.
- Treat internal AI tooling as a product: a quest board showing risk, weeks saved and beneficiaries, with rewards, spreads adoption better than mandates.
- Good developer experience for humans (CLIs, docs, fast CI) is also what makes agents succeed, since they can verify their own work.

## Links

### Quests, token leaderboards and a skills marketplace (John Kim, Sendbird)

- [John Kim's playbook for AI transformation](https://www.chatprd.ai/how-i-ai/john-kims-playbook-for-ai-transformation) — Episode write-up covering quests, token tiers up to "AI God" (over 100M tokens a day), the internal AI engineer role and hiring for curiosity and agency. (not read: fetch limit)
- [How to create an internal AI marketplace to crowdsource automations](https://www.chatprd.ai/how-i-ai/workflows/how-to-create-an-internal-ai-marketplace-to-crowdsource-automations) — Workflow walkthrough of the "Automators" quest board where anyone posts an automation request and engineers or agents pick it up. (not read: fetch limit)
- [How to build a personal AI-generated learning center on any topic](https://www.chatprd.ai/how-i-ai/workflows/how-to-build-a-personal-ai-generated-learning-center-on-any-topic) — Using AI to assemble a custom study hub for a topic in about 20 minutes. (not read: fetch limit)
- [How to automate personal knowledge management with an AI "gardener"](https://www.chatprd.ai/how-i-ai/workflows/how-to-automate-personal-knowledge-management-with-an-ai-gardener) — An agent that keeps a personal knowledge base tidy and linked. (not read: fetch limit)

### Spec-driven development at Notion (Ryan Nystrom)

- [Ryan Nystrom's 3 Notion workflows for engineering velocity](https://www.chatprd.ai/how-i-ai/ryan-nystrom-notion-workflows-for-engineering-velocity) — Episode write-up on standup automation, spec-first development and task-to-PR agents. (not read: fetch limit)
- [Implement features using spec-first development and an AI coding agent](https://www.chatprd.ai/how-i-ai/workflows/implement-features-using-spec-first-development-and-an-ai-coding-agent) — Step-by-step on writing or updating a repo spec and having Codex implement and verify it. (not read: fetch limit)
- [From Notion task to GitHub pull request in 20 minutes with a coding agent](https://www.chatprd.ai/how-i-ai/workflows/from-notion-task-to-github-pull-request-in-20-minutes-with-a-coding-agent) — Mentioning a coding agent on a task and getting back a PR with screenshots and a preview URL. (not read: fetch limit)
- [Automate daily standup preparation with a custom Notion AI agent](https://www.chatprd.ai/how-i-ai/workflows/automate-daily-standup-preparation-with-a-custom-notion-ai-agent) — An agent that compiles Slack threads, closed tasks, merged PRs, metrics and the last transcript into a morning pre-read. (not read: fetch limit)

## Packages and tools

- [OpenAI Codex](https://github.com/openai/codex) — Coding agent used for background task-to-PR work and spec implementation at Notion. · area: ai-llm
- [Whisper](https://github.com/openai/whisper) — Speech-to-text model used to dictate specs before handing them to an agent. · area: ai-llm
- [Notion AI](https://www.notion.com/product/ai) — Custom agents that generate standup pre-reads and trigger coding agents from tasks. · area: ai-llm
- [Stripe](https://stripe.com/) — Payments API a marketing team integrated into a swag store without engineering help. · area: utilities

## Worth learning next

- Writing agent-readable specs with verification steps for Node.js services.
- Shortening CI (test sharding, caching, selective runs) so agent loops are fast.
- Secure starter templates (auth, env, DB) for internal tools built by non-engineers.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/how-i-ai-quests-token-leaderboards
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e17d0ba171190e)
