---
title: "Part 2: Making LLMs Useful: Fine-Tuning, Alignment, and Prompting"
source: "System Design A to Z"
date: 2026-12-18
topic: ml-fundamentals
tags: [fine-tuning, lora, qlora, instruction-tuning, rlhf]
link: "https://cracksystemdesign.substack.com/p/part-2-making-llms-useful-fine-tuning"
gmail_thread: "1a288d9abbe0553f"
---

## Summary

Part 2 of an LLM handbook series explains why a freshly pre-trained base model is not an assistant (asked "What is AI?" it may just continue with more questions) and the three layers that make it useful: fine-tuning, alignment and prompting. The part in the email covers full versus parameter-efficient fine-tuning, instruction tuning on instruction and response pairs, and how LoRA and QLoRA make fine-tuning cheap. The email stops as the alignment and RLHF section begins, so only that free part is covered.

## Key takeaways

- Fine-tune to change a model's behaviour or style; use retrieval to give it new knowledge.
- A base model continues text; instruction tuning on thousands of instruction and response pairs teaches it that a prompt is a request to answer.
- Full fine-tuning updates every parameter and needs many GPUs; parameter-efficient fine-tuning (PEFT) trains only a small fraction.
- LoRA freezes the weights W and learns two small matrices B and A whose product is added to W; with rank r around 8 or 16, well under 1% of parameters train, so a 7B model fits on one GPU.
- QLoRA also stores the frozen base model in 4-bit precision; its authors fine-tuned a 65B model on a single 48 GB GPU.

## Links

- [Part 2: Making LLMs Useful: Fine-Tuning, Alignment, and Prompting](https://cracksystemdesign.substack.com/p/part-2-making-llms-useful-fine-tuning) — The post itself (no outbound links in the email part); covers fine-tuning, instruction tuning and LoRA/QLoRA before the alignment and prompting sections.

## Worth learning next

- When to fine-tune versus use RAG for a backend feature: behaviour and format changes versus fresh knowledge.
- RLHF and DPO basics, the alignment step this part continues into.

## Source

- Issue on the web: https://cracksystemdesign.substack.com/p/part-2-making-llms-useful-fine-tuning
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a288d9abbe0553f)
