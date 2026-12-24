---
title: "GLM-5.2: one point behind Opus, and free to download"
source: "newline"
date: 2026-07-09
topic: ai-engineering
tags: [open-weights, mixture-of-experts, benchmarks, self-hosting, llm-cost]
link: ""
gmail_thread: "19f436df8b8a9f80"
---

## Summary

A short newline email on Z.ai's GLM-5.2, an open-weight model that scored 74.4 on FrontierSWE, a benchmark for long, multi-step coding tasks, against 75.1 for Claude Opus 4.8 and 72.6 for GPT-5.5. It explains that the low per-task cost comes from a mixture-of-experts design rather than a weaker model, and that the MIT licence allows self-hosting and fine-tuning. The model speaks the OpenAI chat-completions protocol, so existing client code only needs a new base URL and model name. The second half of the email promotes newline's paid AI Engineering Lab (skipped here).

## Key takeaways

- On FrontierSWE, open-weight GLM-5.2 scored 74.4 at about $2.40 per task, against Claude Opus 4.8 at 75.1 and $10.40 and GPT-5.5 at 72.6 and $3.68: near-frontier long-task coding at roughly a quarter of Opus's cost.
- The economics come from mixture-of-experts: about 753B total parameters but only about 40B active per token, so you pay a small model's compute for a large model's capacity.
- An MIT licence means you can self-host, fine-tune on private data and run without regional locks, which matters for data residency and vendor risk.
- Because it exposes an OpenAI-compatible API, switching is a two-line change (base URL and model name), so keep LLM calls behind an OpenAI-style client to make model swaps cheap.
- Closed models still win many tasks; benchmark parity on one coding benchmark is a reason to evaluate on your own workload, not to switch blindly.

## Packages and tools

- [GLM-5.2 on Hugging Face](https://huggingface.co/zai-org) — Z.ai's MIT-licensed mixture-of-experts model (about 753B total, 40B active parameters), served with an OpenAI-compatible API. · area: ai-llm
- [openai](https://www.npmjs.com/package/openai) — OpenAI's client library; pointing its base URL at another provider is how the email suggests trying GLM-5.2. · area: ai-llm

## Worth learning next

- How mixture-of-experts routing works and what it means for serving memory versus compute.
- Build a small eval harness over your own backend tasks so model swaps (closed versus open weights) are decided on your data.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f436df8b8a9f80)
