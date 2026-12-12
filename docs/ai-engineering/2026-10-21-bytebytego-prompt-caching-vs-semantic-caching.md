---
title: "LLM Prompt Caching Versus Semantic Caching"
source: "ByteByteGo"
date: 2026-10-21
topic: ai-engineering
tags: [caching, llm, prompt-caching, semantic-caching, cost-optimization]
link: "https://blog.bytebytego.com/p/llm-prompt-caching-versus-semantic"
gmail_thread: "1a15f1b20fe2ea5e"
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

## Links

- [How caching works](https://huggingface.co/docs/transformers/en/cache_explanation) — Hugging Face Transformers docs on the KV cache, which stores attention keys and values for already processed tokens so each generation step does not recompute them, and on the `Cache` classes (dynamic and static layers) that manage those tensors.
- [Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching) — OpenAI's guide to its automatic prompt caching: prompts that share a long enough prefix (1,024 tokens minimum on newer models) up to a breakpoint get a cache hit, with a default minimum lifetime of about 30 minutes on newer models and an optional longer retention setting.
- [Techniques to optimize semantic caching](https://redis.io/blog/10-techniques-for-semantic-cache-optimization) — Redis blog post listing ten ways to raise semantic cache hit rates without wrong answers: cleaning noise from queries, tuning embeddings and similarity thresholds, LLM reranking, metadata filters, adaptive TTLs, hit/miss monitoring, pre-warming and mixing lexical with semantic matching.
- [Prompt caching diagnostics](https://developers.openai.com/api/docs/guides/prompt-caching/diagnostics) — OpenAI's page on prompt cache diagnostics in the Responses API, which compares a request with an earlier response to explain why a prefix was not reused, lists common miss causes with fixes, and covers pricing and limits.

## Packages and tools

- [transformers](https://github.com/huggingface/transformers) — Hugging Face's Python library for transformer models, whose cache documentation explains KV caching. · area: ai-llm
- [OpenAI API](https://developers.openai.com/api/docs/guides/prompt-caching) — LLM API with automatic prompt caching on shared prefixes and usage fields that report cached tokens. · area: ai-llm
- [Anthropic API](https://www.anthropic.com/api) — Claude API whose prompt-cache pricing the article uses as its worked example: cache reads at 1/10 of the input rate, 5-minute writes at 1.25x and 1-hour writes at 2x. · area: ai-llm
- [Redis](https://redis.io/) — In-memory store with vector search; its LangCache service and blog are the article's reference for semantic cache tuning. · area: databases-orms

## Worth learning next

- A Redis-backed semantic cache in Node.js with vector search and metadata filters
- Structuring prompts for provider prompt caching and measuring cached input tokens

## Source

- Issue on the web: https://blog.bytebytego.com/p/llm-prompt-caching-versus-semantic
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a15f1b20fe2ea5e)
