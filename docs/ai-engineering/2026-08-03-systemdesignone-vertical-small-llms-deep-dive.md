---
title: "Vertical Small LLMs: A Deep Dive"
source: "The System Design Newsletter (Neo Kim)"
date: 2026-08-03
topic: ai-engineering
tags: [small-language-models, fine-tuning, model-routing, llm-cost, vertical-ai]
link: "https://newsletter.systemdesign.one/p/fine-tuning-small-language-models"
gmail_thread: "19fc72c2ca9754d6"
---

## Summary

Issue #166, with guest author Kukeshajanth Kodeswaran, argues that for narrow,
repetitive decisions (ticket routing, contract field extraction) a fine-tuned
small model of 1 to 8B parameters can beat frontier models while costing far
less. It explains why companies build them (cost, latency, data privacy), the
toolbox (RAG, LoRA fine-tuning, distillation, quantization), where small models
fall short, and how production systems combine small and frontier models
through routing, speculative decoding and on-device inference. The free part
stops before the hands-on benchmark and the decision framework.

## Key takeaways

- A LoRA fine-tuned 3B model (SmolLM3), trained on one desk GPU in 74 minutes, scored 81.7% on a legal-labelling task against 77% for Claude Sonnet 4.6 and 76.7% for GPT-5.5: a specialist wins on one narrow job, not on reasoning.
- Small models pay off for high-volume, repeated decisions: self-hosted or cheap hosted inference can cut cost 25 to 60 times, local serving turned multi-second responses into sub-second ones, and data never leaves your network.
- Typical stack: small base model + RAG for fresh facts + LoRA for the task + quantization (a 7B model drops from about 14 GB at 16-bit to about 4.5 GB at 4-bit) + escalation to a frontier model for hard requests.
- Route by confidence: send everything to the small model first and forward low-confidence requests; open-source routers reach about 95% of frontier quality at roughly 85% lower cost. Speculative decoding (small drafts, big model verifies) gives about 3 to 4 times faster output.
- Pitfalls: small models collapse on open-ended work (about 20-36% on real coding benchmarks versus 80-88% for frontier), domain tools still hallucinate (legal research tools 17-33%), fine-tuning can erode general skills and safety behaviour, and public benchmarks can be contaminated, so always test on a held-out set from your own data.

## Packages and tools

- [Groq](https://groq.com/) — Low-cost, fast hosted inference for open models, cited as a cheap alternative to self-hosting. · area: ai-llm
- [Apple Intelligence](https://www.apple.com/apple-intelligence/) — Runs a roughly 3B on-device model for everyday tasks and sends harder requests to larger cloud models. · area: ai-llm
- [SmolLM3](https://huggingface.co/HuggingFaceTB/SmolLM3-3B) — Hugging Face's 3B open model, used as the fine-tuning base in the benchmark. · area: ai-llm
- [LoRA](https://github.com/microsoft/LoRA) — Low-Rank Adaptation: trains a small set of added weights instead of the full model, so fine-tuning fits on one GPU. · area: ai-llm

## Worth learning next

- Building a confidence-based router in a Node.js service that tries a small model first and escalates to a frontier API.
- LoRA fine-tuning and 4-bit quantization of a small open model for a classification task (for example routing webhook events or support tickets).
- Building a held-out evaluation set from production data before swapping models.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/fine-tuning-small-language-models
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19fc72c2ca9754d6)
