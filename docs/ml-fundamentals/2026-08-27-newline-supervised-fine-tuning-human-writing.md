---
title: "Members-only Supervised fine-tuning session, open for 24 hours"
source: "newline (fullstack.io)"
date: 2026-08-27
topic: ml-fundamentals
tags: [fine-tuning, lora, evals, llm-training]
link: ""
gmail_thread: "1a0431c8c5ab26e1"
---

## Summary

A write-up of an AI Engineering Lab session (mostly promoting a 24-hour recording and the paid membership) on using supervised fine-tuning to make model writing sound less like generic AI text. The argument is that anti-slop prompts and big few-shot prompts drift as context grows and the model falls back to its average style, so the fix is to define "human-like" with measurable evals and teach that preference through labelled pairs. The session ran the pipeline on a small Gemma model with a LoRA adapter, on finance and wiki-style data.

## Key takeaways

- Turn taste into numbers before training: they scored writing on burstiness (variance in sentence length), a hedge-word score and numbers per 100 words, then used those same scores before and after fine-tuning.
- Balance lengths in the preference pairs so the model doesn't learn that longer means better.
- The demo was small: HC3-style preference data from Hugging Face, a LoRA adapter on a 1B-parameter Gemma model, 240 pairs and 60 training steps, with a held-out split to catch memorisation.
- SFT is the first step; preference methods like DPO or GRPO can be layered on after it when SFT alone stops improving the target.

## Worth learning next

- LoRA and parameter-efficient fine-tuning: what the adapter changes and when a small SFT job beats prompting.
- Writing style evals as code (sentence-length variance, hedge lists) that could run in a CI check for LLM output in a Node.js service.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0431c8c5ab26e1)
