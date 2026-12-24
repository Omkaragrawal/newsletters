---
title: "Everything You Need to Know to Design GenAI Systems From Scratch"
source: "System Design One"
date: 2026-04-07
topic: ai-engineering
tags: [genai-system-design, llm-fundamentals, model-selection, mixture-of-experts, training-data]
link: "https://newsletter.systemdesign.one/p/generative-ai-system-design"
gmail_thread: "19d67f07bb4c85d9"
---

## Summary

Part 1 of Neo Kim's monthly "Generative AI Masterclass", written by Louis-François Bouchard of Towards AI. It argues that a product like ChatGPT, Perplexity or Copilot is a whole system around the model: model choice, data, multi-stage training, evaluation, safety and serving. The free part gives a glossary (tokens, embeddings, parameters, context windows, inference metrics, RAG versus fine-tuning, hallucination, transformers and MoE, latency targets), then the model landscape (autoregressive versus diffusion, output types, CLIP-style cross-modal embeddings, decoder/encoder/encoder-decoder/MoE variants, proprietary versus open-weight versus open-source, model routing and benchmark contamination) and the data layer. Later parts are for paid members.

## Key takeaways

- Autoregressive latency and cost scale with output length (a 500-token reply is about 500 generation steps; 1,000 tokens cost about 10x 100 tokens), so cap and shape outputs; diffusion image or video generation takes 10 to 60 seconds or minutes and 10 to 100x the compute of a chat reply, so serve it as queued batch jobs, not streams.
- Latency budgets drive architecture: autocomplete needs under about 300 ms, chat can pause before streaming (track time to first token and tokens per second), and image generation can take tens of seconds.
- Fine-tuning changes how a model responds (tone, format, escalation), not what it knows; use RAG for new or changing knowledge and as the main lever against hallucination, alongside evals.
- Route by difficulty: send simple, high-volume requests to small or open-weight models and hard reasoning to large models with reasoning modes, which cost more and respond slower.
- MoE gives more capability per unit of compute but needs memory for all experts (Mixtral 8x7B: 46.7B total, about 12.9B active per token).
- Benchmarks (MMLU, HumanEval, MBPP, Chatbot Arena, GPQA, ARC-AGI) narrow the field but suffer contamination; final model choice needs evals on your own data.
- Training data quality is model quality: deduplicate near-identical pages, strip PII and toxic content, fill gaps with validated synthetic data, and audit for bias before training; training data lives in HDFS or S3 and streams to GPUs, while inference only needs the weights loaded in GPU memory.

## Links

The issue's links (the guest author's pages, the masterclass sign-up, a sponsor's agent-orchestration repos, the author's book, academy and channel) were tracking redirects or promotions and are left out.

## Packages and tools

- [CLIP](https://github.com/openai/CLIP) — OpenAI's model that maps text and images into a shared embedding space, letting text guide image generation. · area: ai-llm
- [Mixtral 8x7B](https://mistral.ai/news/mixtral-of-experts) — Mistral's sparse mixture-of-experts model cited for its total versus active parameters. · area: ai-llm
- [Chatbot Arena](https://lmarena.ai/) — Crowd-sourced human preference leaderboard for comparing chat models. · area: ai-llm
- [Amazon S3](https://aws.amazon.com/s3/) — Object storage commonly used to hold and stream training datasets. · area: devops-infra
- [Apache Hadoop HDFS](https://hadoop.apache.org/) — Distributed file system for reading huge training sets in parallel. · area: databases-orms

## Worth learning next

- Model routing in a Node.js API: classify requests and send them to a cheap or a reasoning model, tracking cost and TTFT per route.
- Building a small task-specific eval set before picking a model, since public benchmarks can be contaminated.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/generative-ai-system-design
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d67f07bb4c85d9)
