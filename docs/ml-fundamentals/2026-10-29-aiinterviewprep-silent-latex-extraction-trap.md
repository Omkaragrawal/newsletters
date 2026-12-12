---
title: "Advanced NLP Interview #14 - The Silent LaTeX Extraction Trap"
source: "AI Interview Prep"
date: 2026-10-29
topic: ml-fundamentals
tags: [llm-training, data-pipelines, interview-prep, debugging]
link: "https://aiinterviewprep.substack.com/p/advanced-nlp-interview-14-the-silent"
gmail_thread: "1a186f07a970c6ab"
---

## Summary

An interview question asks why a model that is strong on math word problems collapses on pasted LaTeX when a competitor's model of the same size and token budget does not. The issue argues the gap is not data quantity but what survived the pre-training data pipeline: default HTML-to-text extractors silently delete math. A senior answer diagnoses extraction first, measures how much LaTeX survives each stage, and switches to math-aware extraction before adding any new data.

## Key takeaways

- Same model size and token budget but different capability points to a data difference, not a need for more data or fine-tuning.
- Default extractors drop MathJax script tags as boilerplate, flatten MathML (x² becomes "x2"), lose equation-image alt text and discard KaTeX's hidden TeX annotation.
- Heuristic quality filters then punish what survives; C4 famously dropped any page containing a curly brace.
- Math classifiers that rely on LaTeX as a signal can't find math pages once extraction has removed it, so the loss compounds.
- Debug by sampling math-heavy pages, diffing raw HTML against extracted text, and tracking a "LaTeX survival rate" (\frac, \begin{, $...$) per pipeline stage.
- Fix with math-aware extraction (the OpenWebMath approach) that recovers LaTeX from MathJax, MathML and alt text before filtering.

## Links

- [Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer](https://arxiv.org/abs/1910.10683) — The T5 paper, which casts every text task as text-to-text, compares transfer learning methods at scale and releases the Colossal Clean Crawled Corpus (C4). The post points to C4's cleaning heuristics, which dropped pages containing a curly brace, as a filter that removes math.
- [OpenWebMath: An Open Dataset of High-Quality Mathematical Web Text](https://arxiv.org/abs/2310.06786) — Releases about 14.7 billion tokens of math web pages from Common Crawl, with methods for extracting text and LaTeX, filtering and deduplication; small models trained on it beat models trained on far more general text. The post cites this approach as the fix for math-blind HTML extraction.

## Packages and tools

- [mathjax](https://www.npmjs.com/package/mathjax) — JavaScript library that renders LaTeX and MathML in browsers; its math/tex script tags are often stripped as boilerplate by text extractors. · area: frontend-ui
- [katex](https://www.npmjs.com/package/katex) — Fast LaTeX math renderer for the web that keeps the TeX source in a hidden annotation, which default extractors throw away. · area: frontend-ui
- [OpenWebMath](https://github.com/keirp/OpenWebMath) — Code for the OpenWebMath dataset pipeline, including math-aware HTML extraction that recovers LaTeX from MathJax, MathML and alt text. · area: ai-llm

## Worth learning next

- Building and instrumenting data pipelines with per-stage survival metrics, e.g. in a Kafka or batch ETL flow.
- How pre-training corpora (C4, FineWeb, OpenWebMath) are extracted, filtered and deduplicated.

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/advanced-nlp-interview-14-the-silent
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a186f07a970c6ab)
