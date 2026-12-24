---
title: "In-App Surveys: The Playbook from 4M PostHog Responses"
source: "Product Growth (Aakash Gupta)"
date: 2026-04-24
topic: engineering-career
tags: [product-management, user-research, product-analytics, ai-pm]
link: "https://www.news.aakashg.com/p/in-app-surveys-guide"
gmail_thread: "19dbca7544b1b728"
---

## Summary

Aakash Gupta and PostHog analysed 4.2 million responses across nearly 6,000 in-app surveys to find why most surveys get single-digit response rates and change nothing. The free part covers five mistakes with numbers (no exit survey, URL-based timing, open-ended first questions, generic open questions, diluted PMF surveys) and three teardowns: Superhuman's PMF segmentation, Slack's three-question onboarding, and PostHog's practice of piping every response into Slack for a human reply. The paid remainder (playbook templates, two Claude skills, an AI analysis workflow and more teardowns) was cut from the email.

## Key takeaways

- If you run only one survey, make it an exit survey on the cancel or downgrade flow: exit surveys had the best response rate (15.5% versus 8.4% for satisfaction surveys), and PostHog gets 42% on Session Replay exits.
- Trigger on events, not page loads: event-triggered surveys got 11.7% versus 8.8% for URL targeting (1.6x).
- Open with a single-choice question: 15.6% response versus 4.3% for open-ended openers (3.6x); then go multiple choice, rating, and open-ended last.
- Anchor open questions to what the user just did; contextual questions got about 6% versus 3.2% for the generic "How can we improve?".
- PMF surveys need 40 to 50 activated-user answers (survey 300 to 400 active users), only after the activation milestone, plus "who would benefit most?" to define the ideal customer; Superhuman went from 22% to over 40% "very disappointed" by narrowing on those answers.
- Close the loop with humans: replying to responses within minutes keeps people answering, the difference between about 4% and 42%.

## Links

- [PostHog](https://posthog.com/) — Product analytics platform whose survey data (4.2M responses) underpins the analysis. (not read: fetch limit)
- [PostHog Session Replay](https://posthog.com/session-replay) — The product with the 42% exit-survey response rate. (not read: fetch limit)
- [How Superhuman built an engine to find product/market fit (First Round Review)](https://review.firstround.com/how-superhuman-built-an-engine-to-find-product-market-fit/) — Rahul Vohra's four-question PMF survey and how segmenting by "very disappointed" users shaped the roadmap. (not read: fetch limit)
- Appcues and Userpilot teardowns of Slack onboarding — Show Slack's three onboarding questions (team name, use case, invites) persisting through several redesigns and feeding segmentation. (not read: link not resolved)
- Sean Ellis on the PMF question — Origin of the 40% "very disappointed" threshold. (not read: link not resolved)
- The author's guides on AI features, prototyping with Claude Code, building agents, why AI features fail, retention, onboarding, activation, user interviews and continuous discovery — Internal links to earlier Product Growth posts. (not read: link not resolved)
- PostHog's newsletter — More survey and product data from the PostHog team. (not read: link not resolved)

## Packages and tools

- [PostHog](https://github.com/PostHog/posthog) — Open-source product analytics with surveys, session replay and feature flags · area: observability
- [Claude Code](https://github.com/anthropics/claude-code) — Mentioned as the PM prototyping tool; the paid section offers Claude skills for survey analysis and generation · area: ai-llm

## Worth learning next

- Implement an event-triggered exit survey in a Node.js backend (emit the cancel event, store responses, alert a Slack channel).
- Basic survey design and bias (question order, commitment and consistency) for product decisions.

## Source

- Issue on the web: https://www.news.aakashg.com/p/in-app-surveys-guide
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19dbca7544b1b728)
