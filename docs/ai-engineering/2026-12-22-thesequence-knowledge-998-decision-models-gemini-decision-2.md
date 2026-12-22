---
title: "The Sequence Knowledge - Issue #998: Decision Models: One Input, a Hundred Decisions"
source: "TheSequence"
date: 2026-12-22
topic: ai-engineering
tags: [decision-models, structured-output, multimodal, evals, ai-product]
link: "https://thesequence.substack.com/p/the-sequence-knowledge-issue-998"
gmail_thread: "1a29da52aa1db34b"
---

## Summary

The third part of TheSequence's decision-models series looks at Google's Gemini Decision 2, released December 15, which takes native multimodal evidence (text, images, audio, video, PDFs) and scores up to 1,000 typed questions against that one shared input in a single pass, without generating prose. The free preview frames it with a support case (a photo, an invoice and a voice note about a cracked espresso machine) where the software needs routing, damage and missing-information decisions rather than a summary. It notes that sharing the evidence across questions cuts per-question cost, that native multimodal input avoids lossy transcribe-then-classify steps, and that the new clustering-aware confidence changes how existing rubric thresholds behave. Paid post: only the free preview is covered.

## Key takeaways

- Ask many small typed questions of one shared piece of evidence instead of one big free-text judgment: the evidence is paid for once, and each answer is an inspectable check code can branch on.
- Feeding photos, documents and audio natively avoids the lossy step of converting everything to text before classifying it.
- A model upgrade can change how confidence is computed (here, clustering-aware rubric confidence), so thresholds tuned on the old model must be re-validated before switching.
- Fast judgments still belong inside an observe-judge-act loop with tests on the whole workflow, not just launch benchmarks.

## Links

- [The Sequence Knowledge #998: Decision Models: One Input, a Hundred Decisions](https://thesequence.substack.com/p/the-sequence-knowledge-issue-998) — The issue itself; the free part covers the support-case framing and the release overview, and the analysis of question forms, economics, confidence and evaluation is for paid subscribers. (not read: paywall)
- [The Sequence Knowledge #993: Decision Models: Inside Jev](../ai-engineering/2026-12-15-thesequence-knowledge-993-decision-models-jev.md) — The previous part of the series, filed earlier.
- [The Sequence Knowledge #988: the rise of decision models](../ai-engineering/2026-12-08-thesequence-knowledge-988-rise-of-decision-models.md) — The first part of the series, filed earlier.

## Packages and tools

- [Google AI Studio](https://aistudio.google.com/) — Google's console for the Gemini APIs, where Gemini Decision 2 (multimodal decision model with noul, choice and score question forms) is offered through the Gemini Decisions API. · area: ai-llm

## Worth learning next

- Batch classification design: score many enum/boolean questions against one context with structured output from a Node.js service, and log each answer for review
- Threshold recalibration when swapping model versions (shadow traffic plus a labelled set)

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-knowledge-issue-998
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a29da52aa1db34b)
