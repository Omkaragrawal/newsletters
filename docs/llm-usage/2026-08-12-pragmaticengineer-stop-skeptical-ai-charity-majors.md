---
title: "Stop being skeptical about AI for development with Charity Majors"
source: "The Pragmatic Engineer"
date: 2026-08-12
topic: llm-usage
tags: [ai-assisted-development, code-review, observability, verification, career-advice, podcast]
link: "https://newsletter.pragmaticengineer.com/p/stop-being-skeptical-about-ai-for"
gmail_thread: "19ff6e29663777e5"
---

## Summary

A podcast episode with Charity Majors, CTO of Honeycomb, on how her view of AI moved from skeptical to "generational change". The conversation covers why cheap code generation makes verification and reliability the bottleneck, why non-deterministic systems need more engineering discipline, her contrarian view that code review is overrated, her verdict that DevOps half-failed, and career advice for anxious engineering leaders. The newsletter lists 13 takeaways plus a long set of references.

## Key takeaways

- The question to answer is: what would it take for you to be fully comfortable shipping code you haven't read? Shipping unread code is a "when", not an "if"; engineering becomes building the validation systems (tests, evals, conformance tests) that make that safe.
- When we trust the code less because we didn't write it, trust has to be rebuilt at validation; non-deterministic systems need more discipline, not less.
- Code may go from "pets" to "cattle" like servers did with Terraform and Kubernetes: instead of patching broken code, regenerate a new, verifiably correct version, since generating many variants is now cheaper than hand-writing one.
- Code review is the least valuable thing humans add; people are better at deciding what to build than at reading code for bugs. (Intercom reports AI auto-approving about 19% of PRs with guardrails.)
- DevOps half-failed: "ops, learn to code" worked, but "developers, understand your code in production" still hasn't.
- Her turning point was late 2025, driven more by the coding harness (Claude Code) than by the model; 2025 was for AI what 2010 was for cloud.
- Practical habits: never send a human a message you haven't fully read yourself; take back control with small acts (Honeycomb has AI-free Wednesdays); and for anxious engineering directors, moving back to IC work gives more agency, and AI experience on your resume will soon be a filter.

## Links

### Mentioned in the episode

- [Observability Engineering, 2nd Edition](https://www.oreilly.com/library/view/observability-engineering-2nd/9781098179915) — Almost fully rewritten second edition of the book co-written by Charity Majors. (not read: fetch limit)
- [Scuba: Diving into Data at Facebook](https://research.facebook.com/publications/scuba-diving-into-data-at-facebook) — Paper on Facebook's in-memory data store for real-time analysis, the system that inspired Honeycomb. (not read: fetch limit)
- [Can You Really Measure Individual Developer Productivity?](https://blog.pragmaticengineer.com/can-you-measure-developer-productivity) — Earlier Pragmatic Engineer piece on the limits of individual productivity metrics. (not read: fetch limit)
- [Let's Talk Agentic Development: Spotify x Anthropic Live](https://engineering.atspotify.com/2026/4/anthropic-agentic-development) — Write-up of a fireside chat on agent-first development at Spotify scale: its background coding agent Honk, context management, human review and accountability, and agents taking on more of the lifecycle.
- [The Phoenix Architecture](https://aicoding.leaflet.pub) — Chad Fowler's series arguing that AI coding makes modularity, clear boundaries and safely disposable components essential, treating systems as things to regenerate and replace.
- [The third golden age of software engineering – thanks to AI, with Grady Booch](https://newsletter.pragmaticengineer.com/p/the-third-golden-age-of-software) — Earlier episode on AI as a new era for software engineering. (not read: fetch limit)
- [Software architecture with Grady Booch](https://newsletter.pragmaticengineer.com/p/software-architecture-with-grady-booch) — Earlier episode on the history and practice of software architecture. (not read: fetch limit)
- [TypeScript, C# and Turbo Pascal with Anders Hejlsberg](https://newsletter.pragmaticengineer.com/p/typescript-c-and-turbo-pascal-with) — Earlier episode with the language designer. (not read: fetch limit)
- [AI is approving our pull requests: Here's how we made it safe](https://www.intercom.com/blog/ai-is-approving-our-pull-requests-heres-how-we-made-it-safe) — Intercom's review agent splits a review into sub-agent jobs (intent, safety, logic) and auto-approves over 19% of PRs; it refuses oversized changes, lets anyone request a human, keeps the shipper accountable and logs every decision. A 100+ PR pilot had zero reverts, and AI-authored backend code reverted at 0.53% vs 5.39% for human code.
- [How AI will change software engineering – with Martin Fowler](https://newsletter.pragmaticengineer.com/p/martin-fowler) — Earlier episode on AI's effect on engineering practice. (not read: fetch limit)
- [HackerRank open sourced its ATS. My resume scored 90/100. Oh wait 74. No – 88](https://news.ycombinator.com/item?id=48713832) — Hacker News thread on the same resume getting different scores on each run of an AI applicant tracking system. (not read: fetch limit)
- [Ep. #89, Software is the Killer App with Bryan Cantrill](https://www.honeycomb.io/resources/podcasts/ep-89-bryan-cantrill-software-is-the-killer-app) — Honeycomb podcast episode with Oxide's Bryan Cantrill. (not read: fetch limit)
- [Why traditional observability misses AI agent failure](https://www.dataiku.com/blog/traditional-observability-misses-ai-agent-failure) — Uptime, latency and error rates can all look healthy while an agent makes wrong decisions, drifts or acts outside its validated scope; monitor decision quality, behavioural drift, scope creep and business outcomes instead.
- [Catastrophe Ethics: How to Choose Well in a World of Tough Choices](https://www.amazon.com/dp/0593471970) — Book recommendation from the episode. (not read: fetch limit)
- [More Everything Forever](https://www.amazon.com/More-Everything-Forever-Overlords-Humanity/dp/1541619595) — Book recommendation critiquing Silicon Valley's grand AI and space ambitions. (not read: fetch limit)

## Packages and tools

- [Honeycomb](https://www.honeycomb.io) — Observability platform built around high-cardinality event data. · area: observability
- [Claude Code](https://www.anthropic.com/claude-code) — Coding agent harness Charity credits for her change of mind on AI. · area: ai-llm

## Worth learning next

- Building verification layers for AI-written code: contract and conformance tests, evals and production observability as the real quality gate.
- Agent observability: tracking decision quality and drift, not just latency and errors.
- How Intercom-style guardrails (size limits, opt-out to human review, audit logs) could let AI approve low-risk PRs on your team.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/stop-being-skeptical-about-ai-for
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ff6e29663777e5)
