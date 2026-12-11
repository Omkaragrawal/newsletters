---
title: "6 KV Cache Quantization Approaches"
source: "Daily Dose of Data Science"
date: 2026-10-24
topic: ai-engineering
tags: [kv-cache, quantization, llm-inference, rag, mcp]
link: "https://blog.dailydoseofds.com/p/6-kv-cache-quantization-approaches"
---

## Summary

The main piece explains that quantizing model weights does not shrink the KV cache, which grows with retained tokens and concurrent requests, and walks through six ways to quantize the cache itself. They range from FP8 storage and INT8/INT4 integers to choices about scale granularity, KIVI's different grouping for keys and values, mixed precision with a recent-token buffer, and non-uniform or outlier-aware schemes. It stresses checking real savings against overhead and quality on your own workload. A second piece argues that retrieval should become a standing, continuously synced layer exposed as a tool (for example over MCP) that both RAG apps and agents call. The issue opens with a sponsored item.

## Key takeaways

- Halving bits (16 to 8) halves raw KV data, but scales, metadata and high-precision buffers reduce the real saving.
- INT4 has only 16 levels, so nearby values can collapse to the same level; dequantization work in the attention kernel can offset bandwidth gains.
- Granularity matters: smaller groups limit the damage from an outlier but each group needs its own scale in memory.
- KIVI groups keys per channel across tokens (outliers cluster in channels) and values per token, targeting 2-bit storage without fine-tuning.
- Keeping recent tokens in a full-precision buffer and quantizing older blocks trades memory saving for accuracy on fresh context.
- Benchmark against an unquantized cache with the same model, prompts, output lengths and concurrency, measuring memory, decode latency and long-context quality.
- A retrieval layer separates continuous ingestion (connectors, change detection with content hashing) from querying (expansion, hybrid search, reranking, source attribution).

## Worth learning next

- KV cache quantization options in vLLM and how they affect concurrency on a fixed GPU
- PagedAttention and prefix caching as complementary ways to manage KV memory
- Building an incremental, change-driven ingestion pipeline for RAG with Kafka and content hashing
