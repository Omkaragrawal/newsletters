---
title: "Why AI Needs GPUs and TPUs: The Hardware Behind LLMs"
source: "ByteByteGo"
date: 2026-01-19
topic: ml-fundamentals
tags: [gpu, ai-hardware, memory-bandwidth, inference, llm]
link: "https://blog.bytebytego.com/p/why-ai-needs-gpus-and-tpus-the-hardware"
gmail_thread: "19bd71c1bf56204b"
---

## Summary

Explains why LLMs run on GPUs and TPUs rather than CPUs. Neural networks are mostly independent multiply-adds (matrix multiplication), which favour massive parallelism, while CPUs spend their transistors on branch prediction, out-of-order execution and caches that this workload barely uses. The bigger limit is the memory wall: each generated token needs every weight read from memory, so bandwidth often decides LLM speed. The article then covers GPU design (SIMT warps, Tensor Cores, mixed precision, HBM), Google's TPU systolic arrays and bfloat16, and what this means for training versus inference.

## Key takeaways

- Token generation is usually memory-bandwidth bound, not compute bound: a 70B-parameter model in 16-bit takes about 140 GB, and all of it is read for every token.
- One forward pass of a 70B model is over 140 trillion floating-point operations; a 4,096-token context gives over 16 million attention pairs per layer.
- GPUs trade complex control for arithmetic: 32-thread warps share one instruction decoder, and an H100 has nearly 17,000 simple cores at 1-2 GHz versus 16-64 complex CPU cores at 3-6 GHz.
- Tensor Cores do a 4x4 matrix multiply-accumulate per cycle (64 operations) and take FP16/BF16 inputs while accumulating in FP32.
- HBM stacks DRAM dies next to the GPU on an interposer; the H100 reaches about 3,350 GB/s, over 20x a CPU, enough for 20+ tokens per second on a 140 GB model.
- TPUs use a 256x256 systolic array (65,536 units) where weights stay put and partial sums flow between neighbours, avoiding DRAM reads that cost about 200x the energy of a multiply; Google cites 30-80x better performance per watt than CPUs.
- bfloat16 keeps FP32's 8-bit exponent (range) with a 7-bit mantissa, because networks tolerate low precision but need wide range.
- Training memory is roughly 16-20x the parameter count (weights, gradients, optimizer state; Llama 3.1 405B used 16,000 80 GB H100s), inference needs far less, and batching amortises weight loads so single requests underuse the hardware.

## Worth learning next

- Why batching and KV caching dominate LLM serving cost (continuous batching in vLLM).
- Quantisation (INT8/INT4) as a way to cut memory traffic per token.

## Source

- Issue on the web: https://blog.bytebytego.com/p/why-ai-needs-gpus-and-tpus-the-hardware
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bd71c1bf56204b)
