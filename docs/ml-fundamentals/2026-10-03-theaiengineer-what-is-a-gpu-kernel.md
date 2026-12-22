---
title: "What is a GPU Kernel?"
source: "The AI Engineer"
date: 2026-10-03
topic: ml-fundamentals
tags: [gpu, cuda, pytorch, kernel-fusion, llm-inference]
link: "https://theaiengineer.substack.com/p/what-is-a-gpu-kernel"
gmail_thread: "1a0feb98539aeaa8"
---

## Summary

A lesson from a free hardware and inference course explaining what a GPU kernel is (the small function a GPU runs as thousands of threads for each PyTorch op), why tensor sizes decide which kernel runs and how well it fills the chip, and why kernels mostly wait on memory or on the CPU. It covers fusion, CUDA graphs, three common slow or nondeterministic cases, and teams that wrote their own kernels. Downloadable notebooks are paid.

## Key takeaways

- `nvidia-smi` at 100% only means some kernel was running; a tiny kernel running nonstop reads 100% while most of the chip is idle. Use the PyTorch profiler to see where step time goes.
- Wave quantisation: an A100 has 108 SMs; a matmul with 117 tiles needs a second round where 99 SMs sit idle, so 0.5% more work can nearly double the time.
- Round sizes (vocabulary, hidden size) up to multiples of 64: padding nanoGPT's vocabulary from 50,257 to 50,304 added 0.09% work and trained about 25% faster.
- Small elementwise ops are memory-bound: in BERT they did 0.2% of the arithmetic but took 37% of step time. Fusing them (`torch.compile`) keeps intermediates on chip; two fused `cos` ops run about twice as fast.
- When kernels are tiny, Python launch overhead dominates; CUDA graphs (`torch.compile(mode="reduce-overhead")`) replay a recorded sequence in one launch. Quick test: double the batch; if the step is only 10% slower, overhead is the bottleneck.
- Temperature 0 is not deterministic on a shared server: batch size changes reduction order in cuBLAS, so one prompt sent 1,000 times to a large model gave 80 different answers.
- Custom kernels pay off at scale (Unsloth's Triton kernels about 2x faster fine-tuning, Marlin's 4-bit kernel 10.9x faster than vLLM's plain one on H200), but for most teams the win is choosing sizes and settings.

## Packages and tools

- [PyTorch](https://pytorch.org/) — Deep learning framework; `torch.compile` fuses ops and can capture CUDA graphs, `torch.profiler` records kernel traces. · area: ai-llm
- [Unsloth](https://github.com/unslothai/unsloth) — Fine-tuning library with hand-written Triton kernels. · area: ai-llm
- [Triton](https://github.com/triton-lang/triton) — Python-like language for writing GPU kernels. · area: ai-llm
- [vLLM](https://github.com/vllm-project/vllm) — LLM serving engine that records CUDA graphs at startup and uses the Marlin kernel for 4-bit weights. · area: ai-llm

## Worth learning next

- Reading a PyTorch profiler trace to separate compute, memory and launch overhead
- Why batch-invariant kernels matter for reproducible LLM outputs

## Source

- Issue on the web: https://theaiengineer.substack.com/p/what-is-a-gpu-kernel
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0feb98539aeaa8)
