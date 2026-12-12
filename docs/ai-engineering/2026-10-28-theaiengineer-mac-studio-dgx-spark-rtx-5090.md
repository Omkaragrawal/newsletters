---
title: "Mac Studio vs DGX Spark vs RTX 5090"
source: "The AI Engineer"
date: 2026-10-28
topic: ai-engineering
tags: [local-llms, llm-inference, gpu, memory-bandwidth, quantization]
link: "https://theaiengineer.substack.com/p/mac-studio-vs-dgx-spark-vs-rtx-5090"
gmail_thread: "1a17fcbf2cc01557"
---

## Summary

A buying guide for running coding models locally that reduces the decision to memory. Memory size decides whether a model runs at all (if the weights spill to system RAM, even the fastest card crawls), memory bandwidth decides decode speed, compute decides prompt-processing speed, and software (CUDA/vLLM vs MLX) decides portability to company servers. With October 2026 prices it compares an RTX 5090 desktop (32 GB, very fast), a 128 GB Mac Studio (cheapest way to hold ~100 GB models) and a 128 GB DGX Spark (the CUDA option), and ends with a rent-vs-buy break-even.

## Key takeaways

- Size first: at 4 bits, a model needs a little over 0.5 GB per billion parameters (a 27B model is ~17 GB). gpt-oss-120b (63.4 GB) on a 32 GB RTX 5090 ran at 3.4 tok/s with half the weights in system RAM; a 96 GB card with the same bandwidth ran it at 196 tok/s.
- Decode speed is capped near memory bandwidth / bytes read per token: a dense 17 GB model on the Spark's 273 GB/s caps around 16 tok/s (11.6 measured). MoE models read only active experts, and speculative decoding lets one weight read verify several drafted tokens, lifting effective speed above the cap.
- Prefill is compute-bound: after a large tool output, the RTX 5090 paused ~2 s before writing while a laptop-class Mac paused up to 39 s. In the measured coding sessions, prefill was 22-41% of time and decode the rest.
- Session time ~ tokens written / decode speed + new prompt tokens / prefill speed; tools like Ollama, llama.cpp and MLX print both rates.
- Gotchas: macOS gives the GPU only ~75% of unified memory by default (`sudo sysctl iogpu.wired_limit_mb=...` raises it until reboot); vLLM runs only on the NVIDIA boxes, so MLX setups must be redone for production; some Sparks shut down under sustained load.
- Rent before buying: at ~$0.69/h for a rented RTX 5090 or ~$0.75/h for a Spark, the purchase price buys roughly 13-23 months of 24/7 rental; measure your model on rented hardware first.

## Links

- [Compare GeForce Graphics Cards](https://www.nvidia.com/en-us/geforce/graphics-cards/compare/) — NVIDIA's spec comparison for GeForce cards, the source for the RTX 5090's 32 GB and memory bandwidth. (summary from the article)
- [NVIDIA DGX Spark](https://www.nvidia.com/en-us/products/workstations/dgx-spark/) — Product page for the DGX Spark desk-side system with 128 GB of unified memory. (summary from the article)
- [Mac Studio - Technical Specifications](https://www.apple.com/mac-studio/specs/) — Apple's spec sheet for Mac Studio memory and chip options. (summary from the article)
- [First AA-AgentPerf-Local results for an NVIDIA RTX Spark N1X laptop](https://artificialanalysis.ai/articles/nvidia-rtx-spark-agentperf-local) — Artificial Analysis benchmark of a local coding agent on an RTX Spark laptop. (summary from the article)
- [Comparison of Open Source AI Models](https://artificialanalysis.ai/models/open-source) — Artificial Analysis leaderboard of open-weight models, used to pick which models are worth running locally. (summary from the article)
- [unsloth/Qwen3.8-Flash-Next-GGUF](https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF) — Quantised GGUF builds of Qwen3.8-Flash-Next, with file sizes per quantisation level. (summary from the article)
- [Buy Mac Studio](https://www.apple.com/shop/buy-mac/mac-studio) — Apple store configurator, the source for Mac Studio prices. (summary from the article)
- [2/23/2026 Price Change Announcement](https://forums.developer.nvidia.com/t/2-23-2026-price-change-announcement/361713) — NVIDIA developer forum notice of a DGX Spark price change. (summary from the article)
- [Nvidia debuts $4,999 DGX Spark with half the RAM and storage, amid memory crunch](https://www.theregister.com/systems/2026/10/02/nvidia-debuts-4999-dgx-spark-with-half-the-ram-and-storage-amid-memory-crunch/5300622) — The Register on a cheaper DGX Spark model with half the memory and storage, launched during a memory shortage. (not read: paywall)
- [MSI Gaming GeForce RTX 5090 32G GAMING TRIO OC](https://www.newegg.com/msi-rtx-5090-32g-gaming-trio-oc-geforce-rtx-5090-32gb-graphics-card/p/N82E16814137919) — Retail listing used as the RTX 5090 street price. (summary from the article)
- [Apple M5 Max for Local LLMs: First Benchmarks vs RTX Pro 6000 and RTX 5090](https://www.hardware-corner.net/m5-max-local-llm-benchmarks-20261233/) — Hardware Corner benchmarks comparing M5 Max decode and prefill speed against NVIDIA cards. (summary from the article)
- [bartowski/Qwen3.8-27B-GGUF](https://huggingface.co/bartowski/Qwen3.8-27B-GGUF) — Quantised GGUF builds of Qwen3.8-27B, the dense model behind the 17 GB example. (summary from the article)
- [GPT-OSS 120B: Offloading MoE Layers to CPU Boosts RTX 3090 and 5090 Performance](https://www.hardware-corner.net/gpt-oss-offloading-moe-layers/) — Tests of running gpt-oss-120b on 24 to 32 GB cards by offloading expert layers to system RAM. (summary from the article)
- [guide: running gpt-oss with llama.cpp](https://github.com/ggml-org/llama.cpp/discussions/15396) — llama.cpp discussion with setup steps and speed numbers for gpt-oss across hardware. (summary from the article)
- [ggml-org/gpt-oss-120b-GGUF](https://huggingface.co/ggml-org/gpt-oss-120b-GGUF) — The GGUF build of gpt-oss-120b, about 63 GB. (summary from the article)
- [NVIDIA RTX PRO 6000 Blackwell Workstation Edition](https://www.nvidia.com/en-us/products/workstations/professional-desktop-gpus/rtx-pro-6000/) — Product page for the 96 GB workstation card used as the "same bandwidth, more memory" comparison. (summary from the article)
- [Running Qwen3.8-27B on DGX Spark](https://blog.kubesimplify.com/qwen3-8-27b-on-dgx-spark) — Benchmarks Qwen3.8-27B on a DGX Spark across llama.cpp, Ollama, vLLM and SGLang with setup recipes. Ollama had the fastest single-stream decode at about 26.5 tokens per second, vLLM with NVFP4 led multi-user throughput, and speculative decoding on vLLM hard-rebooted the machine twice under deep-context load.
- [AA-AgentPerf-Local: Benchmarking local AI agents on laptops and workstations](https://artificialanalysis.ai/articles/aa-agentperf-local) — Artificial Analysis' method for timing real coding-agent sessions on local machines, which splits time into prefill and decode. (summary from the article)
- [vLLM on the DGX Spark: Architecture, Configuration, and Local Evaluation](https://vllm.ai/blog/2026-06-01-vllm-dgx-spark) — The vLLM team explains running vLLM on the GB10-based DGX Spark: its unified memory, a Docker deployment with an OpenAI-compatible API, Prometheus metrics and flags for NVFP4 models. A single Spark decoded a 120B NVFP4 model at about 23 tokens per second, and the post stresses validating model, image and flag choices.
- [M5 Ultra Mac Studio Review: The Dream Mac for Local AI Agents](https://www.macstories.net/stories/m5-ultra-mac-studio-review-the-dream-mac-for-local-ai-agents/) — MacStories' review of the M5 Ultra Mac Studio for local agents. (summary from the article)
- [YouTuber Daniel Owen And Club386 Got Their RTX 5090 Connectors Cooked](https://wccftech.com/youtuber-daniel-owen-and-club386-got-their-rtx-5090-connectors-cooked-club386-calls-it-a-flawed-design/) — Report of melted RTX 5090 power connectors, one of the card's risks. (summary from the article)
- [Nvidia reportedly insists the RTX 5090 isn't dead despite severe shortages](https://www.tomshardware.com/pc-components/gpus/nvidia-reportedly-insists-the-rtx-5090-isnt-dead-despite-severe-shortages-and-removed-listings-at-multiple-retailers-flagship-gpu-is-missing-from-nvidias-store-and-commands-usd8-500-on-amazon) — Tom's Hardware on RTX 5090 shortages and inflated prices. (summary from the article)
- [dgx-spark.md (llama.cpp benches)](https://github.com/ggml-org/llama.cpp/blob/master/benches/dgx-spark/dgx-spark.md) — llama.cpp's benchmark table for many models on the DGX Spark. (summary from the article)
- [Mac Studio M5 Max Review: The Best Reason to Run AI Locally](https://tbreak.com/mac-studio-m5-max-review-local-ai/) — tbreak's review of the M5 Max Mac Studio for local AI. (summary from the article)
- [Override macOS Metal VRAM Cap](https://github.com/ivanopcode/devnote-override-macos-metal-vram-cap) — A note on raising macOS's default GPU memory limit with sysctl iogpu.wired_limit_mb. (summary from the article)
- [Hard power-off under sustained GPU load at ~90W persists after full platform firmware update](https://forums.developer.nvidia.com/t/hard-power-off-under-sustained-gpu-load-at-90w-persists-after-full-platform-firmware-update/378315) — NVIDIA forum thread on DGX Spark units shutting down under sustained load. (summary from the article)
- [gb10-clock-cap](https://github.com/agjs/gb10-clock-cap) — A community tool that caps GB10 GPU clocks to work around the Spark shutdowns. (summary from the article)
- [DGX Spark Warranty](https://www.nvidia.com/en-us/support/warranty/dgx-spark/) — NVIDIA's warranty terms for the DGX Spark. (summary from the article)
- [GPU Cloud Pricing](https://www.runpod.io/pricing) — RunPod's hourly GPU rental prices, used in the rent-vs-buy maths. (summary from the article)
- [GPU Rental Prices: RunPod vs Vast.ai, Updated Daily](https://www.madebyagents.com/hardware/gpu-rental-prices) — A daily-updated comparison of GPU rental prices. (summary from the article)
- [Enverge Spark](https://spark.enverge.ai/) — A service that rents DGX Spark machines by the hour. (summary from the article)

## Packages and tools

- [llama.cpp](https://github.com/ggml-org/llama.cpp) — C/C++ local inference engine for GGUF models, used for many of the benchmarks. · area: ai-llm
- [MLX](https://github.com/ml-explore/mlx) — Apple's array framework for Apple silicon, the fast path on a Mac but not portable to company servers. · area: ai-llm
- [vLLM](https://github.com/vllm-project/vllm) — High-throughput serving engine that runs on the NVIDIA boxes, matching production setups. · area: ai-llm
- [Ollama](https://ollama.com/) — Local model runner that prints prefill and decode rates. · area: ai-llm
- [SGLang](https://github.com/sgl-project/sglang) — Serving engine named among CUDA-side options. · area: ai-llm
- [TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM) — NVIDIA's optimised LLM inference library, named among CUDA-side options. · area: ai-llm
- [CUDA](https://developer.nvidia.com/cuda-toolkit) — NVIDIA's GPU platform; the deciding software factor for portability to company servers. · area: ai-llm
- [gb10-clock-cap](https://github.com/agjs/gb10-clock-cap) — Community script that caps DGX Spark GPU clocks to avoid shutdowns under load. · area: devops-infra
- [Hugging Face Hub](https://huggingface.co/) — Model hosting where the GGUF builds used in the tests live. · area: ai-llm
- [RunPod](https://www.runpod.io/) — GPU cloud used for the rental price comparison. · area: devops-infra
- [Vast.ai](https://vast.ai/) — GPU rental marketplace in the price comparison. · area: devops-infra
- [Enverge](https://spark.enverge.ai/) — Hourly DGX Spark rental service. · area: devops-infra

## Worth learning next

- Capacity maths for self-hosted inference: weights + KV cache per concurrent request, and how MoE changes bandwidth needs.
- vLLM vs Ollama vs llama.cpp for serving an internal coding model to a team.

## Source

- Issue on the web: https://theaiengineer.substack.com/p/mac-studio-vs-dgx-spark-vs-rtx-5090
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a17fcbf2cc01557)
