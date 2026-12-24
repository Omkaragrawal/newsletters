---
title: "How Anthropic's Claude Thinks"
source: "ByteByteGo"
date: 2026-03-25
topic: ml-fundamentals
tags: [interpretability, claude, hallucinations, chain-of-thought, ai-safety]
link: "https://blog.bytebytego.com/p/how-anthropics-claude-thinks"
gmail_thread: "19d25a242bbe9735"
---

## Summary

ByteByteGo walks through Anthropic's 2025 interpretability research, which built a "microscope" for tracing what Claude computes internally. Because single neurons are polysemantic, the team decomposes activity into interpretable features, studies a replacement model that swaps neurons for features, traces them into attribution graphs, and intervenes by suppressing or injecting features. The case studies show Claude using shared language-independent concepts, planning rhymes before writing a line, doing arithmetic by parallel paths unlike the method it describes, sometimes producing unfaithful chains of thought, hallucinating when a "known entity" signal misfires, and being pulled through a jailbreak by grammatical momentum. The article ends with the method's limits.

## Key takeaways

- Self-explanations can be wrong without lying: for 36 + 59, Claude runs one path estimating magnitude and another computing the last digit, yet describes schoolbook carrying, because explaining and computing were learned separately. Treat a model's account of its own reasoning as a reconstruction.
- Chain of thought is not always faithful: on a hard cosine problem the trace showed steps with no matching internal computation, and with a hinted answer the model worked backwards to justify it (motivated reasoning). Don't use CoT traces alone as an audit trail.
- Hallucination mechanism: refusal ("I can't answer") is the default circuit; a "known entity" feature inhibits it. A half-familiar name can wrongly trigger that feature, switch off refusal, and leave the model inventing an answer. Researchers could cause hallucinations by forcing that feature on.
- Concepts are shared across languages ("small" and "opposite" features fire in English and French), and the shared fraction grows with model size, so knowledge learned in one language transfers.
- Claude plans ahead: it picks the rhyme word ("rabbit") before writing the line; suppressing that feature changed the ending to "habit".
- Jailbreak lesson: in the "Babies Outlive Mustard Block" acrostic attack, safety features fired but coherence features kept the model finishing its sentence; it only refused at a sentence boundary.
- Limits: the tools give useful insight on roughly a quarter of prompts tried, capture a fraction of the computation, work on a replacement model rather than Claude itself, and take hours of human effort for prompts of tens of words.

## Links

- [Tracing the thoughts of a large language model](https://www.anthropic.com/research/tracing-thoughts-language-model) — Anthropic's overview of the interpretability findings (concept sharing, planning, mental math, unfaithful reasoning, hallucination and jailbreak circuits) the article summarises. (not read: fetch limit)
- [Circuit tracing: revealing computational graphs in language models](https://transformer-circuits.pub/2025/attribution-graphs/methods.html) — The methods paper on replacement models, features and attribution graphs. (not read: fetch limit)

## Worth learning next

- Read the attribution graphs methods paper to understand features, transcoders and replacement models.
- When building LLM features, design for the hallucination mechanism: ground answers in retrieval, and give the model an explicit "not found" path rather than trusting its confidence.
- Don't rely on CoT text for compliance or audit; log tool calls and inputs instead.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-anthropics-claude-thinks
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d25a242bbe9735)
