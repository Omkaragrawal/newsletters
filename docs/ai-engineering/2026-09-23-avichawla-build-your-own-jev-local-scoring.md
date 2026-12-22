---
title: "Build your own Jev (100% local)"
source: "Daily Dose of Data Science"
date: 2026-09-23
topic: ai-engineering
tags: [classification, llm-routing, structured-outputs, sglang, local-llm]
link: "https://blog.dailydoseofds.com/p/build-your-own-jev-100-local"
gmail_thread: "1a0ca890e5a28da5"
---

## Summary

A hands-on reproduction of the inference pattern behind TypeSafe's Jev decision model using open models: instead of generating text or JSON, score the next-token logits of single-token labels (A, B, C) after a prompt that lists the allowed choices, and softmax over just those labels. It explains how this differs from structured output, walks through a five-step SGLang `/v1/score` implementation with Qwen2.5-0.5B, and compares latency with ordinary generation. It reproduces only the inference path, not Jev's training or calibration. A sponsored harness-router item at the top is left out.

## Key takeaways

- Structured output still decodes `{"team": "billing"}` token by token; fixed-answer scoring runs the prompt once and reads a distribution over answers the app already knows.
- End the prompt with "Label:" after listing `A = billing ...`, read the logits for the label tokens at the next position, ignore the rest of the vocabulary and apply a restricted softmax (logits 8.2, 5.5, 4.8 become about 0.91, 0.06, 0.03).
- Use single-token labels rather than the words themselves, because "technical support" spans several tokens and would need sequence scoring; verify each label is exactly one token with the model's tokenizer and chat template (leading spaces change token IDs).
- Keep the label mapping inside the scoring client so the public API deals only in semantic choices, and add an OTHER or ESCALATE option when the list may not be exhaustive, since restricted softmax always spreads 100% across the given options.
- A restricted-softmax probability is a share among choices, not accuracy: in the demo billing won with only 0.678, so a 0.70 policy would send the ticket to review; set thresholds (for example top over 0.80 and a 0.20 lead) from labelled data.
- Generate when the output content is unknown before inference; score when the output set is known and selection is enough.

## Links

- [Build your own Jev (100% local)](https://blog.dailydoseofds.com/p/build-your-own-jev-100-local) — The article itself with the full `decide.py` script and side-by-side latency demo (not read: from issue text).

## Packages and tools

- [SGLang](https://github.com/sgl-project/sglang) — Inference server whose `/v1/score` and `/tokenize` endpoints implement label scoring · area: ai-llm
- [Qwen2.5-0.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct) — Small open model used in the walkthrough · area: ai-llm
- [requests](https://pypi.org/project/requests/) — Python HTTP client used to call the SGLang endpoints · area: http-networking

## Worth learning next

- Compare label scoring with JSON-mode generation for a routing step in your own service on latency and accuracy.
- Measure calibration (predicted vs observed accuracy) on labelled tickets before setting automation thresholds.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/build-your-own-jev-100-local
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0ca890e5a28da5)
