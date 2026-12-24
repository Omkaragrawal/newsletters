---
title: "5 Techniques to Optimize LLMs in Production"
source: "Daily Dose of Data Science"
date: 2026-07-23
topic: ai-engineering
tags: [llm-inference, gpu, kv-cache, vllm, speculative-decoding, checkpointing]
link: "https://blog.dailydoseofds.com/p/5-techniques-to-optimize-llms-in"
gmail_thread: "19f8f47ddb61c0bd"
---

## Summary

Explains why a faster GPU barely speeds up token generation: decoding is limited by memory bandwidth, not compute, because every token rereads the weights and KV cache. It then walks through five serving optimisations that cut data movement or idle time (flash attention, paged attention, continuous batching, speculative decoding, kernel fusion), and points out they assume one model owns the GPU, which wastes cards when a pipeline also runs small embedders and rerankers. A short opener covers CrewAI 1.14's automatic checkpointing for long agent flows.

## Key takeaways

- Decode is memory-bound: an A100 does about 300 TFLOPS of FP16 but moves only about 2 TB/s from HBM, so moving to an H100 with 3x the compute helps little; optimise bytes moved and GPU idle time.
- Flash attention tiles Q, K, V in on-chip SRAM and never writes the quadratic attention matrix to HBM; the output is identical.
- Paged attention stores the KV cache in small fixed blocks via a block table, like OS virtual memory; the vLLM paper measured 60-80% KV memory waste with contiguous per-request reservations, cut to under 4%.
- Continuous batching schedules after every decode step, so a finished request's slot is refilled immediately instead of waiting for the slowest request in the batch.
- Speculative decoding has a small draft model propose K tokens that the large model verifies in one pass; rejection sampling keeps the output distribution identical to the large model.
- vLLM pre-allocates nearly all GPU memory, so running each small model (embedder, reranker, extractor) in its own vLLM or TEI process strands GPUs; switching to small models only saves money if they share a card.
- Agent flows that checkpoint after each method can resume or fork from saved state instead of rerunning from zero and paying for the tokens again.

## Links

- [CrewAI](https://github.com/crewAIInc/crewAI) — Multi-agent framework; v1.14 adds checkpointing where each flow method becomes a recovery point, with one-line resume, forking with lineage, and a TUI to browse checkpoints. (not read: fetch limit)
- [Superlinked Inference Engine (SIE)](https://github.com/superlinked/sie) — Open-source engine that serves many small models behind one API with shared GPU memory and on-demand loading. (not read: fetch limit)
- [Why small models alone don't reduce inference costs](https://blog.dailydoseofds.com/p/why-small-models-alone-dont-reduce) — Full breakdown of the small-model serving problem, why vLLM's memory pre-allocation blocks GPU sharing, and how SIE handles it. (not read: fetch limit)

### Further reading from the issue

- [MCP crash course, part 1](https://www.dailydoseofds.com/model-context-protocol-crash-course-part-1/) — Start of a nine-part course on the Model Context Protocol. (not read: fetch limit)
- [AI agents crash course, part 1](https://www.dailydoseofds.com/ai-agents-crash-course-part-1-with-implementation/) — Start of a 14-part course on agentic systems. (not read: fetch limit)
- [RAG crash course, part 1](https://www.dailydoseofds.com/a-crash-course-on-building-rag-systems-part-1-with-implementations/) — Building, evaluating and scaling RAG apps. (not read: fetch limit)
- [Quantization](https://www.dailydoseofds.com/quantization-optimize-ml-models-to-run-them-on-tiny-hardware/) — Running large models on small hardware. (not read: fetch limit)
- [How to scale model training](https://www.dailydoseofds.com/how-to-scale-model-training/) — Practical guide to distributed ML training. (not read: fetch limit)
- [Model compression](https://www.dailydoseofds.com/model-compression-a-critical-step-towards-efficient-machine-learning/) — Six techniques to compress ML models. (not read: fetch limit)

## Packages and tools

- [vLLM](https://github.com/vllm-project/vllm) — LLM serving engine with paged attention and continuous batching; pre-allocates most GPU memory as a KV block pool. · area: ai-llm
- [TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM) — NVIDIA's LLM inference compiler that fuses kernels automatically. · area: ai-llm
- [torch.compile](https://pytorch.org/docs/stable/generated/torch.compile.html) — PyTorch compiler that fuses operations from the model graph. · area: ai-llm
- [Text Embeddings Inference (TEI)](https://github.com/huggingface/text-embeddings-inference) — Hugging Face server for embedding and reranker models. · area: ai-llm
- [SIE](https://github.com/superlinked/sie) — Superlinked's multi-model inference engine with shared GPU memory. · area: ai-llm
- [CrewAI](https://github.com/crewAIInc/crewAI) — Agent framework; v1.14 adds automatic flow checkpointing, resume and fork. · area: ai-llm

## Worth learning next

- Roofline thinking for LLM serving: compute arithmetic intensity of decode vs prefill and see why batching helps.
- How vLLM's block manager and scheduler work, and how to size `gpu_memory_utilization` when sharing a GPU.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/5-techniques-to-optimize-llms-in
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f8f47ddb61c0bd)
