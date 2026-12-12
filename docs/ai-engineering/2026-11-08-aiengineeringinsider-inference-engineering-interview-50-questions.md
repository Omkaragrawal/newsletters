---
title: "You should never walk into an Inference Engineering interview without knowing these 50 questions"
source: "AI Engineering Insider"
date: 2026-11-08
topic: ai-engineering
tags: [inference, interview-prep, kv-cache, gpu, llm-serving]
link: "https://aiengineeringinsider.substack.com/p/you-should-never-walk-into-an-inference"
gmail_thread: "1a1b95b4842437ac"
---

## Summary
Inference engineering is the work of turning a trained model into a fast, cheap and reliable service. The authors read 20 job postings from 16 companies and gathered candidate interview reports, then published 50 of their 112 questions across 14 categories, each tagged as candidate-reported, vendor-attributed or practice. The questions are free in the post; answers sit in a paid guide. The most common skills in postings were Python, CUDA, PyTorch and vLLM, followed by TensorRT-LLM, Kubernetes and C++.

## Key takeaways
- The KV cache is treated as the scarce resource: expect questions on its size, paging (PagedAttention), sharing and what to do when memory runs out in long conversations.
- Batching design dominates reported system design prompts: synchronous batching on one GPU, continuous-batching schedulers, and avoiding head-of-line blocking with mixed prompt lengths.
- Core concepts to explain cleanly: why decoding is memory-bound, prefill vs decode, TTFT/TPOT/throughput trade-offs, and prefill/decode disaggregation.
- Distributed inference questions cover tensor vs pipeline parallelism, all-reduce patterns and interconnects (NVLink, PCIe, InfiniBand).
- Production questions include weight distribution to worker fleets, tail-latency endpoints, multi-model routing and even debugging a Kubernetes pod stuck in Pending.
- Senior postings describe outcomes ("raise throughput per GPU") rather than tool lists, so prepare stories with numbers.

## Links

- [Groq interview review on Glassdoor](https://www.glassdoor.ca/Interview/Groq-Interview-E2473036-RVW103307190.htm) — Anonymous report from a late-2025 Groq research engineer loop, rated difficult, where unexpected hardware questions came up; cited for Q001 on inference optimisation experience.
- [Every AI engineer interview question you need to know in 2026](https://adilshamim8.medium.com/every-ai-engineer-interview-question-you-need-to-know-in-2026-from-100-real-interviews-b5b7ae4b961a) — Medium roundup drawn from about 100 real interviews, cited for why decoding is memory-bound (Q002) and quantization versus distillation (Q059). (not read: failed)
- [AI engineering interview questions (Outcome School)](https://github.com/amitshekhariitbhu/ai-engineering-interview-questions) — GitHub study guide of AI engineering interview questions across LLM basics, RAG, agents, fine-tuning, evaluation and system design, with answers linked to the maintainer's articles; cited for latency metrics and cost questions.
- [AI inference infrastructure interview prep 2026: vLLM and Triton](https://www.techinterview.org/post/3233475331/ai-inference-infrastructure-interview-prep-2026-vllm-triton/) — Prep guide for inference engineer roles covering batching, KV cache memory, speculative decoding, quantization, parallelism, typical coding and design rounds, hiring companies and pay.
- [NVIDIA interview review on Glassdoor](https://www.glassdoor.sg/Interview/NVIDIA-Interview-E7633-RVW103158258.htm) — Candidate report used for several questions, including KV cache and FlashAttention (Q009), how TensorRT-LLM and vLLM work (Q035), quantization (Q057) and coding rounds (Q097, Q098). (summary from the article)
- [Design efficient transformer inference with a KV cache](https://prachub.com/interview-questions/design-efficient-transformer-inference-with-kv-cache) — PracHub prompt from an ML engineer onsite asking for decoder-only inference with a KV cache; the page shows only the question, no answer.
- [Inference serving interview bank](https://tracker-7ex.pages.dev/10_interview_bank/production/inference-serving/) — Section of an open AI engineering playbook on self-hosted serving: picking between vLLM, TensorRT-LLM, SGLang and TGI, engine internals, tuning, monitoring and debugging.
- [Optimize a CUDA GEMM with tiling and coalescing](https://prachub.com/interview-questions/optimize-cuda-gemm-with-tiling-and-coalescing) — Reported question on the CUDA execution model, memory hierarchy and tiled matrix multiply, used for Q017. (summary from the article)
- [Explain Amdahl's law and GPU matmul optimization](https://prachub.com/interview-questions/explain-amdahl-s-law-and-gpu-matmul-optimization) — Reported question on applying Amdahl's law to GPU matmul speedups, used for Q018. (summary from the article)
- [NVIDIA interview review on Glassdoor (French)](https://fr.glassdoor.ca/Entretien/NVIDIA-Entretien-E7633-RVW4163393.htm) — Candidate report behind Q019, efficient GPU matrix multiplication without shared memory. (summary from the article)
- [NVIDIA inference engineer loop](https://www.datainterview.com/courses/nvidia-inference-engineer/the-loop) — DataInterview lesson on what NVIDIA inference interviews likely cover, built from four job postings and one candidate report with each source rated for reliability, plus a prep plan per posting.
- [How NVIDIA tests CUDA and GPU skills](https://www.techinterview.org/post/3233475452/how-nvidia-tests-cuda-and-gpu-skills/) — Guide to NVIDIA's loop covering coalescing, warp divergence, occupancy, bank conflicts, model parallelism and C++ expectations, with a prep plan around writing and profiling a few kernels in Nsight Compute.
- [AMD GPU kernel developer interview questions on Glassdoor](https://www.glassdoor.ca/Interview/AMD-GPU-Kernel-Developer-AI-Models-Interview-Questions-EI_IE15.0,3_KO4,34.htm) — Reports behind Q027, describing a kernel that reached high tensor core utilisation. (summary from the article)
- [Design and benchmark optimized inference pipelines](https://prachub.com/interview-questions/design-and-benchmark-optimized-inference-pipelines) — Reported prompt for Q028 on designing and benchmarking an inference pipeline. (summary from the article)
- [Implement CUDA tiled matrix multiplication](https://prachub.com/interview-questions/implement-cuda-tiled-matrix-multiplication-and-explain-architecture) — Coding prompt for Q033, an FP32 CUDA matmul kernel with an architecture explanation. (summary from the article)
- [Design an ordered CUDA reduction](https://prachub.com/interview-questions/design-ordered-cuda-reduction) — Prompt for Q034, a deterministic reduction with a fixed summation order. (summary from the article)
- [Implement a KV cache for inference](https://prachub.com/interview-questions/implement-kv-cache-for-inference) — Coding prompt for Q041, adding KV caching to decoder inference. (summary from the article)
- [AI engineering interview questions, company-wise](https://github.com/pallavi-shekhar/ai-engineering-interview-questions-company-wise) — Candidate-reported questions from about 35 companies, from frontier labs to infrastructure firms, sorted by company and topic with recurring questions flagged; cited for chat-history caching and prefill/decode disaggregation.
- [50 LLM and AI engineer interview questions for 2026](https://letsdatascience.com/blog/50-llm-and-ai-engineer-interview-questions-for-2026) — Question set across architecture, RAG, fine-tuning, agents, production and safety with answer guidance, a seniority breakdown and a four-week plan; cited for PagedAttention (Q044).
- [AI engineer interview questions](https://www.aced.io/blog/ai-engineer-interview-questions) — Guide (the original Exponent link now redirects here) to questions reported at labs such as OpenAI and Anthropic, covering serving and batching, RAG and agents, evaluation and behavioural prep; cited for single-GPU batching (Q049) and multimodal uploads (Q107).
- [Anthropic engineering manager interview experience](https://www.jointaro.com/interviews/companies/anthropic/experiences/engineering-manager-seattle-wa-august-1-2025-no-offer-positive-9d853f74/) — Candidate account behind Q050, critiquing a junior developer's batching design. (summary from the article)
- [Together AI engineering interview](https://www.techinterview.org/post/3233475437/together-ai-engineering-interview/) — Guide to Together AI's loop for backend and infrastructure engineers: coding rounds, GPU model-serving system design, CUDA and take-home tracks, behavioural round and prep advice.
- [Explain optimization and tensor vs pipeline parallelism](https://prachub.com/interview-questions/explain-optimization-and-tensor-vs-pipeline-parallelism) — Prompt behind Q058 and Q065 on common optimisations and when to choose each parallelism type. (summary from the article)
- [Design multi-GPU matrix multiplication](https://prachub.com/interview-questions/design-multi-gpu-matrix-multiplication) — Design prompt for Q066. (summary from the article)
- [Fireworks AI interview review on Glassdoor](https://www.glassdoor.co.uk/Interview/Fireworks-AI-Interview-E9514416-RVW101688578.htm) — Report behind Q073 on GPUs, CI/CD, inter-GPU communication and Kubernetes experience. (summary from the article)
- [Design a high-concurrency LLM inference service](https://prachub.com/interview-questions/design-a-high-concurrency-llm-inference-service) — System design prompt for Q081. (summary from the article)
- [Design a GPU inference API](https://www.prachub.com/interview-questions/design-a-gpu-inference-api) — Prompt for Q082, serving several models under latency SLOs. (summary from the article)
- [Design model weight distribution](https://prachub.com/interview-questions/design-model-weight-distribution) — Prompt for Q083, getting large sharded weights to a worker fleet. (summary from the article)
- [CoreWeave interview review on Glassdoor](https://www.glassdoor.ca/Interview/CoreWeave-Interview-E5711823-RVW97131103.htm) — Report behind Q089, debugging a Kubernetes pod stuck in Pending. (summary from the article)
- [Anthropic staff software engineer interview experience](https://www.tryexponent.com/experiences/anthropic-staff-software-engineer-interview-243751) — Account behind Q090, explaining the inference stack and where it fails. (summary from the article)
- [Design a dynamically batched inference API](https://prachub.com/interview-questions/design-a-dynamically-batched-inference-api) — Prompt for Q105, an HTTP API with dynamic batching over a GPU pool. (summary from the article)
- [Design GPU inference request batching](https://prachub.com/interview-questions/design-gpu-inference-request-batching) — Prompt for Q106, low-latency batching and routing across models and versions. (summary from the article)

## Packages and tools

- [CUDA](https://developer.nvidia.com/cuda-toolkit) — NVIDIA's GPU programming platform, the most tested low-level skill in the kernel questions. · area: runtime
- [PyTorch](https://github.com/pytorch/pytorch) — Deep learning framework; several questions ask for a hand-written PyTorch inference loop. · area: ai-llm
- [vLLM](https://github.com/vllm-project/vllm) — LLM serving engine with PagedAttention and continuous batching, among the most requested skills in postings. · area: ai-llm
- [TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM) — NVIDIA's optimised LLM inference library, compared against vLLM in Q051. · area: ai-llm
- [Kubernetes](https://github.com/kubernetes/kubernetes) — Container orchestration for inference fleets, including scheduling and Pending-pod debugging. · area: devops-infra
- [FlashAttention](https://github.com/Dao-AILab/flash-attention) — IO-aware fused attention kernel that candidates are asked to explain. · area: ai-llm
- [Triton](https://github.com/triton-lang/triton) — Python language and compiler for writing GPU kernels, grouped with CUDA in the kernel questions. · area: build-tooling
- [torch.compile](https://docs.pytorch.org/docs/stable/torch.compiler.html) — PyTorch compiler stack (TorchDynamo and TorchInductor) for speeding up model execution. · area: build-tooling
- [Mooncake](https://github.com/kvcache-ai/Mooncake) — KV-cache-centric serving architecture that separates prefill and decode. · area: ai-llm
- [NVIDIA k8s-device-plugin](https://github.com/NVIDIA/k8s-device-plugin) — Kubernetes plugin that exposes GPUs to pods, relevant to GPU scheduling issues. · area: devops-infra

## Worth learning next
- Design an LLM inference API with dynamic batching, backpressure and autoscaling on Kubernetes, as a backend system design exercise.
- Read how vLLM's PagedAttention and continuous batching work, then compare with a simple request queue you would build in Node.js.

## Source

- Issue on the web: https://aiengineeringinsider.substack.com/p/you-should-never-walk-into-an-inference
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1b95b4842437ac)
