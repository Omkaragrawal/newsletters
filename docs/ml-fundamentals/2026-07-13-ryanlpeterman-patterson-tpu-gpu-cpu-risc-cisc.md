---
title: "Turing Award Winner: TPUs vs GPUs vs CPUs, Computer Architecture, RISC vs CISC | David Patterson"
source: "The Peterman Pod"
date: 2026-07-13
topic: ml-fundamentals
tags: [ai-hardware, computer-architecture, tpu, gpu, moores-law, career-advice]
link: "https://www.developing.dev/p/turing-award-winner-tpu-vs-gpu-vs"
gmail_thread: "19f5ba147b51025f"
---

## Summary

Ryan Peterman interviews David Patterson (Turing Award winner, co-author of the classic architecture textbooks with John Hennessy, now at Google), and the email carries the full transcript. Patterson explains the 1980s RISC versus CISC debate and how RISC won through ARM, the role of compilers, how the end of Dennard scaling around 2005 forced multicore and the slowdown of Moore's law pushed the industry to domain-specific chips. He then contrasts CPUs, GPUs (highly multithreaded graphics engines made programmable by CUDA) and TPUs (a giant matrix-multiply unit, software-managed memory instead of caches, and the bfloat16 format), and discusses MLPerf and why NVIDIA's real moat is its tuned libraries. The last third is career and life advice: family first, choose happiness over wealth, block time for important but non-urgent work, and finish things rather than start them.

## Key takeaways

- RISC needed about 30% to 40% more instructions than CISC but each ran 4 to 5 times faster, for a net 3x to 4x speedup; today about 99% of processors are RISC (ARM in phones, Apple Macs, and growing in the cloud), and x86 survives partly by translating its instructions into RISC-like micro-ops in hardware.
- Compilers made RISC work: they rarely used the complex CISC instructions, often found separate simple instructions faster, and RISC added 32 registers to make register allocation easy.
- When Dennard scaling ended (around 2005) chips could no longer get faster without overheating, so the industry went multicore, and when Moore's law slowed (about 2015) it went to domain-specific architectures, which happened to coincide with deep learning.
- The first TPU dropped caches (the software knows when it needs memory), centred the chip on a huge matrix-multiply unit and used bfloat16 (wider exponent, fewer fraction bits, because ML needs range more than precision); it was reported as about 30x better at inference than contemporary GPUs and 80x better than CPUs.
- Moore's law is over in the strict sense (SRAM barely shrinks, DRAM density gains slowed from 4x every three years to about one step a decade); gains now come from packaging two full-reticle dies together, narrower number formats (8-bit and 4-bit) and bigger matrix units.
- Benchmarks like MLPerf measure the architecture plus its hand-tuned libraries, which favours NVIDIA's large library teams; the "CUDA moat" is as much the libraries as the language.
- Career advice: block time for important but non-urgent work (he notes managers booked every half hour all week have no time to think), and judge yourself by what you finish, not what you start.

## Links

- The episode's YouTube, Spotify and Apple Podcasts links, the guest's homepage and the earlier Bjarne Stroustrup episode are only linked through tracking redirects in the email. (not read: failed)

## Packages and tools

- [MLPerf (MLCommons)](https://mlcommons.org/benchmarks/) — Industry benchmark suite for ML training and inference hardware, modelled on SPEC CPU. · area: ai-llm
- [CUDA](https://developer.nvidia.com/cuda-toolkit) — NVIDIA's C-like language and toolkit for programming its multithreaded GPUs. · area: ai-llm

## Worth learning next

- The Hennessy and Patterson textbook chapters on domain-specific architectures and the TPU, to understand why AI inference cost is mostly about memory bandwidth and matrix units.
- Number formats for ML (FP32, bfloat16, FP8, FP4) and what quantization changes for serving costs.

## Source

- Issue on the web: https://www.developing.dev/p/turing-award-winner-tpu-vs-gpu-vs
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f5ba147b51025f)
