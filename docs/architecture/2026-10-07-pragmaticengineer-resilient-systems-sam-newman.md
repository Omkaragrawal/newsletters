---
title: "Building resilient systems with Sam Newman"
source: "The Pragmatic Engineer"
date: 2026-10-07
topic: architecture
tags: [microservices, resilience, idempotency, distributed-systems, podcast]
link: "https://newsletter.pragmaticengineer.com/p/building-resilient-systems-with-sam"
gmail_thread: "1a1176723c1e52ce"
---

## Summary

Podcast episode notes with Sam Newman, author of Building Microservices and the new Building Resilient Distributed Systems. He calls microservices an architecture of last resort, gives his three rules of distributed systems, compares idempotency keys with request fingerprints, lays out four resilience concepts, and talks about AI: hedging vendors, cognitive surrender, and letting agents roam only inside module boundaries you designed.

## Key takeaways

- Clear definition of a microservice: it can be deployed without deploying anything else; softer one: split by business domain, not technical layer.
- Three rules: information takes time to travel; the thing you call is sometimes not there; resources run out. Most outages he sees come from the third (exhausted pools).
- Idempotency keys (client sends a UUID) are clean but need client and server changes; server-side fingerprints (hash of fields) retrofit easily but can reject legitimate repeats, e.g. a payment system that blocked same-amount purchases within 5 minutes.
- Resilience in four parts (after David Woods): robustness, rebound, graceful extensibility for surprises, and sustained adaptability; robustness adds complexity, which adds failure modes.
- Fail open vs fail closed is a business decision, not a purely technical one; observability is essential.
- With AI: stay multi-vendor and multi-model, consider replacing LLM calls with deterministic code, design module boundaries yourself and let agents work inside them; LLMs have no notion of causality, so guardrails alone aren't a long-term answer.

## Links

- [Building Resilient Distributed Systems](https://samnewman.io/books/building-resilient-distributed-systems) — Sam Newman's new book on the topics in the episode. (not read: from issue text)
- [Microservices Guide](https://martinfowler.com/microservices) — Martin Fowler's collected material on microservices, including the 2014 definition article. (not read: from issue text)
- [Understanding Spec-Driven Development: Kiro, spec-kit, and Tessl](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html) — Comparison of spec-driven AI development tools, raised in the specs-vs-code discussion. (not read: from issue text)
- [How Generative and Agentic AI Shift Concern from Technical Debt to Cognitive Debt](https://margaretstorey.com/blog/2026/02/09/cognitive-debt) — Margaret-Anne Storey on cognitive debt from AI-written code. (not read: from issue text)
- [Continuous Delivery](https://continuousdelivery.com) — Jez Humble's site on continuous delivery practices. (not read: from issue text)
- [Extreme Programming](https://martinfowler.com/bliki/ExtremeProgramming.html) — Fowler's bliki entry on XP. (not read: from issue text)
- [Growing Object-Oriented Software Guided by Tests](https://growing-object-oriented-software.com/) — The TDD book's site. (not read: from issue text)
- [Just Enough Software Architecture](https://www.georgefairbanks.com/book) — George Fairbanks' book; his architecturally-evident coding style idea is recommended. (not read: from issue text)
- [TDD, AI agents and coding with Kent Beck](https://newsletter.pragmaticengineer.com/p/tdd-ai-agents-and-coding-with-kent) — Earlier episode on TDD with AI agents. (not read: from issue text)
- [How AI will change software engineering, with Martin Fowler](https://newsletter.pragmaticengineer.com/p/martin-fowler) — Earlier episode with Fowler. (not read: from issue text)
- [Scaling Uber with Thuan Pham](https://newsletter.pragmaticengineer.com/p/scaling-uber-with-thuan-pham-ubers) — Related deep dive on Uber's scaling. (not read: from issue text)
- [Stop being skeptical about AI for development, with Charity Majors](https://newsletter.pragmaticengineer.com/p/stop-being-skeptical-about-ai-for) — Related episode on AI in development and observability. (not read: from issue text)
- [Beyond Vibe Coding with Addy Osmani](https://newsletter.pragmaticengineer.com/p/beyond-vibe-coding-with-addy-osmani) — Related episode on structured AI-assisted coding. (not read: from issue text)
- Recommended reading named in the episode: Fundamentals of Software Architecture (Ford, Richards), Balancing Coupling in Software Design (Khononov), and Parnas's "On the criteria to be used in decomposing systems into modules".

## Packages and tools

- [Honeycomb](https://www.honeycomb.io) — Observability platform mentioned in the observability discussion. · area: observability
- [Selenium](https://www.selenium.dev/) — Browser automation Newman used to show Google engineers that web functional tests were possible. · area: testing
- [NotebookLM](https://notebooklm.google/) — Used by Newman for book research, with every surfaced source checked by hand. · area: ai-llm

## Worth learning next

- Idempotency keys for payment and webhook APIs in Node.js (storage, TTLs, concurrent duplicates).
- Modular monolith boundaries before splitting into services.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/building-resilient-systems-with-sam
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1176723c1e52ce)
