---
title: "Ring Attention in LLMs"
source: "Daily Dose of Data Science"
date: 2026-12-18
topic: ml-fundamentals
tags: [long-context, transformers, quantization, llm-inference]
link: "https://blog.dailydoseofds.com/p/ring-attention-in-llms"
gmail_thread: "1a286905893a76a9"
---

## Summary

Two explainers. Ring Attention splits a long sequence across GPUs that each keep their own queries and pass key/value blocks around a ring, combining partial results with online softmax so every token can attend to the whole sequence without any GPU holding all of it. The second part compares five LLM quantization methods (RTN, GPTQ, AWQ, LLM.int8(), QAT) by where each one deals with the outlier dimensions that break naive rounding. The issue opens with a sponsored item, left out here.

## Key takeaways

- Ring Attention works like a running average: each GPU scores its queries against one KV block at a time, keeps a running weighted sum plus the softmax denominator (and the max score, rescaling for numerical stability), then overwrites that block with the next one, so memory per query stays constant however many blocks there are.
- Each GPU forwards the KV block it just used while receiving the next, overlapping communication with compute; in causal models whole blocks of future tokens can be skipped.
- A 70B model in FP16 needs 140 GB for weights; 4-bit quantization cuts that to 35 GB, which fits one 40 or 48 GB card.
- Beyond about 6.7B parameters, a few hidden dimensions (around 0.1%) carry values 20x to 100x larger than the rest; they stretch the quantization scale and wreck precision, and every method differs in how it handles them.
- RTN: no calibration, weakest at low bits. GPTQ: quantizes a few weights at a time and adjusts the rest to cancel error (175B in about four GPU hours) but can overfit the calibration set. AWQ: scales the ~1% salient channels before rounding, plain INT4, less calibration-sensitive, the common choice in vLLM. LLM.int8(): runs outliers in FP16 and the rest in INT8 (bitsandbytes `load_in_8bit`), slower, suited to local dev and QLoRA. QAT: simulates INT4 during a short fine-tune so the model learns to tolerate rounding (Gemma 3 QAT checkpoints).

## Links

- [Quantization: optimize ML models to run them on tiny hardware](https://www.dailydoseofds.com/quantization-optimize-ml-models-to-run-them-on-tiny-hardware/) — The newsletter's full deep dive on quantization methods with simplified maths. (not read: from issue text)

## Packages and tools

- [vLLM](https://github.com/vllm-project/vllm) — LLM serving engine where AWQ became the standard quantization choice. · area: ai-llm
- [bitsandbytes](https://github.com/bitsandbytes-foundation/bitsandbytes) — Library providing LLM.int8() through the `load_in_8bit` flag. · area: ai-llm

## Worth learning next

- How long-context serving uses sequence parallelism and the KV cache, and what that means for latency and cost when you call long-context APIs from a backend.
- Serve a 4-bit AWQ model with vLLM in Docker and compare quality and throughput with the FP16 version.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/ring-attention-in-llms
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a286905893a76a9)
