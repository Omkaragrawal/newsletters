---
title: "Fine Tuning: A Deep Dive"
source: "System Design One (Neo Kim)"
date: 2026-08-24
topic: ai-engineering
tags: [fine-tuning, lora, rag, llm-training, structured-output]
link: "https://newsletter.systemdesign.one/p/llm-fine-tuning-guide-with-lora-and-qlora"
gmail_thread: "1a034961a4dcdf03"
---

## Summary

A guest post by AI engineer Dimple Sharma on when and how to fine-tune an LLM; the email is the free part of a paid issue and stops before the LoRA/QLoRA, training-method and production sections. What it does cover is a clear decision framework: what fine-tuning changes (behaviour, format, tone) and what it doesn't reliably add (new facts), how it compares with prompting, RAG and agents, red and green flags for committing to it, the cost trade-off, and the foundations to know first (pretraining vs continued pretraining vs fine-tuning, base vs chat models, chat templates). The Unblocked webinar slot is left out.

## Key takeaways

- Fine-tuning teaches behaviour, not knowledge: it reliably sets tone, persona, output format and domain reasoning style, but pushing new facts through it tends to cause hallucination (the Superficial Alignment Hypothesis: pretraining builds knowledge, fine-tuning shapes how it comes out). For knowledge gaps use RAG.
- Pick the tool by what is broken: prompts give instructions, RAG supplies knowledge, agents enable action, fine-tuning changes the model's defaults. Only fine-tuning moves weights; start with the cheapest option and combine them in production.
- Red flags (don't fine-tune yet): prompting still works, data changes often, you lack representative examples, requirements keep moving, or you need instant rollback.
- Green flags: structured output keeps breaking on edge cases, you need a persona held at scale, inference on a frontier API costs too much and a small model on a narrow task would do, the task is bounded (classification, extraction), or data can't leave your infrastructure.
- It costs more to build and less to run; it pays off with high steady volume, replacing an expensive API, or data residency, and every training cycle needs a safety evaluation because task fine-tuning can erase built-in safety behaviour.
- Start from a base model for full control or a chat model to keep instruction following, and always use that model family's chat template (Llama 3, Mistral and Gemma differ), or quality silently degrades.

## Links

- [Fine Tuning: A Deep Dive](https://newsletter.systemdesign.one/p/llm-fine-tuning-guide-with-lora-and-qlora) — The full guide; the email ends before LoRA, QLoRA, SFT/RLHF/DPO/ORPO/KTO/GRPO, failure modes and the production pipeline (paid part). (not read: paywall)

## Packages and tools

- [PEFT](https://github.com/huggingface/peft) — Hugging Face library for parameter-efficient fine-tuning such as LoRA and QLoRA · area: ai-llm

## Worth learning next

- LoRA and QLoRA: why updating a small low-rank slice of weights is enough, and the memory savings from 4-bit base weights.
- A decision checklist for a backend team: prompt plus schema validation first, RAG for knowledge, fine-tune a small model only for narrow, high-volume tasks.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/llm-fine-tuning-guide-with-lora-and-qlora
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a034961a4dcdf03)
