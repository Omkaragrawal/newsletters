---
title: "64 AI Engineering Concepts, Clearly Explained"
source: "System Design One"
date: 2026-10-20
topic: ai-engineering
tags: [rlhf, vector-search, quantization, structured-output, mcp, lora]
link: "https://newsletter.systemdesign.one/p/advanced-ai-concepts-explained"
gmail_thread: "1a1598008f71d5d5"
---

## Summary

Part 2 of a four-part series explaining AI engineering concepts for software engineers. Each concept gets a definition, an analogy, a common mistake and a "why it matters" note. The free portion covers concepts 18 to 27: RLHF, pretraining, vector search and ANN, in-context learning, hallucination and grounding, quantization, context windows, structured outputs, MCP, and parameter-efficient fine-tuning with LoRA. The remaining concepts (diffusion models through chunking) are for paid subscribers. The common thread is that each technique solves one specific problem and still needs evaluation.

## Key takeaways

- RLHF trains a reward model on human comparisons, then trains the LLM toward higher-scoring answers; a preferred answer is not a verified one, so check accuracy separately from tone.
- Approximate nearest-neighbour indexes trade some recall for speed; compare retrieval quality, latency and memory before choosing settings.
- Few-shot examples steer a model without changing its weights; use varied and difficult examples so it does not latch onto a single keyword.
- A citation is not a fact-check: verify that sources exist and support the claim, and give the system a way to say the evidence is insufficient.
- Quantization reduces memory at the cost of precision, but is not always faster; test quality and latency on your hardware. A larger context window does not mean every detail is used reliably.
- Structured outputs and constrained decoding guarantee format, not correctness; still validate values and handle refusals.
- MCP standardizes how apps connect to tools, but servers are not automatically trusted: limit permissions and require approval for powerful actions. LoRA adapters only work with the base model and layers they were trained on.

## Links

- [64 AI Engineering Concepts, Clearly Explained (Part 2)](https://newsletter.systemdesign.one/p/advanced-ai-concepts-explained) — The article itself, whose free part has no outbound references: it explains concepts 18 to 27 (RLHF, pretraining, vector search, in-context learning, grounding, quantization, context windows, structured outputs, MCP and LoRA), each with an analogy, a common mistake and why it matters. Footnote text and later concepts are behind the paywall.

## Packages and tools

- [Model Context Protocol](https://modelcontextprotocol.io/) — Open standard for connecting LLM apps to tools and data sources; the article warns that MCP servers still need scoped permissions and approval for risky actions. · area: ai-llm

## Worth learning next

- JSON-schema structured outputs with validation in a Node.js LLM service
- HNSW index tuning (recall vs latency) in pgvector
- Scoping MCP server permissions and approval steps for agent tools

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/advanced-ai-concepts-explained
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1598008f71d5d5)
