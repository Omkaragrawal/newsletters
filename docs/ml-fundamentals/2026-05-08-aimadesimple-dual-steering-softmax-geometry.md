---
title: "How to control your AI Outputs (better than Finetuning)"
source: "Artificial Intelligence Made Simple"
date: 2026-05-08
topic: ml-fundamentals
tags: [activation-steering, interpretability, softmax, kl-divergence, fine-tuning, ai-research]
link: "https://www.artificialintelligencemadesimple.com/p/how-to-control-your-ai-outputs-better"
gmail_thread: "19e06df17031cf46"
---

## Summary

Devansh uses the paper "The Information Geometry of Softmax: Probing and Steering" to explain why activation steering (adding a concept vector at inference) often underperforms fine-tuning. Once a representation feeds a softmax, its natural geometry is not Euclidean but a Bregman geometry defined by the log-partition function, in which KL divergence is the true distance. That geometry has two coordinate systems: the primal (the raw residual-stream vector) and the dual (the probability-weighted average of token unembeddings). A linear probe is a covector, a measurement, so adding it directly to the primal vector is a type error that leaks probability to unrelated tokens. Dual steering adds the probe in dual coordinates and maps back, which the paper proves is the KL projection that changes the target concept while disturbing everything else least.

## Key takeaways

- KL divergence between two softmax distributions is exactly the Bregman divergence of the log-partition function A(λ): the gap between how much the normaliser really changed and what its tangent predicted, always non-negative because A is convex.
- The dual coordinate φ = ∇A(λ) = Σ p(y|λ)·γ_y is the probability-weighted centre of the vocabulary; it is confined to the convex hull of token vectors, while the primal vector is unconstrained.
- Interpolating in primal space minimises reverse KL and acts like AND (keeps only what both endpoints accept, giving bland generic tokens); interpolating in dual space minimises forward KL and acts like OR (keeps both, e.g. Paris and Berlin, or two distinct dogs in CLIP).
- Naive steering `λ + t·β` mixes a measurement into a displacement, which is why steering a verb can spike a preposition like "to"; dual steering `φ(λ_t) = φ(λ_0) + t·β` moves mass directly from the base concept to the target (shown on Gemma-3-4B and MetaCLIP-2).
- Limit: the derivation only holds where a softmax is attached (final-token distribution, CLIP retrieval, attention), not the intermediate layers where most practical steering happens.

## Links

- [The Information Geometry of Softmax: Probing and Steering](https://arxiv.org/abs/2602.15293) — Park et al. (ICML 2026) derive the dual geometry of softmax representations and prove dual steering is the KL-optimal way to change a probed concept with minimal off-target shift. (not read: fetch limit)

## Packages and tools

- [Gemma](https://ai.google.dev/gemma) — Google's open models; Gemma-3-4B is the language-model testbed. · area: ai-llm
- [MetaCLIP](https://github.com/facebookresearch/MetaCLIP) — Meta's CLIP models; MetaCLIP-2 is the vision testbed for steering retrievals. · area: ai-llm

## Worth learning next

- KL divergence direction (forward versus reverse) and why it shapes mode-covering versus mode-seeking behaviour, including in distillation and RLHF.
- Linear probes and representation engineering as cheap alternatives to fine-tuning for behaviour control.

## Source

- Issue on the web: https://www.artificialintelligencemadesimple.com/p/how-to-control-your-ai-outputs-better
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e06df17031cf46)
