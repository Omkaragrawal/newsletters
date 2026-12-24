---
title: "The Pulse: New trend - concern about massive increase in code review load"
source: "The Pragmatic Engineer"
date: 2026-07-23
topic: engineering-career
tags: [code-review, ai-code-review, ai-generated-code, developer-productivity, burnout]
link: "https://newsletter.pragmaticengineer.com/p/the-pulse-new-trend-concern-about"
gmail_thread: "19f8fedd20359c9d"
---

## Summary

A free excerpt from The Pulse on a worry engineering leaders keep raising: since coding agents got much better early in 2026, the bottleneck has moved from writing code to reviewing it. Gergely surveys the response: a boom in dedicated AI review tools, review features in coding harnesses and in tools like Sentry and Linear, and in-house systems at Uber, Cloudflare, Faire and HubSpot. He also raises verification (testing, fuzzing, formal methods, observability) as an alternative to reviewing every line, and notes reviewers are burning out or rubber-stamping PRs when the AI reviewer has no comments.

## Key takeaways

- More AI-written code means review, not coding, is now the throughput limit; plan review capacity the way you plan build capacity.
- Several large companies (Uber, Cloudflare, Faire, HubSpot) found an in-house AI reviewer, wired into their own context and workflow, worked better than integrating a vendor.
- Uber's Code Inbox adds smart reviewer assignment and per-change risk profiles so reviewers spend attention on the risky diffs.
- Shifting from "review" to "verify" needs answers to how much testing is enough: integration, end-to-end, fuzzing, formal methods, and tying it to observability.
- A failure mode to watch: engineers approving whenever the AI review is silent, while careful reviewers drown in low-quality AI PRs.

## Links

- [How Uber uses AI for development](https://newsletter.pragmaticengineer.com/p/how-uber-uses-ai-for-development) — Earlier Pragmatic Engineer deep dive on Uber's internal AI tooling, including its custom code review tool. (not read: fetch limit)
- [Orchestrating AI code review at scale (Cloudflare)](https://blog.cloudflare.com/ai-code-review) — Cloudflare's write-up of its in-house AI code reviewer. (not read: fetch limit)
- [How Faire's platform team built an AI code review agent](https://getdx.com/blog/how-faire-platform-team-built-an-ai-code-review-agent/) — Case study of Faire's "Fairey" review agent. (not read: fetch limit)
- [Automated code review: the 6-month evolution (HubSpot)](https://product.hubspot.com/blog/automated-code-review-the-6-month-evolution) — HubSpot on building and iterating its Sidekick review agent. (not read: fetch limit)

## Packages and tools

- [CodeRabbit](https://www.coderabbit.ai/) — Dedicated AI pull-request reviewer. · area: ai-llm
- [Greptile](https://www.greptile.com/) — AI code reviewer with full-codebase context. · area: ai-llm
- [Qodo](https://www.qodo.ai/) — AI code review and test generation platform. · area: ai-llm
- [SonarQube](https://www.sonarsource.com/products/sonarqube/) — Static analysis and code quality platform, now with AI review features. · area: testing
- [Gitar](https://gitar.ai/) — AI code review tool newly in the market. · area: ai-llm
- [Sentry Seer](https://sentry.io/product/seer/) — Sentry's AI that now also reviews code using production error context. · area: observability
- [Linear](https://linear.app/) — Issue tracker that added AI code reviews. · area: devops-infra
- [Claude Code](https://www.anthropic.com/claude-code) — Coding harness with its own code review feature. · area: ai-llm
- [Cursor](https://cursor.com/) — AI editor with built-in review. · area: ai-llm
- [GitHub Copilot](https://github.com/features/copilot) — Coding assistant with PR review. · area: ai-llm

## Worth learning next

- Set up an AI reviewer on a Node.js repo plus a risk label (files touched, blast radius) so humans focus on high-risk PRs.
- Strengthen the "verify" side: contract and integration tests, property-based tests (fast-check) and canary metrics as merge gates.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/the-pulse-new-trend-concern-about
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f8fedd20359c9d)
