---
title: "Fine-tuning Gemma 3 270M Locally"
source: "Daily Dose of Data Science"
date: 2026-02-17
topic: ml-fundamentals
tags: [fine-tuning, lora, small-language-models, unsloth, local-llms]
link: "https://blog.dailydoseofds.com/p/fine-tuning-gemma-3-270m-locally-523"
gmail_thread: "19c691489a572636"
---

## Summary

A short hands-on walkthrough for fine-tuning Google's Gemma 3 270M, a tiny model that runs locally in about 0.5 GB of RAM, to predict a missing chess move. It loads the model and tokenizer with Unsloth, attaches LoRA adapters, formats the ChessInstruct dataset from Hugging Face as conversations, trains with a standard trainer config, and compares outputs before and after: the tuned model names the exact missing move instead of inventing random ones.

## Key takeaways

- Very small models (270M parameters, ~0.5 GB RAM) are cheap enough to fine-tune and serve on a laptop, and become useful once specialised on one narrow task.
- LoRA keeps fine-tuning light: you choose the rank `r` and the `target_modules` (which layers get adapters) instead of updating all weights.
- Convert the dataset into the model's chat format before training (Unsloth's `standardize_data_formats` does this); a mismatched format is a common cause of poor results.
- Check that training loss falls steadily, then judge the model on before/after prompts for the actual task, not loss alone.

## Links

- [ChessInstruct dataset](https://huggingface.co/datasets/Thytu/ChessInstruct) — Hugging Face dataset of chess games with one move missing plus the result, used as the fine-tuning task. (not read: fetch limit)

## Packages and tools

- [Unsloth](https://github.com/unslothai/unsloth) — Library for fast, memory-efficient LLM fine-tuning with LoRA/PEFT helpers. · area: ai-llm
- [Hugging Face Transformers](https://github.com/huggingface/transformers) — Runs the fine-tuned model locally. · area: ai-llm
- [Gemma 3 270M](https://huggingface.co/google/gemma-3-270m) — Google's smallest Gemma 3 model, built for efficient on-device use. · area: ai-llm

## Worth learning next

- When a small fine-tuned model beats prompting a large one (cost, latency, privacy) for a narrow backend task such as classification or extraction.
- How LoRA rank and target modules trade quality against memory.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/fine-tuning-gemma-3-270m-locally-523
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c691489a572636)
