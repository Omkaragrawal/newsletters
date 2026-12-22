---
title: "What is happening with code reviews?"
source: "The Pragmatic Engineer"
date: 2026-09-08
topic: llm-usage
tags: [code-review, coding-agents, ai-code-review, risk-based-review, developer-productivity]
link: "https://newsletter.pragmaticengineer.com/p/what-is-happening-with-code-reviews"
gmail_thread: "1a081e568f02976e"
---

## Summary

A deep dive on how teams handle the flood of AI-generated pull requests (GitHub PR volume is up fivefold in three years, nearly doubling since late 2025). It surveys approaches: humans reviewing AI reviews, triage by blast radius (used at OpenAI and Anthropic), reviewing the plan, tests or database schema instead of the implementation, producing smaller PRs, reviewing everything by hand, and the rare case of no human review. Free preview only: the email stops before the sections on producing less code onward.

## Key takeaways

- Triage reviews by risk: let low-risk changes ship on AI review alone and require a human for risky areas. Duckbill Group defined "risky" as public API/MCP, auth, design system, non-additive schema changes and agent skills, enforced it with a script that adds a GitHub label, and nearly doubled merged PRs (80 to 154 a week) while median merge time without human review fell to 1 hour vs 26 hours with it.
- Pair dropping review with stronger guardrails: stricter lint and type rules, an 85% unit-test coverage floor, end-to-end tests and post-deploy observability.
- AI review noise is the main complaint; Uber's uReview grades bot comments, drops low-confidence ones and merges and categorizes the rest so devs see only important comments.
- A practical loop (Weaviate's CTO): an adversarial agent reviews, a human decides scope, an agent applies the feedback, and a human decides when to stop, so about 90% is left to agents.
- Review the "before and after" instead of the code: a detailed plan (for example via a planning "grill me" skill), the tests, and above all the database schema, because data is the hardest part of a system to change while stateless logic can be regenerated.
- Schema-only review fits startups chasing product-market fit; once you have users, guard business logic with tests.

## Links

- [What is happening with code reviews?](https://newsletter.pragmaticengineer.com/p/what-is-happening-with-code-reviews) — The deep dive itself; its sources (Bun's PRs with several AI reviewers, Weaviate's CTO, WeTravel's evaluation, Uber's uReview write-up, Duckbill Group's post, Matt Pocock's /grill-me skill) are only linked through tracking redirects (not read: paywall, free preview only).

## Packages and tools

- [CodeRabbit](https://www.coderabbit.ai) — AI pull-request reviewer, one of several used on Bun's PRs · area: ai-llm
- [Greptile](https://www.greptile.com) — AI code review vendor · area: ai-llm
- [Qodo](https://www.qodo.ai) — AI code review and testing vendor · area: ai-llm
- [Bun](https://bun.sh) — JavaScript runtime whose PRs get comments from multiple AI reviewers · area: runtime
- [Ruff](https://github.com/astral-sh/ruff) — Python linter Duckbill enabled nearly every rule of · area: build-tooling
- [Prettier](https://www.npmjs.com/package/prettier) — Code formatter in Duckbill's stricter guardrails · area: build-tooling
- [ESLint](https://www.npmjs.com/package/eslint) — JavaScript linter in Duckbill's stricter guardrails · area: build-tooling

## Worth learning next

- Define a risk label policy (auth, payments, schema migrations, public APIs) for your repo and wire it into CI.
- Reviewing database migrations safely (expand/contract) as the one thing humans must always check.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/what-is-happening-with-code-reviews
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a081e568f02976e)
