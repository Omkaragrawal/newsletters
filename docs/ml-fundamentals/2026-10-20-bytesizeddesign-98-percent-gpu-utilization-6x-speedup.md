---
title: "98% GPU Utilization and a 6x Speedup Left on the Table"
source: "Byte-Sized Design"
date: 2026-10-20
topic: ml-fundamentals
tags: [gpu, fine-tuning, performance, llm-training, observability]
link: "https://read.bytesizeddesign.com/p/98-percent-gpu-utilization-6x-speedup"
gmail_thread: "1a15a1ed9b535f6c"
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

## Links

- [Reducing Qwen training time by 6x on AI Runtime](https://www.databricks.com/blog/reducing-qwen-training-time-6x-ai-runtime) — The Databricks Engineering source post: it shows how to find training bottlenecks when GPU utilization already looks high, and cuts a full fine-tune of a Qwen 27B model from 7 h 44 min to 1 h 17 min by installing the fused kernels the model supports and packing sequences instead of padding them.

## Packages and tools

- [PyTorch](https://pytorch.org) — Training framework; the job used FSDP2 sharding and activation checkpointing, torch.profiler to trace one step, and the article weighs CUDA graphs, torch.compile and NestedTensor as alternatives. · area: ai-llm
- [Hugging Face Transformers](https://github.com/huggingface/transformers) — Loads Qwen and silently falls back to a slow pure-PyTorch path when the optional fused kernels are missing. · area: ai-llm
- [flash-linear-attention](https://github.com/fla-org/flash-linear-attention) — Fused Triton kernels for linear-attention layers such as Qwen's gated delta network; installing it gave most of the 3.7x gain and it needs 1D packed inputs. · area: ai-llm
- [causal-conv1d](https://github.com/Dao-AILab/causal-conv1d) — Fused CUDA kernel for causal 1D convolutions, the second package that collapsed thousands of small kernel launches. · area: ai-llm
- [Triton](https://github.com/triton-lang/triton) — GPU kernel language and compiler that torch.compile uses to fuse operations. · area: ai-llm
- [FlashAttention](https://github.com/Dao-AILab/flash-attention) — Fused attention kernels; flash_attention_3 showed up at the top of the healthy trace after the fix. · area: ai-llm
- [Hugging Face Kernels](https://github.com/huggingface/kernels) — Library for pulling prebuilt kernels from Hugging Face's Kernel Hub, which can also fall back silently when no build matches your torch and CUDA versions. · area: ai-llm
- [Qwen](https://huggingface.co/Qwen) — Alibaba's open-weight model family; a 27B model was the one being fine-tuned. · area: ai-llm
- [Databricks](https://www.databricks.com) — Data and AI platform whose AI Runtime ran the fine-tuning job. · area: devops-infra

## Worth learning next

- Profiling GPU training and inference workloads, and choosing throughput metrics over utilization
- Pinning CUDA and kernel versions in Docker images for GPU jobs on Kubernetes

## Source

- Issue on the web: https://read.bytesizeddesign.com/p/98-percent-gpu-utilization-6x-speedup
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a15a1ed9b535f6c)
