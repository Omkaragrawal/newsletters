---
title: "Memory, Caches, and the Limits of Agents"
source: "Towards Data Science"
date: 2026-12-10
topic: ai-engineering
tags: [agents, agent-memory, prompt-caching, speculative-decoding, gpu]
link: ""
---

## Summary
A TDS "The Variable" digest framed around the shift from "tokenmaxxing" to cost-aware, outcome-focused AI work. Three highlighted pieces: short-term agent memory (trimming vs. summarizing long conversations with the OpenAI API); why speculative decoding sped up tool calls on a laptop but slowed replayed agent steps; and co-locating LLM inference with training on shared GPUs using NVIDIA MPS. Most-read items include a QLoRA fine-tune of a 27B model on a single 24 GB GPU and a comparison showing how much a coding harness shapes model results.

## Key takeaways
- Agents forget follow-ups because each call is stateless. Pick trimming (drop old turns) or summarization (compress them) based on how much earlier detail later turns need.
- Speculative decoding gave up to 1.7x faster JSON, code and tool-call generation, yet replayed agent steps ran 6% slower, because agent loops are dominated by prefill. Add a prompt cache before a draft model.
- NVIDIA MPS lets a self-hosted LLM share GPUs with training at a measurable cost: about 1.8x slower first tokens and 12.9% less training throughput.
- QLoRA plus gradient checkpointing and loss chunking can fit a 27B fine-tune into 24 GiB.
- The same model scored very differently in different agent harnesses. The harness is part of what you evaluate.

## Worth learning next
- Prompt/prefix caching in vLLM and provider APIs
- Conversation memory strategies for agents (sliding window, summaries, retrieval)
- GPU sharing options: MPS vs. MIG vs. time-slicing
