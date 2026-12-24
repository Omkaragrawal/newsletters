---
title: "How to make AI better at product"
source: "Refactoring"
date: 2026-06-17
topic: engineering-career
tags: [product-management, adr, ai-pm, agent-loop, ai-workflows, context-engineering]
link: "https://refactoring.fm/p/how-to-make-ai-better-at-product"
gmail_thread: "19ed48a4a553bcb5"
---

## Summary

Luca Rossi argues that AI has advanced much further in engineering than in product work, and borrows from his coding harness to close the gap. Starting from Boris Cherny's "my job is to write loops", he says loop engineering forces systems thinking about reliability. Product is conceptually harder than coding because it depends on strategy and taste that resist hard rules, and code has deterministic gates that product lacks. His proposal, developed with Doug Peete of Atono: Product Decision Records (intent, design, trade-offs) modelled on ADRs, plus a product glossary of core abstractions, feeding a process where humans own intent and AI drafts specs grounded in both.

## Key takeaways

- Only 9% of surveyed teams used AI to help write product specs versus 90%+ for coding; the main reason was rework on generic AI specs. Atono's glossary-backed AI stories cut rework from about 60% to 20%.
- ADRs work for agents because they inject judgment by example rather than rules: Tolaria has 137 ADRs (why, options considered, superseding), and the AI cites and supersedes them reliably, so Luca rarely gives tech-design input now.
- A Product Decision Record captures intent (what the user must achieve), design (what we chose) and trade-offs (what we rejected and why); write one only for genuinely new product decisions, not for reusing a known pattern, and its size is independent of the epic or story.
- Recap docs act like database views: ARCHITECTURE.md and ABSTRACTIONS.md give the agent the 10,000-ft picture so it doesn't reread hundreds of ADRs; the product equivalent is a glossary of long-lived abstractions (for example Sidebar, Note List, the capture/organise/archive workflow).
- Proposed flow: human-written intent, AI-drafted spec grounded in glossary and PDRs, then either an AI prototype to inform judgment or a human tweak before building, ending with new PDRs and glossary updates at ship time.

## Links

- [Atono product glossary](https://atono.io/product-glossary) — Atono's page on using a shared product glossary to ground AI-written stories. (not read: fetch limit)
- [Atono](https://atono.io/) — The product-development platform partnering on the piece, which attaches design decisions to stories. (not read: fetch limit)
- Luca's earlier post on the 3Gs (guides, gates, guards), The State of Product Development survey, Atono's design-decisions docs and the podcast interview with Doug Peete were only reachable through tracking links. (not read: failed)

## Packages and tools

- [Tolaria](http://tolaria.md/) — Luca's open-source notes app, whose repo keeps 137 ADRs plus recap docs for the agent. · area: utilities

## Worth learning next

- Add a `docs/decisions/` folder of ADRs to a Node.js repo you use with a coding agent and see whether it cites them in new work.
- Draft a small product glossary for a system you own (domain terms, why each exists) and use it as context when asking an LLM for user stories.

## Source

- Issue on the web: https://refactoring.fm/p/how-to-make-ai-better-at-product
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ed48a4a553bcb5)
