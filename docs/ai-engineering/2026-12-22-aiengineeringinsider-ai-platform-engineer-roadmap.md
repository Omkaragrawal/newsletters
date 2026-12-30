---
title: "Cracking One of the Hottest Infrastructure Careers in Tech for 2027"
source: "AI Engineering Insider"
date: 2026-12-22
topic: ai-engineering
tags: [ai-infrastructure, llm-serving, kv-cache, interview-prep, career-growth, gpu]
link: "https://aiengineeringinsider.substack.com/p/cracking-one-of-the-hottest-infrastructure"
gmail_thread: "1a29c42ebf8a6c99"
---

## Summary

A roadmap for becoming an AI platform engineer, the people who build the shared layer (GPUs, serving fleet, LLM gateway, data, observability, controls) that product teams ship AI features on. It argues the role is growing because inference spend now exceeds training spend, and that backend, DevOps and SRE engineers are closer to it than they think, since the underlying skills are Kubernetes, distributed systems, observability and security. It gives eight phases, each with what interviews test and a portfolio build, and 50 reported interview questions with answer hints.

## Key takeaways

- Backend engineers are well placed: 2026 AI platform postings ask for inference engines, LLM gateways and agent runtimes instead of 2024's MLOps stack, but the core skills are the same (Kubernetes, distributed systems, observability, security), and most AI platform outages are a missing timeout, an unbounded queue, a drained pool or a retry storm.
- The job has five layers: compute (GPU clusters, quotas), serving (vLLM, SGLang, TensorRT-LLM, cost per token), data (retrieval, vector DBs, queues), control plane (gateway, agent runtime, policy) and operations (observability, evals, release safety, FinOps).
- Size serving from one formula: weight memory = parameters x bytes per parameter (8B in BF16 is 16 GB; 70B is 140 GB and won't fit one 80 GB GPU). KV cache = 2 x layers x KV heads x head dim x bytes x tokens.
- Prefill is compute-bound and sets time to first token; decode is memory-bandwidth-bound and sets inter-token latency. GPU utilization is the wrong autoscaling signal: scale on waiting requests and KV cache usage, and track TTFT and inter-token latency as LLM golden signals.
- Don't retry a read timeout to an LLM backend (you pay for the same generation twice); rate-limit by tokens with Redis token buckets (reserve max tokens up front, refund the difference); size with Little's law.
- For Kafka-based AI pipelines, design for at-least-once delivery with idempotent consumers, use a transactional outbox against dual writes, and scale model-calling workers on consumer lag, not CPU.
- A model canary differs from a web canary because a model can be fast, error-free and wrong; gate prompt and model changes with a golden set in CI and block if any critical category drops even when the average rises.
- Security: assume prompt injection succeeds and limit what it can do; isolate tenants at identity, data, cache, retrieval, compute and limit layers; filter RAG by ACLs inside the search, not after; a JWT that is only decoded is not authentication.
- Portfolio projects stand out with failure-path tests, a measured number (p95 TTFT, cost per million tokens) and a connected story across the projects.

## Links

- [aiengineeringinsider/ai-platform-engineering](https://github.com/aiengineeringinsider/ai-platform-engineering) — The newsletter's companion GitHub repo for the roadmap. (not read: from issue text)
- Ebook guide and preview — The newsletter's own paid guide for the roadmap. (not read: from issue text; redirect-only link)

## Packages and tools

- [vLLM](https://github.com/vllm-project/vllm) — LLM inference engine with paged KV cache. · area: ai-llm
- [SGLang](https://github.com/sgl-project/sglang) — LLM serving engine. · area: ai-llm
- [TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM) — NVIDIA's optimised inference library. · area: ai-llm
- [NVIDIA Triton Inference Server](https://github.com/triton-inference-server/server) — Multi-framework model server. · area: ai-llm
- [Hugging Face TGI](https://github.com/huggingface/text-generation-inference) — Text generation server, in maintenance mode since December 2025 per the post. · area: ai-llm
- [KServe](https://kserve.github.io/website/) — Kubernetes model serving. · area: devops-infra
- [LiteLLM](https://github.com/BerriAI/litellm) — LLM gateway and proxy for routing, fallback and budgets. · area: ai-llm
- [MLflow](https://mlflow.org/) — Experiment tracking and model registry. · area: ai-llm
- [Langfuse](https://langfuse.com/) — LLM tracing and evaluation. · area: observability
- [Ragas](https://github.com/explodinggradients/ragas) — RAG evaluation library. · area: ai-llm
- [DeepEval](https://github.com/confident-ai/deepeval) — LLM evaluation framework. · area: testing
- [OpenTelemetry](https://opentelemetry.io/) — Tracing and metrics standard. · area: observability
- [Prometheus](https://prometheus.io/) — Metrics store; keep label sets small. · area: observability
- [Grafana](https://grafana.com/) — Dashboards. · area: observability
- [NVIDIA DCGM Exporter](https://github.com/NVIDIA/dcgm-exporter) — GPU metrics for Prometheus in Kubernetes. · area: observability
- [NVIDIA GPU Operator](https://github.com/NVIDIA/gpu-operator) — Installs GPU drivers, device plugin and DCGM exporter on Kubernetes. · area: devops-infra
- [Kueue](https://kueue.sigs.k8s.io/) — Kubernetes job queueing with gang admission. · area: devops-infra
- [Karpenter](https://karpenter.sh/) — Kubernetes node autoscaler. · area: devops-infra
- [Terraform](https://www.terraform.io/) — Infrastructure as code; reconcile drift per resource. · area: devops-infra
- [OpenTofu](https://opentofu.org/) — Open-source Terraform fork. · area: devops-infra
- [Apache Kafka](https://kafka.apache.org/) — Event streaming for async AI processing with dead-letter topics. · area: messaging-queues
- [FastAPI](https://fastapi.tiangolo.com/) — Python API framework for the inference API build. · area: web-frameworks

## Worth learning next

- Build the multi-model gateway project in Node.js: routing, fallback, per-team token budgets and usage attribution.
- Kafka worker that calls an LLM idempotently, with retries, a dead-letter topic and lag-based autoscaling on Kubernetes.

## Source

- Issue on the web: https://aiengineeringinsider.substack.com/p/cracking-one-of-the-hottest-infrastructure
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a29c42ebf8a6c99)
