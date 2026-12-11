---
title: "98% GPU Utilization and a 6x Speedup Left on the Table"
source: "Byte-Sized Design"
date: 2026-10-20
topic: ml-fundamentals
tags: [gpu, fine-tuning, performance, llm-training, observability]
link: "https://read.bytesizeddesign.com/p/98-percent-gpu-utilization-6x-speedup"
---

## Summary

A breakdown of a Databricks write-up in which fine-tuning Qwen 27B with FSDP2 took 7 h 44 min while the GPUs reported 98% utilization. Profiling one training step showed the CPU was slower than the GPU and that each step launched about 269,000 tiny kernels. Installing two fused-kernel packages that the model already supported cut the time to 2 h 05 min (3.7x), and packing batches instead of padding them brought it to 1 h 17 min (6x overall). The same model, data and hardware were used throughout, and utilization stayed at 98% at every stage, which shows the metric is a poor target.

## Key takeaways

- GPU utilization only counts the share of time any kernel is running; a GPU busy with thousands of tiny elementwise kernels looks just as "busy" as one doing large matrix multiplies.
- Profile a single step with `torch.profiler` sorted by self CUDA time; elementwise ops with huge call counts at the top point to a kernel problem, not a need for more GPUs.
- If CPU time per step is higher than GPU time, the GPU is waiting on the host, whatever utilization says.
- The library silently fell back to a slow pure-PyTorch path when the fused kernels were not installed; bake the kernels into the container and fail at startup if the fast path is not loaded.
- Fusing the kernels cut launches per step from 269,448 to 18,060; note that some community kernels only implement the forward pass.
- For fine-tuning, pack examples end to end with position_ids that reset at each example boundary so attention cannot cross examples; this cut batch count by about 36% and removed shape-driven recompiles. Unit-test the mask, because a bug there damages quality silently instead of crashing.
- Show tokens per second, kernel launches per step and CPU vs GPU time on training dashboards alongside utilization.

## Worth learning next

- Profiling GPU training and inference workloads, and choosing throughput metrics over utilization
- Pinning CUDA and kernel versions in Docker images for GPU jobs on Kubernetes
