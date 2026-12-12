---
title: "A Model Decision Is Only as Safe as the System That Executes It"
source: "Daily Dose of Data Science"
date: 2026-10-14
topic: ai-engineering
tags: [ai-agents, guardrails, code-review, speculative-decoding, kv-cache, gpu]
link: "https://blog.dailydoseofds.com/p/a-model-decision-is-only-as-safe"
gmail_thread: "1a13766d849e3ff2"
---

## Summary

The main piece (sponsored by an AI code review tool) builds an incident-response agent where a model picks from a fixed set of actions and returns a probability for each, and a policy layer decides whether the chosen action may run. The generated code passed all 46 tests, yet review found that when the chosen action was missing from the probability map, the code used the highest probability of any option as its confidence, which could let a low-confidence "page the team" through the gate. Review also found a stored XSS path from the API through shared state to the dashboard, missing authorization, an unrestricted model URL, and a fixture mode that could fall through to live calls. Two shorter sections explain why local decoding on a laptop is capped by memory bandwidth and how speculative decoding beats it, and list the four parts of GPU memory used during LLM inference.

## Key takeaways

- Keep model judgment and execution separate: a policy gate should decide whether a proposed action becomes a tool call, using thresholds (e.g. act, gather more evidence, or hand to a human).
- Never "repair" a missing confidence value with another option's score; treat malformed model output as zero confidence or route it to human review.
- Tests built from well-formed fixtures will not catch bugs in how the system handles unexpected model responses; test the contract, including missing fields.
- Safety properties that span several files need review along the runtime data flow, not file by file.
- Untrusted text that enters via an API and is later rendered in a dashboard is a stored XSS risk; encode on output and add ownership checks to every endpoint.
- Single-token decoding is bounded by memory bandwidth divided by model size; speculative decoding verifies several drafted tokens per pass to get past that ceiling.
- GPU memory for serving = weights + KV cache (grows with context and concurrency) + peak activations/workspace + runtime overhead, so a model that loads can still run out of memory under load.

## Links

### Faster local inference than llama.cpp

- [uzu](https://github.com/trymirai/uzu) — Mirai's high-performance inference engine for running models locally inside apps, written in Rust with Swift, Python and TypeScript bindings. It targets low latency, private on-device data and no per-call cost, using Metal and unified memory on Apple hardware.

## Packages and tools

- [uzu](https://github.com/trymirai/uzu) — Open-source on-device inference engine from Mirai; tree-based speculative decoding tuned for Apple Silicon reached 92.1 tokens/s on Qwen3.5 9B on a base M5 MacBook Pro, about 7.5 tokens per full-model pass · area: ai-llm
- [llama.cpp](https://github.com/ggml-org/llama.cpp) — C/C++ local LLM inference engine; 22.0 tokens/s in the same run, close to the memory-bandwidth ceiling of about 29 tokens/s · area: ai-llm
- [MLX](https://github.com/ml-explore/mlx) — Apple's array framework for machine learning on Apple Silicon; 25.1 tokens/s in the comparison · area: ai-llm
- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's coding agent, used to generate the 30-file incident-response agent that was then reviewed · area: ai-llm
- [CodeRabbit](https://www.coderabbit.ai/) — AI code review service (the issue's sponsor); its Change Stack grouped the PR into layers and its review found the confidence fallback bug and a stored XSS path · area: ai-llm
- [Vercel AI Gateway](https://vercel.com/ai-gateway) — Vercel's hosted gateway to many models, where the newsletter's Jev model launched · area: ai-llm

## Worth learning next

- Build a small Node.js agent loop with a schema-validated model response and an explicit policy gate before any tool call, plus tests for malformed responses.
- Learn the KV cache sizing formula and how grouped-query attention reduces it, to estimate GPU needs before deploying a model on Kubernetes.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/a-model-decision-is-only-as-safe
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a13766d849e3ff2)
