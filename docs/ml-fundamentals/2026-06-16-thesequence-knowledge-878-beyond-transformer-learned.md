---
title: "The Sequence Knowledge #878: Beyond Transformer: What We Learned"
source: "TheSequence"
date: 2026-06-16
topic: ml-fundamentals
tags: [transformers, state-space-models, diffusion-models, attention, kv-cache, distillation]
link: "https://thesequence.substack.com/p/the-sequence-knowledge-878-beyond"
gmail_thread: "19ed02750ba66dc2"
---

## Summary

TheSequence closes its eight-part series on alternatives to the Transformer. It frames self-attention's trade: exact, lossless recall over the whole context and fully parallel training, paid for with O(n²) compute and a KV-cache that grows with every token. The series groups challengers into four families (linear-recurrent models such as modern RNNs and xLSTM, state space models such as Mamba, text diffusion models, and liquid/continuous-time networks), concludes none has dethroned attention, and predicts hybrids. It announces the next series, on knowledge distillation.

## Key takeaways

- Attention's cost becomes the actual bill at scale: quadratic compute in sequence length and a KV-cache growing linearly with tokens (the issue cites a 70B model's cache eating about 40 GB of VRAM).
- Recurrent and linear-recurrent models carry a fixed-size state (constant memory, O(n) compute) and modern variants parallelise during training; the open question is whether a fixed state can match attention's exact recall on retrieval-heavy tasks.
- SSMs (Mamba line) have a dual form: a parallel convolution for training and a recurrent scan for inference, giving linear scaling; they struggle with precise in-context copying and lookup, which is why the best results interleave a few attention layers among many SSM layers.
- Text diffusion (LLaDA, Gemini Diffusion, Mercury) refines a whole sequence in parallel over a few denoising steps, trading autoregressive quality and control for speed and bidirectional context.
- Liquid/continuous-time networks bet on parameter efficiency and a different inductive bias, but have not shown frontier-scale results.
- Likely future: attention where exact recall earns its quadratic cost, linear-time layers everywhere else.

## Links

### The series

- #846 Beyond Transformer: A New Series — The kickoff mapping the shift toward post-attention architectures. (not read: failed)
- #850 The Unexpected Comeback of RNNs — Why linear-time recurrence is attractive again. (not read: failed)
- [#854 Return of the King: Unrolling the xLSTM Architecture](https://thesequence.substack.com/p/the-sequence-knowledge-854-return) — From the 1990s LSTM to xLSTM's reworked gating and scaling. (not read: fetch limit)
- [#858 How State Space Models Went from Curiosity to Serious Transformer Competitor](https://thesequence.substack.com/p/the-sequence-knowledge-858-how-state) — The rise of SSMs as million-token contexts make attention's cost bite. (not read: fetch limit)
- [#862 Learning About Text Diffusion Models](https://thesequence.substack.com/p/the-sequence-knowledge-862-learning) — Introduces non-autoregressive diffusion-style text generation. (not read: fetch limit)
- [#866 Three Text Diffusion Models You Need To Know About](https://thesequence.substack.com/p/the-sequence-knowledge-866-three) — Profiles LLaDA, Gemini Diffusion and Mercury. (not read: fetch limit)
- [#870 Liquid Models and the Search for a Post-Transformer Architecture](https://thesequence.substack.com/p/the-sequence-knowledge-870-liquid) — Liquid neural networks' continuous-time dynamics versus attention's parallel lookup. (not read: fetch limit)
- #874 Transformers or Not? — The capstone asking whether the Transformer is final or just the first scalable architecture. (not read: failed)

## Worth learning next

- Read the Mamba paper and one hybrid (attention plus SSM) model card to see where attention layers are kept and why.
- Follow the upcoming distillation series: logit matching, sequence-level and on-policy distillation, since most affordable production models are distilled.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-knowledge-878-beyond
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ed02750ba66dc2)
