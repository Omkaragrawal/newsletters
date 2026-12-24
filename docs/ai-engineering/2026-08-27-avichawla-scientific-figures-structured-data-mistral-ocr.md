---
title: "[Hands-on] Turn Scientific Figures Into Structured Data with Mistral OCR"
source: "Daily Dose of Data Science"
date: 2026-08-27
topic: ai-engineering
tags: [ocr, pdf-parsing, multimodal, structured-output, crewai]
link: "https://blog.dailydoseofds.com/p/hands-on-turn-scientific-figures"
gmail_thread: "1a03fe7f422910eb"
---

## Summary

A hands-on build of an agentic pipeline that reads every chart in a scientific PDF and returns structured data per figure. Standard PDF parsers extract the text layer and save charts as images, so the numbers inside figures are lost. The pipeline uses Mistral OCR 4 for one whole-page Document AI pass that returns text, layout, figure images and schema-filled figure metadata, then a CrewAI flow that validates, deduplicates and batches figures before a multimodal Mistral Small 4 agent interprets each chart.

## Key takeaways

- Separate the jobs: OCR reads text, vision reads charts, and extraction stays separate from analysis so OCR errors don't compound in the reasoning step.
- One OCR request (`client.ocr.process` with `include_image_base64`, `include_blocks` and page-level confidence) returns page text, layout, every embedded figure and, given a JSON schema via `document_annotation_format`, structured fields per figure (id, page, chart type, axes, data summary, conditions, caption).
- The OCR response doesn't link figure metadata to images, so the pipeline matches caption words against page text, assigns the next unused image on that page with a cursor, and falls back to the reported page number for short captions.
- Average the page confidence scores into a document confidence and flag low-confidence pages before they reach a knowledge base.
- Before calling the LLM: check there are figures, drop duplicates pointing at the same image, batch five figures per request with retries; the agent then rejects non-quantitative images (micrographs, blots, photos) and illegible or caption-inconsistent figures but keeps them recorded for traceability.
- Claimed speed-up: about 36 minutes of manual figure reading per paper down to about 27 seconds; a 200-paper review can hold 1,600 to 3,000 figures. Mistral OCR can be self-hosted for private documents without changing the application code.

## Links

- [Turn scientific figures into structured data with Mistral OCR](https://blog.dailydoseofds.com/p/hands-on-turn-scientific-figures) — The full walkthrough, read from the email, with the schema, matching logic and CrewAI flow code.
- [Mistral OCR 4 announcement](https://mistral.ai/news/ocr-4/) — Mistral's release post for the OCR model the pipeline is built on; the issue notes OCR 4.1 has since shipped with tighter bounding boxes and per-column output, and `mistral-ocr-latest` now points to it. (not read: fetch limit)

## Packages and tools

- [Mistral OCR](https://mistral.ai/news/ocr-4/) — Document AI model that returns text, layout, figure images and JSON-schema annotations from one request; available hosted or self-hosted. · area: ai-llm
- [mistralai](https://pypi.org/project/mistralai/) — Mistral's Python SDK, used for the OCR call. · area: ai-llm
- [CrewAI](https://github.com/crewAIInc/crewAI) — Multi-agent framework whose flow orchestrates validation, batching and the multimodal figure-analyst agent. · area: ai-llm

## Worth learning next

- JSON-schema-constrained extraction from documents, and how to validate model output against the schema in a Node.js service (for example with Zod).
- Confidence-based routing in document pipelines: when to send a page to human review instead of the knowledge base.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/hands-on-turn-scientific-figures
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a03fe7f422910eb)
