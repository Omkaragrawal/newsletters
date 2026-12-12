---
title: "Advanced NLP Interview #8 - The Sequential Recurrence Trap"
source: "AI Interview Prep"
date: 2026-10-22
topic: ml-fundamentals
tags: [transformers, interview-prep, parallelism, gpu, llm-fundamentals]
link: "https://aiinterviewprep.substack.com/p/advanced-nlp-interview-8-the-sequential"
gmail_thread: "1a1636b7f5d4a962"
---

## Summary

An interview question on why the field moved from RNNs (O(T) per sequence) to attention (O(T^2)) for training large models. The answer is that Big-O counts total work, not how much of it can run at once: an RNN's hidden state forms a strict sequential chain, while attention computes all positions in parallel during training. The issue also notes the twist that O(T) recurrence is a real win at inference, which is why linear recurrences such as state-space models are returning.

## Key takeaways

- RNN step t needs h(t-1) through a nonlinearity, so 1,000 tokens means 1,000 strictly sequential steps per layer, forward and again in backprop through time.
- In training the full sequence is known, so attention processes all T positions at once with a causal mask: more FLOPs but no waiting.
- GPUs favour large matmuls ([batch x T x d] at once) over many small ones; RNN steps leave tensor cores idle on memory traffic and kernel launches, and adding GPUs does not shorten the chain.
- Work vs span: RNNs have O(T) work and O(T) span; attention has O(T^2) work but nearly constant span, and span sets wall-clock time. Saved FLOPs are worthless if hardware sits idle (low MFU).
- Vanishing gradients mean the RNN's "infinite context" is mostly theoretical anyway.
- At inference, recurrence gives constant memory per new token with no growing KV cache; state-space models and linear attention drop the step nonlinearity so training can use a parallel scan.

## Links

- [Advanced NLP Interview #8 - The Sequential Recurrence Trap](https://aiinterviewprep.substack.com/p/advanced-nlp-interview-8-the-sequential) — The post itself, which cites no outside sources. It contrasts work and span: an RNN's O(T) chain of dependent steps cannot be parallelised during training, while attention does more total work but runs all positions at once, and linear recurrences bring back cheap decoding with parallel training.

## Worth learning next

- Work/span analysis as a general tool for reasoning about parallel speedups (also applies to fan-out in backend services).
- State-space models (Mamba) and how hybrid models cut KV cache memory.

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/advanced-nlp-interview-8-the-sequential
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1636b7f5d4a962)
