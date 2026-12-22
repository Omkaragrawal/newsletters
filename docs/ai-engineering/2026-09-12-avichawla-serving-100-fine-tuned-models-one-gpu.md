---
title: "The Architecture for Serving 100 Fine-Tuned Models on One GPU"
source: "Daily Dose of Data Science"
date: 2026-09-12
topic: ai-engineering
tags: [lora, inference-serving, vllm, serverless, cold-start]
link: "https://blog.dailydoseofds.com/p/the-architecture-for-serving-100"
gmail_thread: "1a0925cbdcf2aff9"
---

## Summary

A partner piece (Runpod) comparing four ways to serve many LoRA fine-tunes of one base model: merged models with one endpoint each, unmerged adapters registered at startup, adapters loaded on demand at request time, and a hosted per-tenant API. It trains three small adapters (extraction, SQL, routing) on Qwen2.5-1.5B with TRL/PEFT, serves them from one vLLM serverless endpoint and from three separate endpoints, and measures cold starts, worker counts and billed time.

## Key takeaways

- Merging multiplies memory: 100 variants of a 7B model take about 1.5 TB as merged copies (15.2 GB each) but about 19.3 GB as one base plus ~40 MB rank-8 adapters, leaving most of an 80 GB GPU for KV cache.
- The bigger production win is worker reuse: one shared endpoint keeps a single warm pool that any variant can use, while per-variant endpoints each pay their own cold starts and idle time, and an idle worker for one model can't serve another.
- Register adapters at startup for a small, stable catalogue; load them at request time when you have hundreds that change often, accepting a slower first request per adapter. Merge only when variants need different bases, GPUs or full isolation.
- In vLLM, enable LoRA with a max adapter count and rank, register named modules, and pick the adapter per request through the OpenAI-compatible `model` field; warm latency showed no visible switching penalty.
- Measure serverless latency as two numbers: queue/startup delay and execution time. Their unoptimized cold start waited 214 to 409 s (median 245 s) for a 0.56 s inference, because every boot pulled the image and downloaded weights; baking or caching weights and fast-boot features cut such delays a lot (Runpod's example: 324 s to 91 s).
- Under the same 1 request/s stream, three separate endpoints spent most of the run cold-starting and completed far fewer requests; low billed time there just meant less work done.
- Estimate cost as GPU rate x (execution + startup + idle hours); startup and idle are paid per endpoint, so they multiply with the number of endpoints, especially for bursty traffic.

## Links

- [The Architecture for Serving 100 Fine-Tuned Models on One GPU](https://blog.dailydoseofds.com/p/the-architecture-for-serving-100) — The issue itself; links to Runpod and its cold-start post are partner redirects and are left out.

## Packages and tools

- [vLLM](https://github.com/vllm-project/vllm) — Serving engine that applies the requested LoRA adapter on a shared base model (`ENABLE_LORA`, `MAX_LORAS`, `LORA_MODULES`) · area: ai-llm
- [PEFT](https://github.com/huggingface/peft) — Hugging Face library for creating LoRA adapters (`LoraConfig`) · area: ai-llm
- [TRL](https://github.com/huggingface/trl) — `SFTTrainer`/`SFTConfig` for supervised fine-tuning on prompt/completion JSONL · area: ai-llm
- [Runpod](https://www.runpod.io) — GPU cloud with Pods for training and scale-to-zero Serverless workers (`runpodctl`) (partner) · area: devops-infra
- [openai](https://www.npmjs.com/package/openai) — OpenAI SDK used against the vLLM endpoint's OpenAI-compatible API (Python client in the demo) · area: ai-llm

## Worth learning next

- Multi-tenant LoRA serving for per-customer fine-tunes behind one API.
- Cold-start reduction for GPU containers: caching weights on volumes and slimming images.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/the-architecture-for-serving-100
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0925cbdcf2aff9)
