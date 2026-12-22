---
title: "Building Codex with Tibo Sottiaux"
source: "The Pragmatic Engineer"
date: 2026-09-09
topic: llm-usage
tags: [coding-agents, agent-harness, codex, code-review, rust]
link: "https://newsletter.pragmaticengineer.com/p/building-codex-with-tibo-sottiaux"
gmail_thread: "1a086e8eb50c9519"
---

## Summary

Podcast episode with OpenAI's Tibo Sottiaux, one of Codex's creators and now head of Core Products & Platform. Gergely Orosz's twelve takeaways cover why the Codex CLI is written in Rust and open source, why it works with other providers' models, how the harness evolves with each model, how OpenAI uses Codex across the development lifecycle (code review, maintenance, re-architecture), and Tibo's career lessons from Google and DeepMind.

## Key takeaways

- Pick the language for the target scale up front: Codex was built in Rust for performance, security and efficiency across millions of cloud machines, even though models were then weaker at writing Rust, to avoid a rewrite later.
- The harness stays slightly ahead of the model, supplying guardrails, safety, efficiency, steerability and a developer message each turn; as models improve, some "crutches" are dropped and the harness shrinks.
- Being open source builds trust and a contributor community, but features get copied into other tools before Codex ships them; it also makes multi-provider support natural, since anyone could fork the harness for another model.
- An agent wired into Slack, docs and all code by default becomes the onboarding answer ("have you asked Codex?"); that works because the team keeps channels public and documents broadly readable.
- Code review shifts to automated correctness and security checks; conversations about what the system should do belong before the code is written.
- Maintenance (dependency upgrades) can take hours and re-architecture days instead of years, but only when the codebase has good abstractions and a solid test suite.
- Agents make it cheap to gather data before a decision: fire one off and get evidence in a minute instead of making a gut call.
- Career lesson: a well-liked project with hundreds of users was cancelled for lack of product-market fit; keep questioning the impact of what you work on rather than trusting "it's going well".

## Links

- [Building Codex with Tibo Sottiaux](https://newsletter.pragmaticengineer.com/p/building-codex-with-tibo-sottiaux) — Episode page with transcript and timestamps.
- [How Codex is built](https://newsletter.pragmaticengineer.com/p/how-codex-is-built) — Earlier deep dive on Codex's architecture (not read: from issue text).
- [Slow down to speed up: so much has changed in 6 months' time](https://newsletter.pragmaticengineer.com/p/slow-down-to-speed-up) — Earlier article referenced in the episode (not read: from issue text).
- [The creator of Clawd: "I ship code I don't read"](https://newsletter.pragmaticengineer.com/p/the-creator-of-clawd-i-ship-code) — Interview with OpenClaw's creator on shipping agent-written code (not read: from issue text).
- [Using Goals in Codex](https://developers.openai.com/cookbook/examples/codex/using_goals_in_codex) — OpenAI cookbook guide to long-running goals in Codex (not read: from issue text).
- [ChatGPT is now a partner for your most ambitious work](https://openai.com/index/chatgpt-for-your-most-ambitious-work) — OpenAI announcement on merging ChatGPT and Codex work features (not read: from issue text).

## Packages and tools

- [Codex](https://github.com/openai/codex) — OpenAI's open-source, Rust-based coding agent CLI that supports models from several providers · area: ai-llm
- [Rust](https://rust-lang.org) — Language chosen for Codex for performance and security at scale · area: runtime
- [turbopuffer](https://turbopuffer.com) — Vector and full-text search engine on object storage (sponsor) · area: databases-orms
- [Antithesis](https://antithesis.com) — Deterministic simulation testing that runs a whole system in a hostile environment and reproduces bugs (sponsor) · area: testing

## Worth learning next

- How the "harness" around a coding agent (permissions, sandboxing, context injection) is designed.
- Keeping a Node.js codebase "agent-friendly": clear module boundaries and fast tests that make large refactors safe.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/building-codex-with-tibo-sottiaux
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a086e8eb50c9519)
