---
title: "Context Engineering for Agents"
source: "Daily Dose of Data Science"
date: 2026-03-19
topic: ai-engineering
tags: [context-engineering, ai-agents, agent-memory, ocr, document-parsing]
link: "https://blog.dailydoseofds.com/p/context-engineering-for-agents-30a"
gmail_thread: "19d02a7efe77e54b"
---

## Summary

Two parts. The first announces Chandra OCR 2, a 4B-parameter document OCR model that scored 85.9% on the olmOCR benchmark and turns PDFs and images into Markdown, HTML or JSON with layout boxes. The second is a visual explainer of context engineering: delivering the right information, in the right format, at the right time, to an agent. It lists six kinds of context an agent needs and four operations for managing it (write, select or read, compress, isolate), using the analogy that the LLM is the CPU and the context window is its RAM.

## Key takeaways

- An agent's context has six parts: instructions, examples, knowledge, memory, tools and guardrails; prompting alone covers only the first two.
- Write context outside the window (long-term memory across sessions, short-term memory within one, or a state object) so it survives beyond a single call.
- Select (read) context into the window only when needed, from tools, memory or a knowledge base such as docs or a vector DB.
- Compress what you pull in: multi-turn tool calls repeat information, so summarise and dedupe to cut tokens and cost.
- Isolate context by giving sub-agents their own windows, running code in a sandbox, or keeping fields in a state object so each step sees only what it needs.
- Chandra OCR 2 halves its size from 9B to 4B, runs on one GPU, keeps table merged cells (colspan/rowspan), renders math as LaTeX, reads handwriting and form checkboxes, covers 90+ languages and supports vLLM for production serving.

## Links

- [Chandra (datalab-to/chandra)](https://github.com/datalab-to/chandra) — The repository for Chandra OCR 2, document-to-Markdown/HTML/JSON extraction with layout coordinates, runnable with Hugging Face Transformers locally or vLLM in production. (not read: fetch limit)
- [Context engineering for agents](https://blog.dailydoseofds.com/p/context-engineering-for-agents-30a) — The issue on the web.

## Packages and tools

- [Chandra OCR](https://github.com/datalab-to/chandra) — 4B document OCR model; v2 tops olmOCR bench at 85.9% · area: ai-llm
- [chandra-ocr (PyPI)](https://pypi.org/project/chandra-ocr/) — Python package for running Chandra · area: ai-llm
- [vLLM](https://github.com/vllm-project/vllm) — High-throughput LLM serving engine Chandra supports · area: ai-llm

## Worth learning next

- Add a compression step (summarise repeated tool outputs) to an agent loop and measure token savings.
- Try Chandra OCR on scanned bank statements or KYC PDFs and compare table extraction with your current parser.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/context-engineering-for-agents-30a
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d02a7efe77e54b)
