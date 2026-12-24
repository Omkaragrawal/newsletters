---
title: "What the Top 1% of Engineering Teams Do Differently with AI"
source: "Engineering Leadership"
date: 2026-06-15
topic: engineering-career
tags: [engineering-leadership, ai-native-teams, ai-code-review, org-design, dora-metrics]
link: "https://newsletter.eng-leadership.com/p/what-the-top-1-of-engineering-teams"
gmail_thread: "19ecb3bd588fd2bc"
---

## Summary

Gregor Ojstersek writes up Weave CTO Andrew Churchill's talk at Engineering Leadership LIVE in San Francisco. Using Weave's data from hundreds of companies and 10k+ engineers, scored by an ML "code output" metric (how long would an expert take to do this PR), it looks at what the top 1% of teams do in five areas: org structure, AI spend versus value, code review, bug rates and deploy frequency. The headline is that output follows a power law and the top teams differ in how they work, not in following social-media hype.

## Key takeaways

- Review specs before code: top teams shift human review to the plan, because 300 lines of markdown are far easier to check than 3,000 lines of generated code, and lean on AI reviewers for the PR (Weave runs 4-5 AI reviewers and makes human review optional).
- Top teams spend more on AI tokens in total but less per unit of delivered output; Robinhood, for example, uses a custom agent tuned to its codebase for token efficiency, and Spott engineers run a median of five agents each.
- Output rises much faster than bug rates; teams use AI for recurring QA, such as &AI keeping five laptops running Codex 24/7 to test their app before users hit bugs.
- Structures trend flatter with smaller teams and high-agency ICs: Telnyx runs 200 engineers with no engineering managers, PostHog caps teams at 1-3 engineers with a DRI lead reporting to the VP.
- The top companies are still hiring fast, betting that more people with AI beats the same output with fewer people.
- Top teams deploy more often, but deploy count alone isn't the goal; 10 merges in one deploy can deliver as much as 10 deploys.
- To improve, measure where you are today, track it over time, and keep doing what the data shows works.

## Links

- [AI-Native Engineering Leadership](https://newsletter.eng-leadership.com/p/ai-native-engineering-leadership) — Gregor's own talk write-up from the same event, including the point that "product engineer" is merging back into plain "software engineer". (not read: fetch limit)
- [Weave: the price of mandatory code reviews](https://newsletter.manager.dev/p/the-price-of-mandatory-code-reviews) — Piece on the cost of requiring a human review on every PR, linked for Weave's optional-review policy. (not read: fetch limit)

## Packages and tools

- [Weave](https://workweave.ai) — Engineering analytics platform that scores PR output with an ML model of expert effort · area: observability
- [Codex](https://github.com/openai/codex) — OpenAI's coding agent, used here for round-the-clock AI QA testing · area: ai-llm
- [Augment Code](https://www.augmentcode.com) — AI coding agent company that co-hosted the event · area: ai-llm

## Worth learning next

- Try writing a one-page spec for your next feature and have it reviewed before any agent writes code; compare the review time with a normal PR review.
- Track cost per merged PR for your AI tooling instead of raw token spend.
- Revisit DORA metrics and pair deploy frequency with change failure rate so you don't optimise one in isolation.

## Source

- Issue on the web: https://newsletter.eng-leadership.com/p/what-the-top-1-of-engineering-teams
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ecb3bd588fd2bc)
