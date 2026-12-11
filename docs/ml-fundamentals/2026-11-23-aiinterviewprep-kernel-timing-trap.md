---
title: "AI Agent Engineering Interview #51 - The Kernel Timing Trap"
source: "AI Interview Prep"
date: 2026-11-23
topic: ml-fundamentals
tags: [benchmarking, gpu, interview-prep, performance]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-51"
---

## Summary

An interview-style question on why benchmarks of two attention kernels on a shared cloud GPU are noisy and sometimes show the wrong winner. The answer lists five measurement artifacts and their fixes, and argues that a benchmark is an experiment to design, not a stopwatch to repeat.

## Key takeaways

- CUDA is asynchronous: wall-clock timing stops when the CPU queues the kernel; synchronise before stopping the clock or use CUDA events.
- The first iteration pays context init, library loading and autotuning; run and discard warm-up iterations.
- Reusing the same tensors keeps them hot in L2 and flatters memory-bound kernels; flush cache between iterations.
- Shared GPUs and boost clocks drift: interleave A/B runs and report median and p90 over 100+ runs instead of a mean of three.
- Benchmark across the regime that matters (sweep sequence length); at small sizes launch overhead hides the real difference.

## Worth learning next

- Applying the same benchmarking discipline (warm-up, interleaving, percentiles) to Node.js API load tests.
