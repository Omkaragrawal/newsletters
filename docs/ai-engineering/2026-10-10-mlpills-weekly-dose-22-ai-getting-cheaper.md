---
title: "Weekly Dose #22 - AI Is Getting Cheaper. Your Model Choices Just Got More Interesting."
source: "Machine Learning Pills"
date: 2026-10-10
topic: ai-engineering
tags: [ai-news, llm-cost, decision-models, inference-security]
link: "https://mlpills.substack.com/p/weekly-dose-22-ai-is-getting-cheaper"
gmail_thread: "1a126a8ec3085f0d"
---

## Summary

A builder-focused roundup of 4-10 October 2026: Claude Haiku 5.5's low pricing, Mistral Large 4's API preview, Liquid AI's open-weight d1 decision models, Google open-sourcing its ML Drift edge GPU engine, and a critical RCE in LMCache. The editorial take is that model selection is now a per-step decision in a workflow. The HN signals section is for paid subscribers.

## Key takeaways

- Claude Haiku 5.5 (7 Oct): $0.10/$0.50 per million input/output tokens up to 100K-token prompts ($0.50/$2.50 above), adjustable effort, and Sonnet 5.5 cache reads halved; the same text tokenises to about 30% more tokens than Haiku 4.5 and thinking/sampling/prefill changed, so migration is more than a name swap.
- Mistral Large 4 preview (6 Oct): 1.05T total / 52B active parameters, 1M-token context, multimodal with function calling and structured output; weights promised later in the month, with an EU deployment operated end to end.
- Liquid AI d1-3B and d1-omni-600M: open-weight decision models that return answer probabilities in one forward pass without generating tokens (about 8 ms per question on an RTX 4090), suited to routing and intent detection.
- Google ML Drift (Apache 2.0): the GPU engine inside LiteRT across OpenGL ES, OpenCL, Metal and WebGPU; up to 40% lower frame latency for YouTube Shorts effects (workload-specific).
- LMCache CVE-2026-105192 (CVSS 9.8): multiprocess mode passes untrusted messages to Python pickle, enabling unauthenticated RCE when the port is network-reachable; affects 0.3.9 onward with no fix at disclosure. Audit versions, modes and bind addresses.
- Track cost per successful outcome (including retries and fallbacks) and pick model, runtime and deployment per pipeline step.

## Links

- [Weekly Dose #22](https://mlpills.substack.com/p/weekly-dose-22-ai-is-getting-cheaper) — The post itself; the email has no outbound content links.

## Packages and tools

- [LMCache](https://github.com/LMCache/LMCache) — KV-cache layer for LLM serving; multiprocess mode has a critical pickle-based RCE (CVE-2026-105192). · area: ai-llm
- [LiteRT](https://ai.google.dev/edge/litert) — Google's on-device inference runtime whose GPU engine, ML Drift, is now open source. · area: ai-llm
- [vLLM](https://github.com/vllm-project/vllm) — In-process vLLM use of LMCache does not open the vulnerable port. · area: ai-llm

## Worth learning next

- Why unpickling (or `eval`-style deserialization) of network input is RCE, and the Node.js equivalents to avoid.
- Per-step model selection and cost tracking in an LLM pipeline.

## Source

- Issue on the web: https://mlpills.substack.com/p/weekly-dose-22-ai-is-getting-cheaper
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a126a8ec3085f0d)
