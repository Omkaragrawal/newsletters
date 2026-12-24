---
title: "LA Times reporting on entry-level collapse: Why even Stanford grads are getting ghosted"
source: "newline"
date: 2026-01-13
topic: engineering-career
tags: [career, ai-impact, rag, evals, hiring]
link: ""
gmail_thread: "19bb866abf3a7754"
---

## Summary

newline's email argues that AI is not replacing senior engineers but squeezing the entry level: teams keep output steady with fewer, more experienced engineers and use AI for the junior-style tasks (well-defined tickets, boilerplate, glue code, first-pass debugging). Hiring filters shift from pedigree to speed to outcome and the ability to verify and ship. The way out it proposes is becoming the engineer who builds AI systems that can be measured and improved, with a six-step RAG-focused playbook.

## Key takeaways

- Before tuning prompts, prove retrieval works: measure recall, precision and MRR on 50 to 100 real queries, because polishing generation while the right context is never retrieved is the most common blind spot.
- Pull retrieval levers in order of effort: reranking first, then metadata filters, then query rewriting and routing; fine-tune embeddings only once a feedback flywheel has produced enough labelled pairs.
- Build a data flywheel early: thumbs-down or "did this answer your question?" feedback feeds an eval set that grows from 50 cases to 1,000+.
- Junior work AI now attempts well: implementing a clear ticket, boilerplate, API glue, small refactors, tests for known behaviour, code search and first-pass debugging; the hiring premium moves to verification and handling ambiguity.
- Show proof like an engineer: a repo that states the problem, what was measured, what changed and what improved beats a demo.

## Links

- [They graduated from Stanford. Due to AI, they can't find a job (LA Times)](https://www.latimes.com/business/story/2025-12-19/they-graduated-from-stanford-due-to-ai-they-cant-find-job) — Reports that new Stanford CS graduates face far fewer offers as companies hire fewer juniors and lean on experienced engineers with AI, pushing graduates toward master's programmes or startups and universities to rethink curricula.

## Worth learning next

- Add retrieval metrics (recall@k, MRR) to a RAG prototype before changing any prompt.
- Rerankers and metadata filtering in a vector search setup (for example pgvector or OpenSearch from Node.js).

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bb866abf3a7754)
