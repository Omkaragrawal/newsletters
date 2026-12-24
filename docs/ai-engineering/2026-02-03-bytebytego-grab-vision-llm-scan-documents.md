---
title: "How Grab Built a Vision LLM to Scan Images"
source: "ByteByteGo"
date: 2026-02-03
topic: ai-engineering
tags: [case-study, ocr, fine-tuning, lora, multimodal, small-models]
link: "https://blog.bytebytego.com/p/how-grab-built-a-vision-llm-to-scan"
gmail_thread: "19c245af4621b45a"
---

## Summary

Grab needed to pull structured fields out of ID cards, licences and vehicle papers in many Southeast Asian languages for eKYC. Traditional OCR could not cope with the template variety, proprietary LLMs were weak on regional languages, hallucinated and had unstable latency, and off-the-shelf open Vision LLMs were not accurate enough. The team picked Qwen2-VL 2B as a base, tried LoRA, moved to full fine-tuning, and finally assembled a roughly 1B-parameter model from Qwen2-VL's vision encoder and Qwen2.5 0.5B's language decoder, trained in four stages. The 1B model stays within about 3 points of the 2B model's accuracy while cutting latency by about half.

## Key takeaways

- LoRA was enough for Latin-script Indonesian documents but failed on Thai and Vietnamese: the language decoder knew those languages, but the vision encoder had never seen their glyphs, so full-parameter fine-tuning (vision first, then the whole model) was needed.
- Full fine-tuning lifted accuracy over baseline by 70 points for Thai, 40 for Vietnamese, 15 for Indonesian and 6 for Philippine documents.
- A custom ~1B model (2B vision encoder + 0.5B decoder + new projector) came within 3 points of the 2B model and was 48% faster at P50 and 56% faster at P90 and P99.
- External LLM APIs had P99 latency 3 to 4 times their P50, which ruled them out for a high-volume production path; tail latency, not just average, drives the build-versus-buy call.
- Base-model choice mattered: a 2B size that fits full fine-tuning on limited VRAM, a tokenizer that handles Thai and Vietnamese efficiently, and native dynamic resolution so text is not distorted by resizing.
- Data pipelines did as much as architecture: synthetic text images rendered from Common Crawl, plus Documint, an auto-labelling pipeline (detect, orient, OCR, extract to JSON) checked by human reviewers. Skipping the language-specific visual stage cost up to 10 points on non-Latin documents.

## Links

- [How we built a custom vision LLM to improve document processing at Grab](https://engineering.grab.com/custom-vision-llm-at-grab) — Grab's own write-up: why LoRA fell short on non-Latin scripts, the full fine-tune gains, the four-stage training of the ~1B model, the Documint and synthetic data pipelines, and next steps (chain-of-thought OCR and KIE, more markets). The original gives no exact latency numbers in the body.
- [Qwen2-VL: Enhancing Vision-Language Model's Perception of the World at Any Resolution](https://arxiv.org/abs/2409.12191) — The Qwen2-VL paper: dynamic resolution that turns images of any size into a variable number of visual tokens, a positional encoding shared across text, image and video, and models at 2B, 8B and 72B.

## Packages and tools

- [Qwen2-VL](https://github.com/QwenLM/Qwen2-VL) — Open vision-language model family with native dynamic resolution; the 2B model was Grab's base. · area: ai-llm
- [Qwen2.5](https://github.com/QwenLM/Qwen2.5) — Open LLM family; its 0.5B model supplied the decoder for Grab's 1B model. · area: ai-llm
- [MiniCPM-V](https://github.com/OpenBMB/MiniCPM-V) — Small open multimodal model Grab benchmarked as a base. · area: ai-llm
- [GOT-OCR2.0](https://github.com/Ucas-HaoranWei/GOT-OCR2.0) — Open end-to-end OCR model in Grab's evaluation set. · area: ai-llm
- [Pixtral 12B](https://mistral.ai/news/pixtral-12b) — Mistral's open multimodal model, also evaluated. · area: ai-llm

## Worth learning next

- LoRA versus full fine-tuning: when frozen weights cannot learn a new data distribution.
- How vision-language models connect an image encoder to an LLM through a projector.
- Measuring and budgeting P99 latency when an LLM sits on a synchronous backend path.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-grab-built-a-vision-llm-to-scan
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c245af4621b45a)
