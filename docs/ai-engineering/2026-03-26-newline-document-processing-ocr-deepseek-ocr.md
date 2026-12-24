---
title: "We started a YouTube channel! (AI Deep Dive #01: Document Processing, ETL, OCR and DeepSeek-OCR)"
source: "newline"
date: 2026-03-26
topic: ai-engineering
tags: [ocr, document-parsing, deepseek, multimodal, rag]
link: ""
gmail_thread: "19d26f5127fb6374"
---

## Summary

newline announces a YouTube channel with two series: AI Deep Dive (one technical topic end to end, each paired with a written module on its AI School) and the shorter AI Decoded (current AI news such as reasoning costs, agent architectures and Chinese open models). The email summarises the first Deep Dive, a 13-minute video on getting documents from raw PDF into AI systems. It compares three OCR approaches and where each breaks, then covers ColPali-style visual retrieval and hybrid routing, and shows how the layers combine in production.

## Key takeaways

- Traditional OCR turns pixels into characters and works on simple pages, but flattens layout: tables lose row and column meaning, headings lose hierarchy, and one document can balloon to tens of thousands of tokens, raising inference cost.
- Feeding documents straight to a multimodal LLM (GPT-4o, Claude) is good for reasoning over a handful of files but too slow and expensive for continuous ingestion; in most production systems the LLM sits after OCR, not instead of it.
- DeepSeek-OCR compresses a page before tokenisation: a vision encoder produces a compact 2D representation that keeps spatial layout, giving the same information in far fewer tokens.
- Production pattern: route simple documents through lightweight OCR and complex ones through vision-based processing; traditional OCR extracts words, vision OCR keeps structure, and the LLM reasons over the result. ColPali-style retrieval embeds pages as images for search.

## Links

- [DeepSeek-OCR: vision-based document intelligence (newline AI School)](https://ai-school.newline.co/learn/deepseek-ocr) — The companion module to the video, with an 11-lesson concept guide, exercises and a build-it-yourself tutorial; summary from the email. (not read: fetch limit)
- [Build a document processing pipeline (newline AI School tutorial)](https://ai-school.newline.co/tutorials/deepseek-ocr-end-to-end) — The hands-on tutorial that goes with the module. (not read: fetch limit)

## Packages and tools

- [DeepSeek-OCR](https://github.com/deepseek-ai/DeepSeek-OCR) — Open OCR model that compresses page images into few vision tokens while keeping layout · area: ai-llm
- [ColPali](https://github.com/illuin-tech/colpali) — Retrieval method and library that embeds document page images directly for search · area: ai-llm

## Worth learning next

- Build a small ingestion pipeline in Node.js for PDFs: text-layer extraction first, OCR fallback for scans, and a vision model only for table-heavy pages; compare token counts per approach.
- Learn how layout-preserving formats (Markdown tables, JSON with bounding boxes) improve RAG answers over flattened text.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d26f5127fb6374)
