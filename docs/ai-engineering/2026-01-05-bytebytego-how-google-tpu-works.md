---
title: "How Google's Tensor Processing Unit (TPU) Works?"
source: "ByteByteGo"
date: 2026-01-05
topic: ai-engineering
tags: [tpu, ai-hardware, systolic-array, quantization, inference]
link: "https://blog.bytebytego.com/p/how-googles-tensor-processing-unit"
gmail_thread: "19b8f02f153e7db0"
---

## Summary

ByteByteGo explains why Google built its own AI chip and how it works. In 2013 Google estimated that three minutes of daily voice search per Android user would double its data-centre footprint, and CPUs suffer from the Von Neumann bottleneck: moving data costs more energy than computing on it. The TPU answers with a systolic array where weights stay put and data flows between neighbouring multiply-accumulate units, plus on-chip buffers, a vector unit for activations, double-buffered weight loading and ever-faster HBM. The post traces seven generations, from the 40 W inference-only v1 to Ironwood (v7), and ends with when GPUs are still the better choice.

## Key takeaways

- The systolic array reads each value from memory once and reuses it thousands of times as it passes through the grid; TPU v1's 256x256 array did 65,536 multiply-accumulates per cycle (92 TOPS at 40 W).
- Over 90 percent of TPU silicon does useful compute, versus roughly 30 percent on a GPU; the price is that it can only do matrix maths well.
- Multiplier area grows with the square of bit width (8-bit is about 64 units, 32-bit about 576), so low precision means many more units per chip; INT8 also cuts a model's memory to a quarter.
- BFloat16 keeps FP32's 8-bit exponent and drops mantissa bits, because neural networks care more about dynamic range than precision; it made 16-bit training stable.
- Double-buffered weights (one tile computing while the next loads) hide memory latency; HBM bandwidth grew from 34 GB/s on v1 to 7.4 TB/s on Ironwood.
- v4 added SparseCores for embeddings and optical circuit switches for reconfigurable pods of 4,096 chips; Ironwood offers 4,614 TFLOPS and 192 GB HBM per chip and targets inference.
- GPUs still win for PyTorch-native work, small batches, mixed graphics workloads, multi-cloud setups and quick prototyping.

## Links

- [An in-depth look at Google's first Tensor Processing Unit](https://cloud.google.com/blog/products/ai-machine-learning/an-in-depth-look-at-googles-first-tensor-processing-unit-tpu) — Google's account of TPU v1: an 8-bit, inference-only chip with 65,536 multiply-add units, 15 to 30 times faster and 30 to 80 times more efficient per watt than contemporary CPUs and GPUs, designed and deployed in 15 months.
- [BFloat16: The secret to high performance on Cloud TPUs](https://cloud.google.com/blog/products/ai-machine-learning/bfloat16-the-secret-to-high-performance-on-cloud-tpus) — Explains the bfloat16 format (FP32's exponent in 16 bits) and mixed-precision training that multiplies in bf16 and accumulates in FP32; tuning reference models for it gave 4 to 47 percent speedups.
- [TPU architecture](https://docs.cloud.google.com/tpu/docs/system-architecture-tpu-vm) — Cloud docs on TensorCores and matrix-multiply units, and on how chips form slices and pods over inter-chip links (a 4x4x4 cube is 64 chips on 16 hosts).
- [Introduction to Cloud TPU](https://docs.cloud.google.com/tpu/docs/intro-to-tpu) — When TPUs fit (matrix-heavy models trained for weeks), why code goes through the XLA compiler, and why tensor dimensions should be multiples of 128 to avoid padding.

## Packages and tools

- [Cloud TPU](https://cloud.google.com/tpu) — Google Cloud's TPU offering, run through Compute Engine or GKE · area: ai-llm
- [XLA](https://openxla.org/xla) — Machine-learning compiler that TPU workloads must go through; PyTorch reaches TPUs via PyTorch/XLA · area: ai-llm

## Worth learning next

- Learn how quantization (INT8, FP8) affects the LLM inference cost and latency you pay for on managed APIs.
- If you run models on GKE, compare TPU and GPU node pools on cost per token for a batch workload.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-googles-tensor-processing-unit
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19b8f02f153e7db0)
