---
title: "What is CUDA?"
source: "The AI Engineer"
date: 2026-09-23
topic: ai-engineering
tags: [cuda, gpu, pytorch, dependency-management, inference]
link: "https://theaiengineer.substack.com/p/what-is-cuda"
gmail_thread: "1a0cbd288bc4f7f0"
---

## Summary

A lesson in a free hardware and inference course explaining CUDA as a layered platform (kernels, graphs, driver, runtime, plus cuBLAS, cuDNN and NCCL) rather than a language, and why nearly every CUDA failure is a version mismatch between two layers. It traces one `torch.matmul` call down to the silicon, explains why the driver is shared while each project brings its own CUDA, lists five failure modes, and assesses rivals (Triton, AMD HIP, Spectral Compute's SCALE). A paid diagnostic script is mentioned but not included.

## Key takeaways

- Two errors, two fixes: `torch.cuda.is_available()` returning False on a healthy GPU usually means the machine's driver is older than the CUDA bundled in the torch wheel (CUDA 13 builds need driver 580+), so update the driver; "no kernel image is available" means the wheel has no code (or PTX) for the GPU's generation (an RTX 5090 is sm_120, stable wheels went up to sm_90), so install a build for that chip.
- `model.cuda()` can succeed on an unsupported card because allocation needs no compiled kernel; the crash waits for the first real kernel launch.
- The torch wheel ships its own CUDA runtime and libraries; the system toolkit in `/usr/local/cuda` is not what torch uses, so reinstalling it fixes nothing.
- The "CUDA Version" in `nvidia-smi` is the newest CUDA the driver can serve (a ceiling), not what is installed; `nvcc --version` and `torch.version.cuda` disagreeing is normal.
- Pinned builds rot: PyTorch 2.12 dropped its CUDA 12.8 (cu128) builds in April 2026, so pipelines pinned to them silently stopped getting updates.
- General lesson: find the single shared, system-wide component in a stack; it sets the ceiling for everything above it, and mismatches are fixed by moving the ceiling or the thing that outgrew it.
- CUDA's moat is the library shelf (cuBLAS, cuDNN, NCCL) more than the compiler: SCALE beat HIP on 10 of 14 workloads, yet 21 of 44 projects in its own matrix, including PyTorch and vLLM, fail on every target.

## Links

- [What is CUDA?](https://theaiengineer.substack.com/p/what-is-cuda) — The lesson itself, with figures of the six-hop call path and the version matrix (not read: from issue text).
- What is Quantization?, What Does NVIDIA Actually Do?, What is Inference? — related lessons in the same course (not read: from issue text; only redirect links in the email).

## Packages and tools

- [PyTorch](https://pytorch.org/) — Framework whose wheels bundle a CUDA runtime and must match driver and GPU generation · area: ai-llm
- [Triton](https://github.com/triton-lang/triton) — OpenAI's Python-like GPU kernel language used by torch.compile · area: ai-llm
- [cuBLAS](https://developer.nvidia.com/cublas) — NVIDIA's matrix math library that most matmuls end up in · area: ai-llm
- [cuDNN](https://developer.nvidia.com/cudnn) — NVIDIA's neural-network layer library · area: ai-llm
- [NCCL](https://developer.nvidia.com/nccl) — NVIDIA's library for moving data between GPUs · area: ai-llm
- [HIP](https://rocm.docs.amd.com/projects/HIP/en/latest/) — AMD's CUDA-like porting interface in ROCm · area: ai-llm
- [SCALE](https://scale-lang.com/) — Spectral Compute's compiler that rebuilds unchanged CUDA for AMD GPUs · area: ai-llm
- [vLLM](https://github.com/vllm-project/vllm) — Serving engine named among projects that fail under SCALE · area: ai-llm

## Worth learning next

- Pin driver, CUDA wheel tag and GPU generation together in your GPU container images and check them at start-up.
- Read a simple CUDA kernel's grid/block indexing to understand what Triton and torch.compile generate.

## Source

- Issue on the web: https://theaiengineer.substack.com/p/what-is-cuda
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0cbd288bc4f7f0)
