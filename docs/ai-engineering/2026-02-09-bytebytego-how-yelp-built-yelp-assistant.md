---
title: "How Yelp Built \"Yelp Assistant\""
source: "ByteByteGo"
date: 2026-02-09
topic: ai-engineering
tags: [rag, case-study, llm-latency, guardrails, hybrid-search, llm-as-judge]
link: "https://blog.bytebytego.com/p/how-yelp-built-yelp-assistant"
gmail_thread: "19c4341afa1d3313"
---

## Summary

A case study, written with Yelp, of taking the Yelp Assistant on business pages from demo to production. The assistant answers questions like "Is the patio heated?" with a cited answer built from reviews, photos and business attributes using RAG. The article contrasts the prototype (a Redis snapshot per business and one big prompt) with the production design: tiered freshness, separate stores for structured facts and free text, hybrid photo retrieval, a unified content API, several small fine-tuned models for question analysis, and a large model only for the final answer. Latency dropped from over 10 seconds to under 3.

## Key takeaways

- Split the monolithic prompt into a pipeline: small fine-tuned models (GPT-4.1-nano) for trust and safety, inquiry type, content source selection and keyword generation, and a large model only for the final cited answer. Using small models for analysis cut cost and sped up inference by nearly 20%.
- Set freshness per content type: streaming ingestion for reviews and attributes (visible within 10 minutes), weekly batch for menus and website text. A stale "is it open?" answer is worse than no answer.
- Keep canonical facts out of the text index: structured facts (hours, amenities) live in Cassandra in an entity-attribute-value layout, reviews and photos in search indices. This stops anecdotes overriding facts and lets new attributes be added without migrations. Prefer authoritative fields for objective questions and reviews for subjective ones.
- A Content Fetching API in front of all stores parallelises reads, enforces latency budgets and keeps p95 retrieval under 100 ms; at p50 question analysis takes ~1.4 s, retrieval ~0.03 s, first byte ~0.9 s and the full answer ~3.5 s.
- Serving tricks: stream tokens over Server-Sent Events (they moved to FastAPI), run analysis steps and store reads concurrently, and cancel all downstream work as soon as a guardrail classifier rejects the request.
- Citations: the model emits markers like [S1] that refer to snippet IDs; a resolution step maps them back to the review, caption or attribute and verifies that every cited snippet exists.
- Evaluation: six quality dimensions, each scored by its own LLM judge with a strict rubric (for example Correctness against the retrieved snippets). Tone and style proved hard to automate, so they were handled with principles written with marketing and curated few-shot examples.
- Lessons: retrieval is never finished (start with keywords for precise intents, add embeddings for exploratory ones, tune from failure logs); prompt growth silently eats cost savings, so version prompts, track their token counts and assemble only the instructions and examples each question type needs; build guardrails as small parallel checks that can cancel the rest of the pipeline.

## Packages and tools

- [FastAPI](https://github.com/fastapi/fastapi) — Python async web framework Yelp moved to for streaming answers over Server-Sent Events · area: web-frameworks
- [Apache Cassandra](https://cassandra.apache.org) — Wide-column database holding Yelp's structured business facts in an EAV layout · area: databases-orms
- [Apache Lucene](https://lucene.apache.org) — Search library behind the text indices for reviews and captions · area: databases-orms
- [Redis](https://redis.io) — In-memory store used for the prototype's per-business content snapshot · area: databases-orms

## Worth learning next

- Yelp's own write-up, published later: [Building Biz Ask Anything from prototype to product](https://engineeringblog.yelp.com/2026/03/building-baa-from-prototype-to-product.html).
- Prototype the "small classifiers in parallel, cancel on reject, big model last" pattern in a Node.js service with AbortController and SSE streaming.
- Compare an EAV table versus a JSONB column for fast-changing attributes in a Postgres-backed service.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-yelp-built-yelp-assistant
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c4341afa1d3313)
