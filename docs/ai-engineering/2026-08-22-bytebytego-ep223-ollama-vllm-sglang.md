---
title: "EP223: Ollama vs vLLM vs SGLang"
source: "ByteByteGo"
date: 2026-08-22
topic: ai-engineering
tags: [llm-serving, vllm, local-llms, agent-skills, kafka, git]
link: "https://blog.bytebytego.com/p/ep223-ollama-vs-vllm-vs-sglang"
gmail_thread: "1a02a1ec3d0aee5c"
---

## Summary

ByteByteGo's weekly system design refresher compares the three common engines for running open-weight models (Ollama, vLLM and SGLang) by how each one schedules requests and manages memory. It also explains how a keyed text watermark for LLM output could work, lists the twelve most-starred agent skill repos on GitHub, maps the core Git commands onto the four places code can sit, and contrasts Kafka (a log) with RabbitMQ (a broker). A Datadog container-cost sponsor slot is left out.

## Key takeaways

- Pick the inference engine by traffic shape: Ollama queues requests FIFO over pre-quantized GGUF models (local dev, laptops); vLLM uses continuous batching plus PagedAttention for the KV cache (many concurrent users, max GPU use); SGLang uses a prefix-aware scheduler and RadixAttention, a radix tree that reuses shared prompt prefixes (agents, tool loops, multi-turn chat, constrained JSON/regex output).
- A text watermark doesn't change the model; it restricts sampling. A keyed function of a secret key plus the last few tokens marks which candidate tokens are "allowed", and detection counts how often a text's tokens fall in the allowed set. The signal lives only where several tokens were plausible, so short or highly constrained text (like technical writing) is hard to classify.
- Kafka keeps messages by retention, consumers pull by offset and can replay, so many consumers read the same stream independently; RabbitMQ routes through exchanges to queues, pushes to consumers and deletes on ack, which suits task distribution. Using one as the other is the common mistake.
- Git trouble usually comes from not knowing where code sits: working directory, staging area, local repo, remote. `fetch` only downloads, `pull` is fetch plus merge, and `stash pop` restores and deletes the stash while `stash apply` keeps it.
- Popular agent skills cluster around a few needs: plan before coding (Superpowers), challenge the user's plan (Matt Pocock's skills), clean simple code, codebase-to-knowledge-graph navigation (graphify) and UI polish (impeccable).

## Links

- [EP223: Ollama vs vLLM vs SGLang](https://blog.bytebytego.com/p/ep223-ollama-vs-vllm-vs-sglang) — The issue itself, with one diagram per topic; it links no outside articles, only names the skill repos (linked under Packages and tools).

## Packages and tools

- [Ollama](https://github.com/ollama/ollama) — Local model runner with an OpenAI-compatible API, FIFO request queue and pre-quantized GGUF models · area: ai-llm
- [vLLM](https://github.com/vllm-project/vllm) — High-throughput LLM serving engine with continuous batching and PagedAttention · area: ai-llm
- [SGLang](https://github.com/sgl-project/sglang) — LLM serving engine with a prefix-aware scheduler and RadixAttention cache reuse, strong for agents and structured output · area: ai-llm
- [Superpowers](https://github.com/obra/superpowers) — Agent skill set that makes the coding agent plan before writing code · area: ai-llm
- [mattpocock/skills](https://github.com/mattpocock/skills) — Matt Pocock's agent skills that push back on the user's plan · area: ai-llm
- [anthropics/skills](https://github.com/anthropics/skills) — Anthropic's official agent skills, including making Word and PDF files · area: ai-llm
- [graphify](https://github.com/safishamsi/graphify) — Skill that turns a codebase into a knowledge graph for agent navigation · area: ai-llm
- [impeccable](https://github.com/pbakaus/impeccable) — Skill that improves an agent's UI polish · area: ai-llm
- [Apache Kafka](https://kafka.apache.org/) — Distributed log for event streaming with offset-based replay · area: messaging-queues
- [RabbitMQ](https://www.rabbitmq.com/) — Message broker with exchanges, bindings and acked queues · area: messaging-queues
- [Git](https://git-scm.com/) — Version control; the issue maps add/commit/push, fetch/merge/pull and stash · area: devops-infra

## Worth learning next

- How continuous batching and PagedAttention raise GPU utilisation, and when prefix caching (SGLang RadixAttention, vLLM prefix caching) pays off for agent workloads.
- A decision checklist for Kafka vs RabbitMQ (or SQS) in a Node.js backend: replay needs, consumer fan-out, ordering and retention.

## Source

- Issue on the web: https://blog.bytebytego.com/p/ep223-ollama-vs-vllm-vs-sglang
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a02a1ec3d0aee5c)
