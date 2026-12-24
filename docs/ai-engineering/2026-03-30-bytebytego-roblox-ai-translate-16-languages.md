---
title: "How Roblox Uses AI to Translate 16 Languages in 100 Milliseconds"
source: "ByteByteGo"
date: 2026-03-30
topic: ai-engineering
tags: [inference-serving, mixture-of-experts, knowledge-distillation, caching, batching, case-study]
link: "https://blog.bytebytego.com/p/how-roblox-uses-ai-to-translate-16"
gmail_thread: "19d3f63fb9448585"
---

## Summary

A case study of Roblox's real-time chat translation: one unified transformer with Mixture of Experts covers all 256 directions between 16 languages, serving 5,000+ chats per second at about 100 ms each. The model was distilled from about 1B to under 650M parameters and wrapped in a serving pipeline with a translation cache, dynamic batching and an embedding cache between encoder and decoder. Quality is measured with a reference-free quality estimation model, and rare language pairs are filled with iterative back-translation.

## Key takeaways

- Per-pair models grow quadratically (16 languages = 256 models; a 17th adds 32), while one MoE model routes each request to a few language-group experts, lets related languages help each other and auto-detects the source language.
- Distillation trains the student on the teacher's probability distributions, not just its answers; Roblox stacked it with quantization and model compilation to hit the latency budget.
- Most latency wins are outside the model: an exact-match translation cache, a dynamic batcher for GPU efficiency, and an embedding cache so one message going to three languages is encoded once and decoded three times.
- With no human references for 256 directions, a fine-tuned multilingual model scores accuracy, fluency and context consistency at word level with critical/major/minor severities.
- Iterative back-translation creates synthetic pairs for low-resource directions (French-Thai), but too much synthetic data degrades quality; platform slang ("obby") needs ongoing human translation.
- Owning a custom model means owning training, eval, serving and safety; most companies should use an off-the-shelf translation API.

## Links

- [Breaking Down Language Barriers with a Multilingual Translation Model (Roblox)](https://about.roblox.com/newsroom/2024/02/breaking-down-language-barriers-with-a-multilingual-translation-model) — Roblox's own write-up of the unified MoE translation model, distillation and serving setup that this article is based on. (not read: fetch limit)

## Worth learning next

- Dynamic batching and KV/embedding caching in inference servers, and how they trade latency for GPU throughput.
- Designing a cache key for "same input, many outputs" fan-out, a pattern that also applies to backend notification and rendering pipelines.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-roblox-uses-ai-to-translate-16
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d3f63fb9448585)
