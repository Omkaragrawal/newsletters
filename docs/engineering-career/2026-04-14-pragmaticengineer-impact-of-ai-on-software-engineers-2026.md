---
title: "The impact of AI on software engineers in 2026: key trends"
source: "The Pragmatic Engineer"
date: 2026-04-14
topic: engineering-career
tags: [ai-impact, ai-cost, ai-coding-agents, engineering-management, career-growth]
link: "https://newsletter.pragmaticengineer.com/p/the-impact-of-ai-on-software-engineers-2026"
gmail_thread: "19d8cc34d27101af"
---

## Summary

Gergely Orosz digs into 900+ responses to The Pragmatic Engineer's AI tooling survey, this time looking at effects on people rather than which tools win. The free part covers AI tool costs and who pays, usage limits and how engineers work around them, and a split of engineers into builders, shippers and coasters, with the benefits and pain AI brings builders in particular. Later sections (shippers, coasters, how engineer and EM roles are converging, wider effects on the craft) are paywalled.

## Key takeaways

- Employers pay for most AI tooling, typically ~$100-200 per engineer per month for "max" plans of Claude Code, Cursor or Codex, while people paying themselves stay around $20 a month or free tiers; about 15% of respondents raised cost worries, and many expect prices to rise once vendor subsidies end, as with early cloud pricing.
- About 30% of respondents hit usage limits, mostly on $20 plans; the usual fixes are switching tool or model, upgrading (one team stopped hitting limits on Claude's Max 20x), or falling back to API keys. A common token-saving routine: plan with Opus, then hand execution to a cheaper model such as Sonnet.
- Token waste comes from two groups at once: newcomers who burn credits learning and power users who need more, which makes a single org-wide cap hard to set. UK and EU finance teams push back on spend far more than US companies, which invest first and measure later.
- AI amplifies existing habits: builders (quality-focused) gain on refactors, migrations, test coverage and "quality of life" fixes, such as one 37signals engineer using agents to cut the fastest 1% of requests from 4 ms to under 0.5 ms across 12 PRs, but they also absorb more review of AI slop, more debugging, and for some a loss of professional identity.
- Shippers are the most enthusiastic and ship fastest but add tech debt quickly; coasters level up faster yet generate the slop that frustrates builders, and engineer and EM roles are drifting closer as engineers orchestrate agents and managers get hands-on again.

## Links

- [AI tooling for software engineers in 2026](https://newsletter.pragmaticengineer.com/p/ai-tooling-2026) — The earlier summary of the same survey, covering the most-used AI tools, agent usage, differences by company size and the tools engineers love. (not read: fetch limit)
- [DHH's new way of writing code](https://newsletter.pragmaticengineer.com/p/dhhs-new-way-of-writing-code) — Podcast episode with David Heinemeier Hansson where he describes agent-accelerated work at 37signals, including the P1 latency project quoted in the article. (not read: fetch limit)

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's coding agent; teams are moving to it from Cursor for more usage per dollar. · area: ai-llm
- [Cursor](https://cursor.com/) — AI code editor whose usage-based bills ran to $600 a month for one respondent. · area: ai-llm
- [Codex](https://github.com/openai/codex) — OpenAI's coding agent, one of the three common "max" plans. · area: ai-llm
- [GitHub Copilot](https://github.com/features/copilot) — The ~$20 per month baseline some companies stop at. · area: ai-llm
- [Windsurf](https://windsurf.com/) — AI editor used alongside Cursor at Atlassian when limits are hit. · area: ai-llm
- [OpenCode](https://github.com/sst/opencode) — Open-source coding agent; one founder priced a small task with Kimi K2.5 at about $5, mostly input tokens. · area: ai-llm

## Worth learning next

- Setting up per-team AI spend tracking and model routing (plan with a strong model, execute with a cheaper one) for a backend team.
- How to review agent-written PRs efficiently without becoming the team's slop filter.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/the-impact-of-ai-on-software-engineers-2026
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d8cc34d27101af)
