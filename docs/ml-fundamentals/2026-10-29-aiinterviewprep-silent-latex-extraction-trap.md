---
title: "Advanced NLP Interview #14 - The Silent LaTeX Extraction Trap"
source: "AI Interview Prep"
date: 2026-10-29
topic: ml-fundamentals
tags: [llm-training, data-pipelines, interview-prep, debugging]
link: "https://aiinterviewprep.substack.com/p/advanced-nlp-interview-14-the-silent"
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

## Worth learning next

- Building and instrumenting data pipelines with per-stage survival metrics, e.g. in a Kafka or batch ETL flow.
- How pre-training corpora (C4, FineWeb, OpenWebMath) are extracted, filtered and deduplicated.
