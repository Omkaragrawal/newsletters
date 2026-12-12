---
title: "Which OCR Solution Works Best for Your Documents?"
source: "Daily Dose of Data Science"
date: 2026-10-28
topic: ai-engineering
tags: [document-parsing, evals, speculative-decoding, multi-agent, local-llms]
link: "https://blog.dailydoseofds.com/p/which-ocr-solution-works-best-for"
gmail_thread: "1a17fce63b8a60d4"
---

## Summary

Three items. First, a 150-page OCR comparison (Datalab Surya, DeepSeek-OCR, PaddleOCR-VL) showing that the best average score can be the wrong pick for a specific document type, using OmniParse Bench's tagged pass/fail tests. Second, a local inference engine (uzu) that beats the memory-bandwidth ceiling of decoding on a MacBook with tree-based speculative decoding. Third, the architecture of a top-ranked open-source deep-research agent whose orchestrator is deliberately denied search tools.

## Key takeaways

- OCR overall scores: Datalab 88.2, DeepSeek-OCR 77.5, PaddleOCR-VL 73.4, yet DeepSeek-OCR won on tables (87.2 vs 78.9), Datalab alone handled handwriting (5/6 vs 0), and PaddleOCR-VL returned only the title of a filled tax form. Evaluate on slices matching your documents.
- Good benchmark design: binary unit tests ("is this line present", "is this cell under the right header", "does A come before B") with failure reasons, no LLM judge, failed parser calls count as 0, tags only select tests, and every score shows how many tests/documents back it. Note the benchmark's author also makes one of the parsers, which is why open, rerunnable scoring matters.
- Local decode ceiling ~ memory bandwidth / model size: a base M5 (~153 GB/s) with a 5.2 GB 4-bit 9B model caps near 29 tok/s; llama.cpp and MLX hit 22-25.
- uzu reached 92 tok/s by drafting 16 positions at once, using a tiny adapter to build a coherent candidate tree, and verifying the tree in one pass of the main model (7.5 accepted tokens per pass on average); the main model still decides every output token.
- Deep research pattern: an orchestrator with no search access must decompose the query (up to 6 directions) and write self-contained briefs; 3 isolated researchers each run up to 8 search/read/think cycles; a deterministic final step dedupes and renumbers citations. Keep the hierarchy two levels deep to limit summarisation drift.

## Links

- [OmniParse Bench](https://github.com/datalab-to/omni_parse_bench) — Datalab's document-parsing benchmark repo: about 16,000 yes/no unit tests over roughly 2,900 pages, with a scorer and runners. It rates how well a parser extracts text, tables and layout, and its headline score averages those three families, which is why per-tag results matter for a specific document type.

## Packages and tools

- [OmniParse Bench](https://github.com/datalab-to/omni_parse_bench) — Tagged pass/fail benchmark for OCR and document parsers. · area: testing
- [Surya](https://github.com/datalab-to/surya) — Datalab's OCR and layout model, one of the three systems compared. · area: ai-llm
- [DeepSeek-OCR](https://github.com/deepseek-ai/DeepSeek-OCR) — DeepSeek's vision-language OCR model, compared on 150 pages. · area: ai-llm
- [PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) — OCR toolkit whose PaddleOCR-VL model is the third system compared. · area: ai-llm
- [olmOCR](https://github.com/allenai/olmocr) — AI2's PDF-to-text toolkit whose olmOCR-bench is mentioned as another benchmark. · area: ai-llm
- [uzu](https://github.com/trymirai/uzu) — Local inference engine for Apple Silicon using a DFlash drafter plus the Weaver adapter for tree speculative decoding. · area: ai-llm
- [llama.cpp](https://github.com/ggml-org/llama.cpp) — Local inference baseline that uzu beats about 4x on Qwen3.5 9B. · area: ai-llm
- [MLX](https://github.com/ml-explore/mlx) — Apple's ML framework, another baseline in the local speed test. · area: ai-llm
- [Onyx](https://github.com/onyx-dot-app/onyx) — Open-source enterprise search and deep-research agent; its orchestrator plans without search tools and delegates searching to sub-agents. · area: ai-llm

## Worth learning next

- Building a small pass/fail eval suite for any document-extraction or LLM pipeline before choosing a vendor.
- Orchestrator-worker agent designs where the orchestrator's tool access is deliberately restricted.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/which-ocr-solution-works-best-for
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a17fce63b8a60d4)
