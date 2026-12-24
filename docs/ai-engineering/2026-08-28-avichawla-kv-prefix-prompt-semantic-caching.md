---
title: "KV vs Prefix vs Prompt vs Semantic Caching"
source: "Daily Dose of Data Science"
date: 2026-08-28
topic: ai-engineering
tags: [kv-cache, prompt-caching, semantic-caching, llm-inference, vllm, agent-memory]
link: "https://blog.dailydoseofds.com/p/kv-vs-prefix-vs-prompt-vs-semantic"
gmail_thread: "1a044d78daed66ee"
---

## Summary

The issue separates four things in an LLM stack that are all called "caching": the per-request KV cache of attention keys and values, server-side prefix caching that reuses those tensors across requests (vLLM's hash-chained 16-token blocks), provider prompt caching that bills the same reuse (0.1x read, 1.25x write on Anthropic and OpenAI), and semantic caching that returns stored responses for similar prompts. The first three are exact-match and never change the answer, so a miss only costs money and latency; the semantic cache is fuzzy and can return a wrong answer with a 200. It closes with production rules for keeping prefix caches alive. A lead item covers why Zep built its own graph store (Konig) for millions of small per-user memory graphs.

## Key takeaways

- Put stable content first and variable content last: a timestamp, request id or user name near the top of the system prompt invalidates every cached block after it; tool schema reorders, toggling provider features (web search, citations, thinking config, tool_choice) and summarising history all rewrite the prefix too.
- The KV cache turns each decode step into a matrix-vector multiply but makes decode memory-bandwidth-bound; for a 70B model at BF16 a single 128K context holds around 40 GB of cache, roughly the size of the whole model at 4-bit, which is why GQA, MLA and FP8 cache quantisation matter.
- vLLM prefix caching hashes each 16-token block with its parent's hash, so a block only hits if everything before it matched; it saves prefill only (decode time is unchanged), partial trailing blocks are always recomputed, and on truly unique traffic the hashing can cost throughput.
- RAG defeats prefix caching: the same retrieved chunks in a different order share nothing under a chain hash.
- Anthropic's prompt cache looks back at most 20 blocks from a breakpoint for an older write, so adding more than 20 blocks between calls stops the hits; cache entries are per model, so routing to a cheaper model pays full prefill again.
- Semantic cache thresholds (published defaults range 0.75 to 0.97) trade hit rate against confidently wrong answers, and negations or prompts differing in one operational value embed almost identically, so measure wrong-answer rate, not hit rate.
- Per-user agent memory graphs are many, small and mostly cold, the opposite of the one big resident graph that Neo4j-style databases optimise for; Zep's Konig tiers graphs across RAM, local NVMe and object storage and reports p95 retrieval under 100 ms from a thousand to tens of millions of graphs.

## Links

The email carries Substack tracking redirects; clean URLs were found by search. The fetch budget was used up, so summaries come from the issue text.

- [Zep: Why we built a graph database service for agent memory](https://blog.getzep.com/why-we-built-a-graph-database-service-for-agent-memory/) — Zep's design for Konig: hot graphs in RAM, warm on NVMe, idle in object storage, per-graph encryption keys and retention, inline PageRank per query, AVX-512 search kernels and bi-temporal facts. (not read: fetch limit)
- [Building RAG systems course, Part 12](https://www.dailydoseofds.com/building-rag-systems-course-part-12-with-implementation/) — The prefill/decode split, the KV cache memory formula with printed tensors, and why prefix caching underperforms on RAG, with fixes. (not read: fetch limit)
- [Building RAG systems course, Part 13](https://www.dailydoseofds.com/building-rag-systems-course-part-13-with-implementation/) — Prefilling a corpus into a cache before queries arrive, with the storage arithmetic and break-even query count. (not read: fetch limit)
- RAG course Parts 14 and 15 — Cache compression that must run before a query exists, training-based approaches, and what production needs. (not read: link not resolved)

## Packages and tools

- [vLLM](https://github.com/vllm-project/vllm) — LLM serving engine whose automatic prefix caching uses hash-chained 16-token KV blocks with LRU eviction. · area: ai-llm
- [Zep](https://github.com/getzep/graphiti) — Agent memory platform built on temporal knowledge graphs (Graphiti); Konig is its graph storage service. · area: ai-llm
- [Neo4j](https://neo4j.com/) — Graph database built for one large resident graph, contrasted with per-user memory graphs. · area: databases-orms

## Worth learning next

- Structure prompts in a Node.js LLM service for maximum prompt-cache hits (stable system prompt and tools first, per-request data last) and track cache-read tokens per request.
- How GQA and MLA shrink KV cache size, and the KV cache memory formula for capacity planning.
- Evaluation for a semantic cache: a labelled set of near-duplicate prompts to measure wrong-answer rate per threshold.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/kv-vs-prefix-vs-prompt-vs-semantic
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a044d78daed66ee)
