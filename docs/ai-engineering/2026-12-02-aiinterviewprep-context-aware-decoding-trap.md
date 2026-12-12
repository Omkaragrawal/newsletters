---
title: "AI Agent Engineering Interview #59 - The Context-Aware Decoding Trap"
source: "AI Interview Prep"
date: 2026-12-02
topic: ai-engineering
tags: [rag, decoding, hallucination, prompt-injection, interview-prep]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-59"
gmail_thread: "1a236729fc2063ab"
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

## Links

### Related papers (from the author's comment on the post)

- [Trusting Your Evidence: Hallucinate Less with Context-aware Decoding](https://arxiv.org/abs/2305.14739) — The original CAD paper: it contrasts the model's token probabilities with and without the supplied context to amplify the context's influence, with no extra training. Summaries from several model families, LLaMA included, became more faithful, and models more often followed the given context over conflicting prior knowledge.
- [Contrastive Decoding: Open-ended Text Generation as Optimization](https://arxiv.org/abs/2210.15097) — A training-free method that picks text maximising the gap between a large expert model's likelihood and a small amateur model's, under a plausibility constraint. It produced better text than sampling from the large model alone and beat nucleus and top-k sampling in automatic and human evaluations.
- [Adaptive Chameleon or Stubborn Sloth: Revealing the Behavior of Large Language Models in Knowledge Conflicts](https://arxiv.org/abs/2305.13300) — Sets up controlled tests by eliciting what a model already believes and building contradicting evidence. Models readily accept coherent, convincing outside evidence that conflicts with their knowledge, but show strong confirmation bias when the evidence also contains details matching their beliefs.
- [Discerning and Resolving Knowledge Conflicts through Adaptive Decoding with Contextual Information-Entropy Constraint](https://arxiv.org/abs/2402.11893) — Proposes COIECD, which detects when the context conflicts with the model's built-in knowledge and only then adjusts decoding. It stays more faithful to conflicting context while keeping performance on inputs where nothing conflicts.

## Worth learning next

- Retrieval confidence scoring and abstention in a RAG pipeline (reranker thresholds).
- Defending RAG against indirect prompt injection from retrieved content.

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-59
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a236729fc2063ab)
