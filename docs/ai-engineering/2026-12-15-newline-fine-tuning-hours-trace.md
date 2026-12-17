---
title: "Where did your fine-tuning hours go?"
source: "newline"
date: 2026-12-15
topic: ai-engineering
tags: [fine-tuning, gpu, observability, cost-optimization]
link: "https://www.newline.co/@Dipen/common-finetuning-mistakes-that-drain-gpu-resources--a8e5b110"
gmail_thread: "1a279f16eafb622f"
---

## Summary

A fine-tuning job can run far longer than its steady step time suggests, because the GPU stays allocated through evaluation, checkpointing, data loading and synchronization between steps. The email argues for an end-to-end trace that times each phase separately, read alongside throughput, step time, GPU utilization and VRAM, so you change one setting tied to a named phase before renting more hardware.

## Key takeaways

- Give evaluation, checkpointing, data loading and synchronization their own timers: a slow step points back at the training loop, while a long gap between normal steps gives you a named phase to fix.
- FLOP-based duration estimates miss real runtime badly: in a production study of 272 SFT runs (7,382 GPU-hours) they were off by 12.41 hours on average.
- Read throughput and step time together: if both change, inspect the training loop; if steps look normal but runtime grows, look between steps.
- Steady step time with an underused GPU (check `nvidia-smi` utilization with VRAM) means investigate data loading, sync, eval cadence or config overhead before adding GPUs.
- Change one setting per run (for example fewer or smaller eval passes, or checkpoints only where useful) and check that the phase shrank, step time held and the run finished sooner.

## Links

- [Common Fine-Tuning Mistakes That Drain GPU Resources](https://www.newline.co/@Dipen/common-finetuning-mistakes-that-drain-gpu-resources--a8e5b110) — The full newline article behind this email; the public introduction warns that default settings quietly raise GPU-hour bills and advises checking VRAM and throughput in traces first. It has no outbound content links.

## Packages and tools

- [nvidia-smi](https://developer.nvidia.com/nvidia-system-management-interface) — NVIDIA CLI for GPU utilization and memory, read alongside the trace · area: observability
- [Weights & Biases](https://wandb.ai/) — Training dashboard used in the example to see steady step times · area: ai-llm

## Worth learning next

- PyTorch profiler and DataLoader tuning (workers, pinned memory)
- Sequence packing to avoid padding waste
- Cost tracking for GPU jobs on AWS or Kubernetes

## Source

- Issue on the web: https://www.newline.co/@Dipen/common-finetuning-mistakes-that-drain-gpu-resources--a8e5b110
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a279f16eafb622f)
