---
title: "The LLM Blindspot: Why Models Forget What's in the Middle of Your Prompt"
source: "ByteByteGo"
date: 2026-10-05
topic: llm-usage
tags: [lost-in-the-middle, context-window, prompt-engineering, rag, attention]
link: "https://blog.bytebytego.com/p/the-llm-blindspot-why-models-forget"
gmail_thread: "1a10cb48b3fda33e"
---

## Summary

Explains the "lost in the middle" effect: an LLM can have a fact in its prompt and still ignore it when that fact sits in the middle of a long context. It shows how to test for position sensitivity, why the beginning and end of a prompt get structural advantages (causal masking and proximity to the answer), why bigger context windows do not fix it, and three mitigations: prompt organisation, pruning context and retrieval. A sponsor slot opens the email.

## Key takeaways

- Test it directly: keep the question and the supporting fact fixed and move the fact to the start, middle and end of the context. The 2023 "Lost in the Middle" study found a U-shaped accuracy curve (primacy and recency bias, weakest in the middle).
- Separate this failure from look-alikes: the document never sent, earlier turns truncated, or retrieval picking the wrong passage. Lost in the middle is only the case where the right text is present and unused.
- Causal masking lets early tokens influence every later representation, while the end is close to the question; the middle gets neither advantage. The middle is not hidden from the answer, it is just used less well.
- Maximum context size is not effective context size. RULER showed degradation with length on multi-hop and aggregation tasks, though it did not control for evidence position.
- Put the task and critical constraints first, the question last, and wrap documents in labelled boundaries (headings or XML-style tags). A short repetition of a key constraint helps; repeating the whole prompt adds length and risks contradictions.
- Prune context to what the task needs instead of chasing a fixed token budget, and use RAG to narrow the material, remembering that retrieval can still miss passages or bring too many.

## Worth learning next

- Building a position-sensitivity eval for your own prompts (needle at start, middle, end)
- Context engineering for coding agents: what to include, summarise or retrieve

## Source

- Issue on the web: https://blog.bytebytego.com/p/the-llm-blindspot-why-models-forget
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a10cb48b3fda33e)
