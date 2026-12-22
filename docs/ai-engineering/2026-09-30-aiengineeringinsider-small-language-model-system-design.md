---
title: "Small Language Model System Design & Roadmap"
source: "AI Engineering Insider"
date: 2026-09-30
topic: ai-engineering
tags: [small-language-models, system-design-interview, quantization, on-device, distillation]
link: "https://aiengineeringinsider.substack.com/p/small-language-model-system-design"
gmail_thread: "1a0f1988ed8eace2"
---

## Summary

Promotes a book chapter on small language model (100M-7B) system design and outlines how to answer such interview questions: clarify requirements, estimate scale (traffic, tokens, memory, compute), propose data/model/serving layers, deep-dive on the components that decide success, discuss trade-offs, and recommend improvements. It lists twenty common prompts, from deciding when a small model is good enough to distillation, compression, serving many fine-tunes on one GPU pool, quantization choices, on-device vs cloud routing and guardrail models. Most of the content is for paid subscribers (free preview only).

## Key takeaways

- Treat "should we use a small model?" as a systems question with explicit targets for quality, latency, cost, privacy and reliability, and say what you gave up.
- With small models you choose size, architecture, distillation, bit-width, serving engine and device, each with measurable cost.
- Suggested 45-minute split: ~5 min clarify, ~5 estimate, ~10 architecture, ~15 deep dive, ~5 trade-offs, ~5 improvements.
- Typical design prompts worth practising: serving hundreds of LoRA-style fine-tunes on shared GPUs, fitting a 3B model with long context on an 8 GB phone, hybrid on-device/cloud routing, and speculative decoding with a small draft model.

## Links

- [Small Language Model System Design & Roadmap](https://aiengineeringinsider.substack.com/p/small-language-model-system-design) — the post itself; book and repo links were tracking redirects that could not be resolved.

## Worth learning next

- Multi-LoRA serving and adapter hot-swapping.
- Speculative decoding with a small draft model.

## Source

- Issue on the web: https://aiengineeringinsider.substack.com/p/small-language-model-system-design
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0f1988ed8eace2)
