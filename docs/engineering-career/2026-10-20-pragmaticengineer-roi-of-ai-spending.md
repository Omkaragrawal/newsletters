---
title: "What's the ROI of software engineers' spending on AI?"
source: "The Pragmatic Engineer"
date: 2026-10-20
topic: engineering-career
tags: [ai-spend, developer-productivity, ai-adoption, code-review, engineering-management]
link: "https://newsletter.pragmaticengineer.com/p/whats-the-roi-of-software-engineers"
gmail_thread: "1a15a68a12e4376c"
---

## Summary

Gergely Orosz gathered AI-tool spending and pull-request data from 27 companies plus aggregate data from two code-review vendors to answer what companies spend per engineer and whether it pays off. Spend ranges from under $300 to over $3,000 per developer per month, and is not linked to company size. PR counts have roughly doubled across the code-review vendor's user base, but several companies saw flat PR frequency, much larger PRs, or no real change in delivery speed when they kept their quality bar. The free part ends before the Big Tech and lower-spend sections; the overall conclusion is that few companies can yet state a clear ROI.

## Key takeaways

- Vendor data: weekly PRs per developer rose by about 113 to 128% year over year; "AI-native" teams ship 60+ PRs per developer per week, and PR pace seems to follow team culture.
- Spend peaked in June and July and has roughly halved for API-plan users, due to newer models and a move to open models; spending caps are common but often easy to get around.
- Subsidised subscriptions hide the real cost; as subsidies end, some companies expect bills to rise 5 to 10 times unless they optimise.
- Outcomes vary widely: a two-person .NET shop reports 5 to 10x more PRs and is clearing years of backlog, while other companies report flat PR counts, 3x larger PRs, or unchanged speed when holding the quality bar.
- Human review still catches unneeded or oversized changes that agentic review misses; one company uses an agent to flag large or verbose PRs.
- Clear wins mentioned: customer-issue triage, researching why code was written a certain way, and fast proof-of-concept prototypes. Measuring closed user stories (business value) gave one team a clearer signal (3x) than PR counts.

## Links

- [Lendscape](https://lendscape.com/) — Homepage of Lendscape, a UK maker of commercial lending software for receivables finance, factoring, asset finance and supply chain finance, used by more than 130 banks and lenders.
- [Lonestone](https://lonestone.io/) — Homepage of Lonestone, a Nantes web and AI agency founded in 2014 that builds business tools, SaaS products, mobile apps and enterprise AI agents for clients.
- [Paulina24](https://paulina24.de/) — Homepage of Paulina24, a German platform that matches self-employed carers, mostly from Eastern Europe, with 24-hour home care jobs for older people and handles their registration, tax, invoicing and insurance.
- [CodeRabbit](https://www.coderabbit.ai/) — CodeRabbit's homepage, pitching AI code review for teams flooded with agent-written pull requests: automated reviews, PR triage, plain-language explanations of large diffs, security scanning and agent-driven QA.
- [Gitar](https://www.sonarsource.com/products/gitar/) — Sonar's product page for Gitar, an AI agent that reviews pull requests, tells real CI failures from flaky tests, rates risk and can commit fixes under team rules, sold in Core, Pro and Enterprise tiers alongside SonarQube.
- [Ix Technologies](https://www.ix-tech.dev/) — Homepage of Ix Technologies, a Delft software company that builds and hosts custom cloud platforms and serious games for training and assessment, working in C#, Blazor and Azure for clients such as Eurocontrol.

## Packages and tools

- [CodeRabbit](https://www.coderabbit.ai/) — AI code review tool; supplied aggregate PR throughput data for the article · area: ai-llm
- [Gitar](https://www.sonarsource.com/products/gitar/) — Sonar's AI code verification agent; supplied PR-tier data · area: ai-llm
- [Claude Code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — Anthropic's terminal coding agent, the most common subscription in the spending data · area: ai-llm
- [Codex](https://github.com/openai/codex) — OpenAI's coding agent, mentioned alongside Claude subscriptions · area: ai-llm
- [GitHub Copilot](https://github.com/features/copilot) — AI coding assistant used at several of the surveyed companies · area: ai-llm
- [Cursor](https://cursor.com/) — AI code editor mentioned in the spending discussion · area: ai-llm

## Worth learning next

- Defining engineering productivity metrics beyond PR count (lead time, change failure rate, stories closed)
- Tracking and capping LLM token spend per team in an internal gateway

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/whats-the-roi-of-software-engineers
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a15a68a12e4376c)
