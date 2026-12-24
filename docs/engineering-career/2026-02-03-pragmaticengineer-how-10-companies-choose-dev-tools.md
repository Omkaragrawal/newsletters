---
title: "Deepdive: How 10 tech companies choose the next generation of dev tools"
source: "The Pragmatic Engineer"
date: 2026-02-03
topic: engineering-career
tags: [ai-adoption, ai-code-review, developer-productivity, developer-tools, vendor-lock-in]
link: "https://newsletter.pragmaticengineer.com/p/measuring-ai-dev-tools"
gmail_thread: "19c24906b4888249"
---

## Summary

Gergely Orosz asked ten companies, from a five-engineer seed startup to a listed company with 800 engineers, how they choose AI coding and code-review tools. Small teams decide informally: try a tool for about two weeks and keep whatever developers actually use. Above about 150 engineers, existing vendor relationships, security and compliance reviews, EU AI Act worries and executive budgets dominate, and some companies stall for months. Every company struggles to prove the tools work. The free part ends as the Wealthsimple case study begins; the Wealthsimple, WeTravel scoring framework and large-fintech comparison sections are for paid subscribers.

## Key takeaways

- Nobody has a trusted productivity metric: "lines of code written by AI" creates bad incentives, misses research and debugging work, and (for Copilot) only counts some IDEs; DX-style vendors mostly repackage DORA and velocity metrics plus tool API usage.
- Small teams run short trials and weekly show-and-tells where engineers demo their setups; tools that developers ignore (one team's first code reviewer lost their trust within a week) are dropped quickly.
- Shared `AGENTS.md` / `CLAUDE.md` files act as one source of style guidance for coding agents and AI code reviewers alike.
- Big-company blockers are procurement and price: an existing Microsoft relationship makes Copilot the default, and seat costs of about $40 (Copilot) versus $65 (Cursor) versus $150 (Claude team plan) a month cause pushback, with fears that heavy-usage tiers will reach $250 per developer.
- A top-down "AI-first" mandate with no budget or approval process left one 150-engineer company stuck on an old default model for six months, pushing developers to unsanctioned tools.
- Common migration path: Copilot, then Cursor, then Claude Code; developer trust drives adoption more than mandates, and non-engineers (PMs, solutions engineers) can become heavy agent users.

## Links

- [AI tooling for software engineers in 2024](https://newsletter.pragmaticengineer.com/p/ai-tooling-2024) — The 2024 survey of 216 engineers in which ChatGPT and Copilot led, followed by Gemini, Claude and Cursor; benefits were speed and test coverage, complaints were poor output, hallucinations and over-trust. Rest is paywalled.
- [Gergely Orosz's investments](https://blog.pragmaticengineer.com/investing/) — His disclosure page, cited because he previously invested in Graphite. (not read: fetch limit)

## Packages and tools

- [GitHub Copilot](https://github.com/features/copilot) — AI coding assistant, still the default where companies already buy Microsoft 365. · area: ai-llm
- [Cursor](https://cursor.com/) — AI editor; its cloud agents integrate with Linear and Slack and can ship small changes without a local checkout. · area: ai-llm
- [Claude Code](https://www.anthropic.com/claude-code) — Anthropic's terminal coding agent, the tool that "stuck" at several companies. · area: ai-llm
- [Codex](https://openai.com/codex/) — OpenAI's coding agent. · area: ai-llm
- [Gemini CLI](https://github.com/google-gemini/gemini-cli) — Google's terminal coding agent. · area: ai-llm
- [CodeRabbit](https://www.coderabbit.ai/) — AI code reviewer that a seed startup adopted within days. · area: ai-llm
- [Graphite](https://graphite.dev/) — Stacked PRs and AI code review; rated poorly by one team, chosen by Wealthsimple. · area: devops-infra
- [Greptile](https://www.greptile.com/) — AI code reviewer with confidence scoring, trialled for PR approvals. · area: ai-llm
- [Cursor Bugbot](https://cursor.com/bugbot) — Cursor's AI PR reviewer, rated "okay but not great" by one team. · area: ai-llm
- [Korbit](https://www.korbit.ai/) — AI code reviewer one startup dropped after a week. · area: ai-llm
- [Linear](https://linear.app/) — Issue tracker connected to coding agents via MCP. · area: devops-infra
- [Jellyfish](https://jellyfish.co/) — Engineering analytics used by Wealthsimple to validate Claude Code usage. · area: observability
- [DX](https://getdx.com/) — Developer-productivity measurement vendor. · area: observability

## Worth learning next

- Designing a fair evaluation for AI code reviewers (blind scoring of comments across several dimensions).
- Developer-productivity frameworks (DORA, SPACE) and why they struggle to isolate AI's effect.
- Running a small-team tool trial with clear exit criteria, useful when leading a team.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/measuring-ai-dev-tools
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c24906b4888249)
