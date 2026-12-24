---
title: "Build a Multi-Agent GTM Intelligence System"
source: "Daily Dose of Data Science"
date: 2026-08-26
topic: ai-engineering
tags: [multi-agent, crewai, mcp, context-compaction, prompt-caching, kv-cache]
link: "https://blog.dailydoseofds.com/p/build-a-multi-agent-gtm-intelligence"
gmail_thread: "1a03a9b7da27d16a"
---

## Summary

A sponsored, hands-on build of a three-agent sales (go-to-market) research pipeline with CrewAI, OpenRouter and the Seltz web index exposed as an MCP server. A Signal Hunter finds trigger events (leadership hires, funding, launches) at target companies, a People Enricher pulls each person's full career record, and an Outreach Strategist with no tools merges both into a ranked list with a tailored first line. The point is the "join problem": answers that need two records merged are cheap when retrieval returns full structured records and costly when it returns snippets you must fetch and parse. A second section explains why compacting an agent's context can raise cost under prefix caching, and compares five compaction strategies.

## Key takeaways

- Compaction can cut tokens and still raise the bill: with Anthropic prefix caching, cache reads cost 10% of base input and cache writes 1.25x, so 100K cached tokens bill like 10K, while a fresh 10K summary bills like 12.5K; repeated threshold-triggered compactions keep resetting the cache.
- Five ways to shrink context: truncation (cheap, loses early decisions), rolling summarisation (still moves the cache boundary), prompt compression with a small scoring model (LLMLingua reports up to 20x), RAG over history (retrieval precision becomes the failure mode), and serving-layer KV-cache eviction (H2O, SnapKV, StreamingLLM), which loses compute, not information.
- KV blocks that don't fit in GPU memory can be offloaded to CPU RAM, NVMe or a remote store and reloaded instead of recomputed in prefill; LMCache does this for vLLM, SGLang and Dynamo, and CacheBlend reuses blocks at any prompt position.
- Split multi-agent pipelines by job: retrieval agents get the MCP tool, and the final merging agent gets none, so it reasons only over upstream outputs.
- Snippet search forces a search-fetch-parse loop per entity; for joins across people and news, prefer retrieval that returns full structured records, and use open web search for discovery and for the single top executive.
- CrewAI's `MCPServerHTTP` attaches any HTTP MCP server to agents through the `mcps` parameter, with `cache_tools_list` to avoid re-listing tools; tasks chain through `context=[...]` in a sequential process.

## Links

- [Seltz](https://seltz.ai/) — The sponsor's web index for agents, with people and news scopes that return full structured records; reachable as an MCP server. (not read: fetch limit)
- [LMCache](https://github.com/LMCache/LMCache) — KV-cache management layer that stores and reuses KV cache across requests and serving engines (vLLM, NVIDIA Dynamo and others) to cut time to first token in long-context, multi-turn and RAG workloads.

## Packages and tools

- [crewai](https://github.com/crewAIInc/crewAI) — Python multi-agent orchestration framework; `MCPServerHTTP` connects agents to HTTP MCP servers. · area: ai-llm
- [OpenRouter](https://openrouter.ai) — LLM gateway used as the model provider for the crew. · area: ai-llm
- [Seltz](https://seltz.ai/) — Web index for agents with structured people and news results, via MCP. · area: ai-llm
- [Streamlit](https://streamlit.io) — Python app framework used to show the agents running in sequence. · area: frontend-ui
- [LLMLingua](https://github.com/microsoft/LLMLingua) — Prompt compression that drops low-relevance tokens (up to 20x reported). · area: ai-llm
- [LMCache](https://github.com/LMCache/LMCache) — KV-cache offloading and reuse for vLLM, SGLang and Dynamo, with CacheBlend. · area: ai-llm
- [vLLM](https://github.com/vllm-project/vllm) — LLM serving engine that LMCache plugs into. · area: ai-llm
- [SGLang](https://github.com/sgl-project/sglang) — LLM serving engine supported by LMCache. · area: ai-llm

## Worth learning next

- Measure cache read and write tokens in your own agent loops before adding compaction.
- How KV-cache offloading changes capacity planning for self-hosted inference.
- Designing MCP tools that return complete structured records rather than snippets.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/build-a-multi-agent-gtm-intelligence
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a03a9b7da27d16a)
