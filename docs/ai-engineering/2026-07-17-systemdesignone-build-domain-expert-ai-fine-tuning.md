---
title: "How to Build a Domain Expert AI"
source: "System Design One"
date: 2026-07-17
topic: ai-engineering
tags: [fine-tuning, lora, rag, llm-cost, domain-models]
link: "https://newsletter.systemdesign.one/p/fine-tuning-ai-models"
gmail_thread: "19f6fc0532c31eb0"
---

## Summary

Part 4 of a Generative AI masterclass, written by Louis-François Bouchard: when and how to fine-tune a model so it writes and reasons like a domain specialist (clinical notes, legal drafting). It lists the five reasons to fine-tune over prompting or RAG, the system to build (base model, instruction dataset, training pipeline, served endpoint plus retrieval), how to pick a base model, the three training regimes, and how LoRA makes it affordable. The free email stops at QLoRA; data quality, the decision framework, DPO/merging/distillation and the hands-on SOAP-note comparison are for paid members.

## Key takeaways

- Fine-tune for behaviour, retrieve for knowledge: patterns repeated across thousands of examples stick, a fact seen once or twice does not.
- Fine-tune only when one of five reasons holds: domain reasoning and vocabulary, consistent house style, latency (a fine-tuned 7B model can hit under 300 ms time-to-first-token on one GPU), cost above a few hundred thousand queries a month, or data that can't leave your VPC.
- Pick the smallest base model that already knows the domain: run a 20-question probe, and if it can't get about half right, fine-tuning won't fix it. Start at 7B-8B.
- Order of work: SFT first (1,000 to 50,000 pairs), ship, then preference tuning (DPO, 500 to 5,000 pairs) for refusals and tone; continued pretraining only if the base model barely knows the vocabulary.
- Full fine-tuning a 7B model needs 60-80 GB of GPU memory; LoRA trains under 1% of parameters (rank 8 or 16), recovers 90-95% of quality and runs on one 16 GB GPU for about $10, but has a capacity ceiling on big domain shifts.
- Production gates: general capability regression under 5% (MMLU-Pro or MT-Bench) and inference at least 50% cheaper than the foundation-model baseline; lock dataset, seeds and model card for reproducibility.

## Links

- [Generative AI system design (part 1)](https://newsletter.systemdesign.one/p/generative-ai-system-design) — Earlier part of the series that introduces SFT; see the note [Design GenAI systems from scratch](../ai-engineering/2026-04-07-systemdesignone-design-genai-systems-from-scratch.md). (not read: fetch limit)
- [AI-based knowledge management system (part 3)](https://newsletter.systemdesign.one/p/ai-based-knowledge-management-system) — The retrieval layer this part pairs with the fine-tuned model; see the note [Design a knowledge Q&A system](../ai-engineering/2026-06-04-systemdesignone-design-knowledge-qa-system.md). (not read: fetch limit)

## Packages and tools

- [vLLM](https://github.com/vllm-project/vllm) — Inference server used to serve the base model with LoRA adapters. · area: ai-llm
- [OpenAI fine-tuning API](https://platform.openai.com/docs/guides/fine-tuning) — Hosted alternative path; supports GPT-4.1 and GPT-4.1-mini for SFT at the time of writing. · area: ai-llm

## Worth learning next

- Run a LoRA SFT on a 7B open model (Qwen or Llama) for one narrow format task and serve it with vLLM; compare cost and latency against an API model plus RAG.
- How DPO differs from SFT and when preference data is worth collecting.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/fine-tuning-ai-models
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f6fc0532c31eb0)
