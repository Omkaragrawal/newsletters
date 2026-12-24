---
title: "The Sequence Opinion #786: The Great Absorption: When System Code Becomes Model Weights"
source: "TheSequence"
date: 2026-01-08
topic: ai-engineering
tags: [agent-harness, agent-design, bitter-lesson, frontier-models]
link: "https://thesequence.substack.com/p/the-sequence-opinion-786-the-great"
gmail_thread: "19b9d865363ce4d4"
---

## Summary

Jesus Rodriguez argues that agent builders keep losing a version of Rich Sutton's "Bitter Lesson": hand-built orchestration (prompt chains, parsers, retrieval glue, agent loops) gets made obsolete when a new frontier checkpoint learns to do the same thing inside the model. Over the last three years capabilities have migrated from the system around the model into its weights. Only the opening is free; the main argument (the "Software 1.0 vs Software 2.0" section onwards) is paywalled.

## Key takeaways

- Treat scaffolding as temporary: any layer that compensates for a current model weakness (output parsing, step-by-step prompting, simple tool routing) is a candidate to be absorbed by the next model release.
- Design question for every component: is this permanent infrastructure (data access, permissions, state, observability, evaluation) or a workaround that a better model will make redundant?
- Keep workaround layers thin and easy to delete, so a model upgrade lets you remove code instead of rewriting the system around it.

## Links

- [The Sequence Opinion #786](https://thesequence.substack.com/p/the-sequence-opinion-786-the-great) — The full essay on which parts of an AI stack get absorbed into model weights and which survive; only the three-paragraph introduction is free. (not read: paywall)

## Worth learning next

- Agent harness design: which responsibilities (tool permissions, memory, retries, evals) belong outside the model regardless of model quality.
- Reading model release notes (structured outputs, native tool use, long context) and pruning prompt or parser code that they make redundant.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-opinion-786-the-great
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19b9d865363ce4d4)
