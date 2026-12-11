---
title: "Does Looping a Transformer Beat Training a Bigger One at the Same Compute?"
source: "LLMs Research"
date: 2026-12-10
topic: ml-fundamentals
tags: [transformers, looped-models, scaling-laws, kv-cache, inference]
link: "https://llmsresearch.substack.com/p/does-looping-a-transformer-beat-training"
---

## Summary
A looped transformer stores some layers once and runs them several times per token, so it gets extra depth without extra stored weights. Using a newly released open-weights looped model (middle 12 of 24 layers run three times) and a batch of recent papers, the issue asks whether looping beats a bigger non-looped model at equal compute. Its conclusion: at equal training compute looping roughly ties, somewhere between a small loss and a small win. Its real advantage is lower total weight memory. It costs more FLOPs, weight reads and KV cache per token at serving time.

## Key takeaways
- Vendor "X% more efficient" claims usually compare a looped model with its non-looped twin. The fair test is against whatever else the same FLOPs could buy.
- Extra passes clearly help long-context retrieval and reasoning without chain-of-thought. They do almost nothing for closed-book factual recall, because knowledge lives in the parameters.
- With a per-pass KV cache, looping roughly doubles KV memory and slows decoding about 2-2.5x (vLLM measurements), so a datacenter usually does better with a larger non-looped MoE.
- On memory-bound hardware such as laptops, looping can decide whether a model fits at all (about 20 GB vs. 25 GB), even though a bigger model would decode faster if it fit.
- Which layers you loop matters: looping the middle layers beat looping the last layers on almost every eval.
- KV-sharing schemes (terminal or last-loop KV sharing) could remove most of the KV penalty at little quality cost.

## Worth learning next
- KV cache sizing and PagedAttention in vLLM
- Chinchilla scaling laws and compute-optimal training
- Mixture-of-Experts active vs. total parameters
