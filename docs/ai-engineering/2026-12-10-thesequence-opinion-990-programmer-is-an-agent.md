---
title: "The Sequence Opinion - Issue #990: When the Programmer Is an Agent"
source: "TheSequence"
date: 2026-12-10
topic: ai-engineering
tags: [coding-agents, formal-verification, contracts, programming-languages]
link: "https://thesequence.substack.com/p/the-sequence-opinion-issue-990-when"
gmail_thread: "1a25fd86e93346f2"
---

## Summary

An opinion essay (mostly paywalled) on Truss, an open-source prototype language from Bret Taylor that asks what a programming language should optimise for when an agent writes the code. Truss asks for more at authoring time (contracts, providers and proof evidence) so the result is cheaper to verify. The free part shows the core argument through a budget-spending example; the building blocks and packaging details are for paid readers.

## Key takeaways

- When the same model writes the code and the explanation of why it is correct, you still have no independent check; give the agent a precise specification plus a checker and let it iterate: the model proposes, the machinery checks.
- Agent-oriented languages can afford to demand more effort up front (contracts, proofs) because agents don't mind the extra typing, and verification becomes cheaper downstream.
- Packages can carry their own evidence, so a consumer can trust a dependency's claims without re-checking everything.
- The catch: a proof is only as good as the specification a human approved, so spec review becomes the critical human step.

## Links

- [The Sequence Opinion - Issue #990: When the Programmer Is an Agent](https://thesequence.substack.com/p/the-sequence-opinion-issue-990-when) — The essay itself; the free part covers the budget example and the propose-and-check framing, and the details of contracts, providers, proof evidence and packages are behind the paywall. (not read: paywall)

## Worth learning next

- Property-based testing (fast-check in Node.js) as a practical "checker" to hand coding agents today.
- Design by contract and lightweight formal methods (TLA+, Dafny) to see what spec-first workflows look like.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-opinion-issue-990-when
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a25fd86e93346f2)
