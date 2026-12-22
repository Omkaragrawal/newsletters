---
title: "Why Do LLMs Lie?"
source: "ByteByteGo"
date: 2026-09-29
topic: llm-usage
tags: [hallucination, rag, tool-use, verification, grounding]
link: "https://blog.bytebytego.com/p/why-do-llms-lie"
gmail_thread: "1a0edd0e751c5173"
---

## Summary

Explains LLM hallucination through a support-bot example that invents a 30-day refund window and a 5-day payout promise. It separates factual hallucinations (contradict reality), faithfulness hallucinations (contradict supplied evidence) and fabrication, explains why next-token prediction and guess-rewarding training produce confident falsehoods, then walks through defences: RAG with well-prepared documents, tools for per-customer facts, allowing "needs review" as an outcome, treating chain-of-thought as non-proof, and claim-by-claim verification with checked citations. Two sponsor blocks are included.

## Key takeaways

- Give your output schema a third state such as "needs review"; forcing every answer into eligible/ineligible leaves no room for missing evidence.
- Never let the model claim an action happened (refund issued, account checked) unless the tool call actually ran and returned success; tool failures must stay visible to the application.
- Use RAG for general rules and tool/API lookups for case-specific facts; tag documents with product, effective date and approval status, and keep related conditions in the same chunk.
- Split a draft answer into separate claims and verify each against evidence; remove any promise nothing supports.
- Generate citation links from retrieved document IDs and check quoted passages actually exist in them.
- Lower temperature and strict output formats improve consistency, not truth; put clear-cut rules in ordinary code and let the model explain the result.
- Test with realistic cases: used accounts, missing records, outdated policies and questions with false premises.

## Links

- [Why Do LLMs Lie?](https://blog.bytebytego.com/p/why-do-llms-lie) — the post itself; sponsor links omitted.

## Worth learning next

- Chain-of-verification prompting.
- Measuring answer correctness, support and over-refusal together in RAG evals.

## Source

- Issue on the web: https://blog.bytebytego.com/p/why-do-llms-lie
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0edd0e751c5173)
