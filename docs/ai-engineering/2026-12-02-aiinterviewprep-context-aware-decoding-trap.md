---
title: "AI Agent Engineering Interview #59 - The Context-Aware Decoding Trap"
source: "AI Interview Prep"
date: 2026-12-02
topic: ai-engineering
tags: [rag, decoding, hallucination, prompt-injection, interview-prep]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-59"
---

## Summary

An interview-style breakdown of Context-Aware Decoding (CAD), a technique for making a RAG model trust the retrieved document over its stale training data. CAD runs two passes (with and without the document) and contrasts their logits, which improves faithfulness to context but not correctness. The post lists the failure modes to design for before rolling it out.

## Key takeaways

- CAD: final logits = (1 + alpha) x logits_with_doc - alpha x logits_without_doc. It pushes every token away from the model's prior and toward the document.
- It is only as safe as the retriever: a wrong chunk, outdated policy, near-duplicate or poisoned page becomes a confidently wrong answer, and prompt injections in retrieved text get amplified.
- Contrasting where doc and prior agree (function words, JSON keys, formatting) distorts the distribution and can break structured output.
- Mitigations: gate CAD on reranker/retrieval confidence, scale alpha by divergence (e.g. JSD) between the two distributions, and apply a plausibility mask so only tokens plausible under the with-doc pass are re-ranked.
- Infra cost: needs full logits (most closed APIs do not expose them), two decode streams and two KV caches.
- Evaluate both directions (doc right/prior wrong and doc wrong/prior right), or a regression can look like a win.

## Worth learning next

- Retrieval confidence scoring and abstention in a RAG pipeline (reranker thresholds).
- Defending RAG against indirect prompt injection from retrieved content.
