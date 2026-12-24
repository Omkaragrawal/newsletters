---
title: "[Hands-on] Build Semantic Search Inside Your Database Without an Embedding Pipeline"
source: "Daily Dose of Data Science"
date: 2026-08-08
topic: databases
tags: [vector-search, mongodb, embeddings, quantization, agent-memory]
link: "https://blog.dailydoseofds.com/p/hands-on-build-semantic-search-inside"
gmail_thread: "19fddf5ee0757e2c"
---

## Summary

Three items. The sponsored lead (MongoDB) shows Atlas Vector Search's auto-embedding: an index config names a text field and a Voyage AI model, and the database generates the vectors and re-embeds documents when they change, replacing the separate embedding service, vector store and sync job; a `$vectorSearch` over 21,000 movie plots returns matches that share no keywords with the query. The second item explains eight LLM number formats (FP32, TF32, BF16, FP16, FP8, INT8, INT4, NF4) by how they split bits between exponent (range) and mantissa (precision). The third promotes the authors' crash-course parts on six memory optimisation techniques for agents in LangGraph and explains why agent memory is a context-management design problem.

## Key takeaways

- Stale vectors are a silent failure: an external embedding pipeline that runs once lets search quality decay as data changes, with nothing visibly broken; in-database auto-embedding re-embeds on every document change.
- Exponent bits set range, mantissa bits set precision: cutting exponent causes overflow (FP16 tops out at 65,504 and needs loss scaling), cutting mantissa causes rounding error; BF16 keeps FP32's range, so it became the pre-training default.
- Memory maths: a 7B model needs 28 GB in FP32, about 7 GB in INT8 (often under 1% quality loss) and about 4.1 GB as Ollama's default Q4_K_M GGUF (~4.8 bits per weight).
- For a fixed memory budget a 70B model at 4-bit usually beats a 13B at 16-bit; the sharp quality drop is between 3-bit and 4-bit, which is why 4-bit is the default in Ollama and vLLM.
- INT4 methods need calibration data: GPTQ compensates later weights for errors already made, AWQ scales up high-signal channels first; NF4 spaces 16 levels along a normal distribution and powers QLoRA (65B fine-tuning on one 48 GB GPU).
- TF32 only lives inside tensor cores (no memory saving) but gives about 3x faster matmuls on Ampere+ with no code change; FP8 comes as E4M3 for weights and activations and E5M2 for gradients, and needs per-tensor or per-block scaling.
- A late-2025 RL fine-tuning paper found BF16 rounding drift made training and inference engines disagree on token probabilities; moving the pipeline to FP16 removed it.
- Agent memory isn't in the model: the system must choose what to keep, drop and retrieve before each call (short-term, long-term, entity, contextual and user memory).

## Links

- [MongoDB Atlas](https://www.mongodb.com/atlas) — Sponsor: managed MongoDB whose Vector Search index can auto-embed a text field with a Voyage AI model. (not read: fetch limit)
- MongoDB University AI Skill Badges — Sponsor's badge courses on vector search, agent memory and RAG; only a tracking link in the mail. (not read: fetch limit)
- LLM quantization techniques (Daily Dose of DS) — The authors' earlier post on several quantization methods; only a tracking link in the mail. (not read: fetch limit)
- Quantization deep dive (Daily Dose of DS) — Longer article with the simplified maths behind these methods; only a tracking link in the mail. (not read: fetch limit)
- LoRA explainer (Daily Dose of DS) — Background on low-rank adapters used with NF4 in QLoRA; only a tracking link in the mail. (not read: fetch limit)
- AI Agents crash course Parts 16 and 17 (Daily Dose of DS) — Six production memory optimisation techniques implemented with LangGraph; only tracking links in the mail. (not read: fetch limit)
- AI Agents crash course Parts 8 and 9 (Daily Dose of DS) — Five memory types and how to implement, customise and reset them with CrewAI; only tracking links in the mail. (not read: fetch limit)

## Packages and tools

- [MongoDB Atlas Vector Search](https://www.mongodb.com/products/platform/atlas-vector-search) — Vector index with `autoEmbed` fields that generate and refresh embeddings inside the database · area: databases-orms
- [Voyage AI](https://www.voyageai.com/) — Embedding models (voyage-4) used by Atlas auto-embedding · area: ai-llm
- [Ollama](https://github.com/ollama/ollama) — Runs local LLMs; pulls 4-bit Q4_K_M GGUF weights by default · area: ai-llm
- [vLLM](https://github.com/vllm-project/vllm) — LLM inference server where 4-bit quantised models are common · area: ai-llm
- [LangGraph](https://github.com/langchain-ai/langgraph) — Agent graph framework used for the memory optimisation lessons · area: ai-llm
- [CrewAI](https://github.com/crewAIInc/crewAI) — Multi-agent framework used for the memory-types lessons · area: ai-llm

## Worth learning next

- Keeping embeddings in sync with source data (change streams, outbox pattern or in-database auto-embedding) for a Node.js app.
- Quantisation choices for self-hosted models: GGUF, GPTQ, AWQ, FP8.
- Designing agent memory as context management: what to store, summarise and retrieve.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/hands-on-build-semantic-search-inside
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19fddf5ee0757e2c)
