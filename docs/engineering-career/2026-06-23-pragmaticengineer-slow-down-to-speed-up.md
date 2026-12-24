---
title: "Slow down to speed up: so much has changed in 6 months’ time"
source: "The Pragmatic Engineer"
date: 2026-06-23
topic: engineering-career
tags: [ai-coding-agents, ai-code-review, software-quality, engineering-culture, ai-adoption]
link: "https://newsletter.pragmaticengineer.com/p/slow-down-to-speed-up"
gmail_thread: "19ef525a4f13a812"
---

## Summary

Gergely Orosz writes up his Craft Conference keynote. He opens with Meta's Instagram incident, where its AI
support bot changed account emails on request and let attackers take over high-profile accounts; Meta engineers
blamed AI-generated, AI-reviewed code plus gutted integrity and security teams. He then argues that coding agents
became genuinely useful from November 2025, shows data on how output has jumped, and describes how Anthropic,
OpenAI, Google, Uber, startups and traditional companies now work. The free part of the email ends where the
trends and career advice sections begin (paid).

## Key takeaways

- More code, less review: Linear data shows teams with agents ship about 5x the PRs of two years ago, Cursor users add about 2.5x more lines (3,500 to 8,600 a month) with PRs 3x larger, and changes accepted without human review jumped from February 2026.
- AI-generated, AI-only-reviewed changes combined with cut security and integrity headcount are a recipe for regressions that no metric catches; Meta's "ask the bot to change any account's email" bug shipped exactly that way.
- OpenAI's Codex team uses tiered AI code review: low-risk changes can merge on AI review alone, important ones need an extra human reviewer.
- Anthropic: Boris Cherny runs about 5 agents in parallel and ships 20-30 PRs a day; prototypes have replaced PRDs; 70-90% of Anthropic's code is written by Claude.
- Uber rebuilt much of its internal dev tooling for agents (MCP gateway, agent builder, background agents, Code Inbox with risk profiles, uReview), largely to stop human reviewers drowning in AI-generated diffs.
- Startups most often wire agents into Slack so bug fixes and small features start from chat.
- "Traditional" companies are not lagging: Cisco had 18,000 developers on Codex for migrations and review; JPMorgan Chase built a multi-agent annotation system with judge agents.

## Links

- [Ideas: slow down to speed up when working with AI agents](https://newsletter.pragmaticengineer.com/p/ideas-slow-down-to-speed-up-when) — The earlier subscriber post where he drafted the talk's argument and collected reader feedback. (not read: fetch limit)
- [Hackers simply asked Meta AI to give them access to high-profile Instagram accounts](https://404media.co/hackers-simply-asked-meta-ai-to-give-them-access-to-high-profile-instagram-accounts-it-worked) — News coverage of the incident where Meta's AI support assistant changed account emails without verifying ownership. (not read: fetch limit)
- [Why is Meta destroying its engineering organization?](https://newsletter.pragmaticengineer.com/p/why-is-meta-destroying-its-engineering) — The previous week's deep dive on Meta's layoffs, forced reassignments to AI data labelling and their effect on morale and reliability. (not read: fetch limit)
- [Simon Willison: 5-minute LLMs](https://simonwillison.net/2026/May/19/5-minute-llms/) — Willison's May post dating the step change in coding agents to the November 2025 model releases. (not read: fetch limit)
- [Building Claude Code with Boris Cherny](https://newsletter.pragmaticengineer.com/p/building-claude-code-with-boris-cherny) — Podcast episode with Claude Code's creator on parallel agents, prototypes over PRDs and how much of Anthropic's code Claude writes. (not read: fetch limit)
- [Building Codex with Tibo Sottiaux](https://newsletter.pragmaticengineer.com/p/building-codex-with-tibo-sottiaux) — How OpenAI's Codex team builds software: one-shot "fix this" from bug reports, tiered AI code review, agents running overnight. (not read: fetch limit)
- [How Uber uses AI for development: inside look](https://newsletter.pragmaticengineer.com/p/how-uber-uses-ai-for-development) — Uber's internal AI developer platform: MCP gateway, agent builder, background agents, Code Inbox and AI code review. (not read: fetch limit)

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's coding agent, cited for parallel-agent workflows and "loops". · area: ai-llm
- [Codex](https://github.com/openai/codex) — OpenAI's coding agent; used by Cisco for large migrations and by OpenAI for self-improvement runs. · area: ai-llm
- [Cursor](https://cursor.com/) — AI editor whose usage data shows the jump in lines added, PR size and unreviewed changes. · area: ai-llm
- [OpenCode](https://github.com/sst/opencode) — Open-source agent harness popular with startups. · area: ai-llm

## Worth learning next

- Designing a tiered code-review policy (AI-only vs AI plus human) based on change risk for a backend team.
- Authorization in AI support/agent flows: never let an LLM tool change account identity without the normal auth checks.
- How to measure team-level (not individual) productivity when agents raise PR volume.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/slow-down-to-speed-up
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ef525a4f13a812)
