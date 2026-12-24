---
title: "Comparing the Top Open-source OCR Solutions"
source: "Daily Dose of Data Science"
date: 2026-01-13
topic: ai-engineering
tags: [ocr, document-parsing, open-source, benchmarks]
link: "https://blog.dailydoseofds.com/p/comparing-the-top-open-source-ocr"
gmail_thread: "19bb4aa4050102f1"
---

## Summary

A short issue with a video comparing five open-source OCR / document-understanding models (DeepSeek OCR, Datalab Chandra, Qwen3-VL, Dots OCR and Granite Docling) on the same documents, plus a local app that runs all of them side by side. Chandra came out on top in their tests. The evaluation code and the Chandra repo are linked.

## Key takeaways

- In this comparison Datalab's Chandra won, handling text, tables and formulas across 40+ languages; all five candidates are open source and can run fully locally.
- For document pipelines (invoices, PDFs, statements) the newer vision-language OCR models output structured Markdown/HTML/JSON with layout kept, which removes much of the post-processing older OCR needed.
- Check licences before production use: Chandra's code is Apache 2.0 but its weights use a modified OpenRAIL-M licence limited to research, personal use and small startups.
- Run your own documents through a side-by-side harness before choosing; a public "winner" may not hold for your layouts.

## Links

- [Chandra OCR on GitHub](https://github.com/datalab-to/chandra) — Datalab's OCR model that turns images and PDFs into Markdown, HTML or JSON while keeping layout; strong on tables, forms with checkboxes, handwriting and math in 90+ languages; installs with `pip install chandra-ocr` and runs through vLLM or locally with Hugging Face.
- [Open-source OCR playground (Lightning AI)](https://lightning.ai/lightning-ai/environments/open-source-ocr-playground) — The evaluation code and app that runs all five OCR models in one place. (not read: failed)

## Packages and tools

- [Chandra](https://github.com/datalab-to/chandra) — Open-source layout-aware OCR model and CLI; the comparison's winner. · area: ai-llm
- [DeepSeek OCR](https://github.com/deepseek-ai/DeepSeek-OCR) — DeepSeek's vision-language OCR model, one of the five compared. · area: ai-llm
- [Qwen3-VL](https://github.com/QwenLM/Qwen3-VL) — Alibaba's vision-language model used here as an OCR baseline. · area: ai-llm
- [dots.ocr](https://github.com/rednote-hilab/dots.ocr) — Multilingual document-parsing model, one of the five compared. · area: ai-llm
- [Granite Docling](https://huggingface.co/ibm-granite/granite-docling-258M) — IBM's small document-conversion model, one of the five compared. · area: ai-llm
- [DeepEval](https://github.com/confident-ai/deepeval) — Pytest-like open-source framework for evaluating LLM apps with LLM-as-judge and other metrics; linked from the post page. · area: testing

## Worth learning next

- Build a small OCR-to-JSON step for PDF statements in a Node.js service by calling a locally served model over HTTP, and measure field-level accuracy.
- Serving vision-language models with vLLM.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/comparing-the-top-open-source-ocr
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bb4aa4050102f1)
