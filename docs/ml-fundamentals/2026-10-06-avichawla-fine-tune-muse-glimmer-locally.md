---
title: "Fine-tune Meta AI's Muse Glimmer 100% locally"
source: "Daily Dose of Data Science"
date: 2026-10-06
topic: ml-fundamentals
tags: [fine-tuning, lora, unsloth, vision-language-models, kv-cache]
link: "https://blog.dailydoseofds.com/p/fine-tune-meta-ais-muse-glimmer-100"
gmail_thread: "1a10e27904043341"
---

## Summary

A step-by-step guide to fine-tuning Muse Glimmer, Meta Superintelligence Labs' first open model (a 30B dense vision-language model under Apache 2.0), to turn images of equations into one-line LaTeX. It explains what keeps the model's memory small, its ATEM chat format and reasoning dial, then walks through Unsloth 4-bit loading, LoRA adapters, dataset formatting, a baseline, response-only training, evaluation and saving the adapter.

## Key takeaways

- The KV cache, not the weights, is the long-context memory problem. Glimmer repeats three 2,048-token sliding-window layers per global layer and shares 2 KV heads across 32 query heads, for roughly 60x less KV memory than a naive design, making a 131K context usable on owned hardware.
- Fine-tuning fixes the "output contract": the base model read the formula's layout but wrapped it in display math, answered twice, added commentary and used compact LaTeX, which fails an exact-match check even when it renders the same.
- Use the model's own chat template (ATEM, `<|start|>{role}<|message|>...<|eot|>`), not hand-written ChatML; it has a private `self` reasoning channel and a `reasoning_strength` setting (high by default). Appending `to=user<|message|>` to the prompt skips reasoning for pure transcription.
- Reasoning tokens count against `max_new_tokens`; if a run hits the limit mid-thought it returns an empty answer.
- Memory plan: BF16 weights are about 56 GB; QLoRA fits in 24 GB while 16-bit LoRA needs more than 40 GB. The frozen input embedding can be offloaded to CPU because it is a lookup; the output head stays on GPU.
- LoRA with r=16 on vision and language layers trains 131M parameters (0.44%). Mask everything but the assistant answer (`train_on_responses_only`) and check the masked labels on a batch before spending GPU time.
- After 30 steps the format matched exactly but one symbol was still wrong; in math OCR a single wrong symbol invalidates the result, so a full epoch is the next step. The saved adapter is a few hundred MB instead of 56 GB.

## Packages and tools

- [Unsloth](https://github.com/unslothai/unsloth) — Library for fast, memory-efficient LoRA/QLoRA fine-tuning, used for 4-bit loading and training · area: ai-llm
- [TRL](https://github.com/huggingface/trl) — Hugging Face library providing `SFTTrainer` for supervised fine-tuning · area: ai-llm
- [Hugging Face Datasets](https://github.com/huggingface/datasets) — Loads the `unsloth/LaTeX_OCR` dataset of 68,686 image and LaTeX pairs · area: ai-llm
- [Streamlit](https://streamlit.io/) — Python UI framework used for a small upload-and-convert demo · area: frontend-ui

## Worth learning next

- Grouped-query attention and sliding-window attention, and how they shrink the KV cache
- When to fine-tune versus prompt or constrain output (structured output, grammars)

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/fine-tune-meta-ais-muse-glimmer-100
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a10e27904043341)
