---
title: "The Product-Minded Engineer: The importance of good errors and warnings"
source: "The Pragmatic Engineer"
date: 2026-01-20
topic: backend-apis
tags: [error-handling, api-design, developer-experience, product-engineering, testing]
link: "https://newsletter.pragmaticengineer.com/p/the-product-minded-engineer"
gmail_thread: "19bdc7bfb23abf34"
---

## Summary

Gergely Orosz interviews Drew Hoskins (ex-Microsoft, Facebook, Oculus and Stripe engineer, now a product manager at Temporal) about his O'Reilly book "The Product-Minded Engineer", then runs a long excerpt from its chapter on errors and warnings. The excerpt treats diagnostics as often the main interface of a product (and now of agents, which must recover from errors autonomously), sorts errors into five scenario categories, and shows through a fictional messaging API how to write messages with context and suggested actions, raise or repackage errors at the interface layer, and "shift left" with static checks, upfront validation, fakes and confirmations.

## Key takeaways

- Categorise every error first: System, User's Invalid Argument, Precondition (for example missing access), Developer's Invalid Argument, or Assertion. The category tells you the audience, the vocabulary and whether it is fixable at runtime or only during development.
- Users and callers should never need to know your implementation to understand an error: an empty-list ZeroDivisionError is an Assertion bug; validate first and say what is actually wrong.
- A good message echoes the operation and the bad input, uses the product's own concepts, and suggests actions, including alternatives ("channel names start with #; did you mean '#barnyard-friends'?").
- Raise errors at the API or UI boundary where the user's intent is known: either validate upfront, or catch the low-level error and re-raise a contextual one chained to it (Python `raise ... from err`), which avoids duplicating checks and extra round trips.
- Give developers programmable errors: specific types, codes and metadata grouped in a hierarchy, so upstream code can recover and tell its own users what to do.
- Shift left: cheap static checks (lengths, checksums on card or ISBN numbers) early and often; validate a multi-step operation (like money movement) before the first side effect; ship a high-fidelity fake or test mode (Stripe's magic card numbers such as 4000 0000 0000 9995 for insufficient funds); and use heuristic confirmations or dry runs (warn when a retry policy would make 601 attempts in 600 seconds, overridable with a flag).
- To grow product sense: ask "why" often, switch between system and user views, write scenario tests, and spend time in customer support.

## Links

- [Cursor deepdive](https://newsletter.pragmaticengineer.com/p/cursor) — Example of the newsletter's Tuesday deepdives, on how Cursor is built. (not read: fetch limit)
- [How Claude Code is built](https://newsletter.pragmaticengineer.com/p/how-claude-code-is-built) — Deepdive into Claude Code's tech stack, architecture and team. (not read: fetch limit)
- [When AI writes almost all code, what happens to software engineering?](https://newsletter.pragmaticengineer.com/p/when-ai-writes-almost-all-code-what) — Earlier analysis noting startups hiring "product engineers" who define their own work as AI writes more code. (not read: fetch limit)
- [The Product-Minded Software Engineer](https://blog.pragmaticengineer.com/the-product-minded-engineer/) — Gergely's older article listing traits and tips for building "product muscle" as an engineer. (not read: fetch limit)
- [Ent (entgo.io)](https://entgo.io/) — Open-source Go entity framework that grew out of Facebook's EntSchema, which the author built. (not read: fetch limit)
- [Temporal](https://temporal.io/) — Open-source durable execution workflow service where the author is now a product manager. (not read: fetch limit)
- [The Product-Minded Engineer (O'Reilly)](https://www.oreilly.com/library/view/the-product-minded-engineer/9781098173722/) — The book: product thinking, user empathy, scenarios, edge cases and diagnostics for engineers. (not read: fetch limit)
- [The Product-Minded Engineer (Drew Hoskins' Substack)](https://drewhoskins.substack.com/) — The author's newsletter on product thinking for engineers. (not read: fetch limit)

## Packages and tools

- [Temporal](https://github.com/temporalio/temporal) — Durable execution engine for long-running workflows with retries. · area: devops-infra
- [ent](https://github.com/ent/ent) — Go entity framework with code generation for schemas and graph traversal. · area: databases-orms
- [Stripe test mode](https://docs.stripe.com/testing) — Test environment with magic card numbers that trigger specific decline codes. · area: testing

## Worth learning next

- Design an error hierarchy and error codes for a Node.js API (for example extending `Error` with `cause`, mapping to RFC 9457 problem details).
- Build a fake for one external dependency your service calls (a payment provider or webhook sender) and use it in integration tests.
- Scenario-based test writing as a way to think about edge cases before coding.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/the-product-minded-engineer
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bdc7bfb23abf34)
