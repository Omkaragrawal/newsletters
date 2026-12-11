---
title: "LLM Prompt Caching Versus Semantic Caching"
source: "ByteByteGo"
date: 2026-10-21
topic: ai-engineering
tags: [caching, llm, prompt-caching, semantic-caching, cost-optimization]
link: "https://blog.bytebytego.com/p/llm-prompt-caching-versus-semantic"
---

## Summary

The article compares the two main ways to cut repeated work in LLM applications. Prompt caching reuses the model's processed input (the KV states) for requests that share an exact prefix, such as fixed instructions or a long manual, so stable content must come first and match byte for byte. Semantic caching sits in the application: it embeds the incoming question, finds a similar earlier question, and returns the stored answer without calling the model. The hard parts of semantic caching are picking a similarity threshold, scoping by context (user, version, language), and invalidating stale answers. The two techniques work well together.

## Key takeaways

- Input tokens get expensive because a short question often travels with thousands of tokens of instructions, examples, documents and history.
- Prompt caching matches on the start of the input only: put stable content first, since even a timestamp or request ID at the top breaks reuse. Cached reads are discounted (for example 1/10 of the input rate, with writes costing more), and output tokens are still billed.
- Semantic caching flow: embed the question, search stored question embeddings, validate the candidate, return it on a hit, call the LLM on a miss. A miss costs more than having no cache at all.
- No threshold works for every app: a strict one misses real paraphrases, a loose one returns wrong answers. Negation, numbers, dates and plan tiers ("before shipping" vs "after shipping") break naive similarity, and a score of 0.92 does not mean a 92% chance of being right.
- Scope cache lookups with metadata filters (customer, permissions, product version, language, source-data version), because the question text alone is not enough.
- Invalidation options: a TTL (bounds staleness but does not remove it), versioning (whole-knowledge-base versions are simple, per-document dependencies are more selective), and dropping entries when prompts or output settings change.
- Never let a cached reply stand in for an action, such as a cached "subscription cancelled" message.

## Worth learning next

- A Redis-backed semantic cache in Node.js with vector search and metadata filters
- Structuring prompts for provider prompt caching and measuring cached input tokens
