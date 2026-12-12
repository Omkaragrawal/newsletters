---
title: "AI Agent Engineering Interview #51 - The Kernel Timing Trap"
source: "AI Interview Prep"
date: 2026-11-23
topic: ml-fundamentals
tags: [benchmarking, gpu, interview-prep, performance]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-51"
gmail_thread: "1a208783a81c8fbe"
---

## Summary

An interview-style question on why benchmarks of two attention kernels on a shared cloud GPU are noisy and sometimes show the wrong winner. The answer lists five measurement artifacts and their fixes, and argues that a benchmark is an experiment to design, not a stopwatch to repeat.

## Key takeaways

- CUDA is asynchronous: wall-clock timing stops when the CPU queues the kernel; synchronise before stopping the clock or use CUDA events.
- The first iteration pays context init, library loading and autotuning; run and discard warm-up iterations.
- Reusing the same tensors keeps them hot in L2 and flatters memory-bound kernels; flush cache between iterations.
- Shared GPUs and boost clocks drift: interleave A/B runs and report median and p90 over 100+ runs instead of a mean of three.
- Benchmark across the regime that matters (sweep sequence length); at small sizes launch overhead hides the real difference.
- triton.testing.do_bench flushes L2 for you, and FlashAttention's reported 8-9x speedup only shows up at longer sequence lengths.

## Links

- [AI Agent Engineering Interview #51 - The Kernel Timing Trap](https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-51) — The post itself, read from the email. It lists five ways GPU kernel benchmarks go wrong (timing the asynchronous launch, cold-start costs, a hot L2 cache, noisy neighbours and clock drift, and testing only short sequences) and gives a fix for each, ending with the advice to report a distribution and treat gaps below the noise floor as no result. It has no outbound links.

## Packages and tools

- [PyTorch](https://github.com/pytorch/pytorch) — Python deep learning framework with GPU tensors; the issue recommends torch.cuda.synchronize() or CUDA events before reading the clock when timing kernels. · area: ai-llm
- [Triton](https://github.com/triton-lang/triton) — Language and compiler for writing GPU kernels; its triton.testing.do_bench helper flushes the L2 cache between benchmark iterations. · area: ai-llm
- [CUDA Toolkit](https://developer.nvidia.com/cuda-toolkit) — NVIDIA's GPU programming platform; the issue notes that kernel launches are asynchronous and that CUDA events give GPU-side timing. · area: runtime
- [FlashAttention](https://github.com/Dao-AILab/flash-attention) — Fast, memory-efficient exact attention kernels (FlashAttention, FlashAttention-2, and a newer FlashAttention-4 for Hopper and Blackwell GPUs); the issue says its large speedup only appears as sequence length grows, so benchmarks should sweep lengths. · area: ai-llm

## Worth learning next

- Applying the same benchmarking discipline (warm-up, interleaving, percentiles) to Node.js API load tests.

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-51
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a208783a81c8fbe)
