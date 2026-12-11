---
title: "Cold Start Problems in ML Inference: Serverless GPU Challenges"
source: "System Design Roadmap"
date: 2026-12-11
topic: ai-engineering
tags: [inference, serverless, gpu, cold-start, model-serving]
link: "https://systemdr.systemdrd.com/p/cold-start-problems-in-ml-inference"
---

## Summary
A cold start on a scaled-to-zero GPU endpoint is mostly a data-movement problem, not a container boot. For a 7B model, getting the GPU takes about five seconds. Moving roughly 14 GB of fp16 weights and initializing the engine can push the first token to 40-120 seconds, well past a typical 30-second client timeout. The article splits the cold start into four strictly sequential phases (boot, fetch, load, warm) and notes that every second saved costs either idle money (stay warm) or engineering (make restoring cheaper than initializing).

## Key takeaways
- Boot: schedule the container, attach the GPU, import torch, create the CUDA context. Around 5 s on managed platforms before your code does anything.
- Fetch scales with model size divided by bandwidth: about 14 s from object storage at 1 GB/s, under 4 s from local NVMe, under 1 s from pinned host RAM over PCIe Gen4.
- Load: deserialization and the host-to-device copy matter. A loading-optimized checkpoint format in research loaded 3.6-8.2x faster than PyTorch or Safetensors.
- Warm: vLLM memory profiling for KV-cache sizing, torch.compile and CUDA graph capture. Skip it at startup and the first real request pays for it instead.
- Measure your own per-phase breakdown before assuming which phase dominates.

## Worth learning next
- Weight caching on local NVMe or host RAM and snapshot/restore of GPU processes
- Min-instance and scale-to-zero trade-offs on serverless GPU platforms
- vLLM startup options (CUDA graphs, enforce-eager) and their latency impact
