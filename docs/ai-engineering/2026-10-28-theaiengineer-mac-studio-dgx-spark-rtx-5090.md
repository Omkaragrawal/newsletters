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

- [Compare GeForce Graphics Cards](https://www.nvidia.com/en-us/geforce/graphics-cards/compare/) — NVIDIA's side-by-side comparison of GeForce generations from the RTX 50 Series back to the GTX 10 Series, with spec tables for CUDA cores, memory, power draw and size.
- [NVIDIA DGX Spark](https://www.nvidia.com/en-us/products/workstations/dgx-spark/) — NVIDIA's product page for DGX Spark, a compact GB10 Grace Blackwell desktop with up to 128 GB of shared memory for running and fine-tuning large models locally, which can be linked in groups of up to four.
- [Mac Studio - Technical Specifications](https://www.apple.com/mac-studio/specs/) — Apple's spec sheet for the M5 Max and M5 Ultra Mac Studio, listing CPU, GPU, memory and storage options plus ports, display support and power needs.
- [First AA-AgentPerf-Local results for an NVIDIA RTX Spark N1X laptop](https://artificialanalysis.ai/articles/nvidia-rtx-spark-agentperf-local) — Artificial Analysis' first local agent benchmark results: an RTX Spark N1X laptop finishes the Qwen3.8 27B workload in 18.7 minutes, close to the DGX Spark and about twice as fast as an M5 Pro MacBook Pro, while the RTX 5090 desktop was fastest on every model that fits in its 32 GB.
- [Comparison of Open Source AI Models](https://artificialanalysis.ai/models/open-source) — Artificial Analysis' leaderboard of open-weights models, comparing intelligence scores, speed, price, context window, parameter count and licence, with filters by model size.
- [unsloth/Qwen3.8-Flash-Next-GGUF](https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF) — Unsloth's GGUF quantisations of Qwen3.8-Flash-Next, an experimental 177B-parameter preview of the Qwen4 architecture, from 1-bit to 16-bit, with benchmarks and run instructions for llama.cpp, Ollama and vLLM.
- [Buy Mac Studio](https://www.apple.com/shop/buy-mac/mac-studio) — Apple's store page for configuring and buying an M5 Max or M5 Ultra Mac Studio, with preset models, monthly payment options and trade-in.
- [2/23/2026 Price Change Announcement](https://forums.developer.nvidia.com/t/2-23-2026-price-change-announcement/361713) — NVIDIA's February 2026 forum notice raising the DGX Spark Founders Edition price from $3,999 to $4,699 because of memory supply constraints, with existing orders keeping the old price.
- [Nvidia debuts $4,999 DGX Spark with half the RAM and storage, amid memory crunch](https://www.theregister.com/systems/2026/10/02/nvidia-debuts-4999-dgx-spark-with-half-the-ram-and-storage-amid-memory-crunch/5300622) — Reports Nvidia's cheaper 64 GB DGX Spark at about $4,999 through partner OEMs, launched after the 128 GB model's price rose to $6,950 on memory costs; same bandwidth and chip, so it suits local inference more than fine-tuning.
- [MSI Gaming GeForce RTX 5090 32G GAMING TRIO OC](https://www.newegg.com/msi-rtx-5090-32g-gaming-trio-oc-geforce-rtx-5090-32gb-graphics-card/p/N82E16814137919) — Newegg's listing for the MSI RTX 5090 32G Gaming Trio OC, showing it out of stock at $7,890 from a third-party seller, with specs such as 21,760 CUDA cores, 575 W power and a 1000 W PSU recommendation.
- [Apple M5 Max for Local LLMs: First Benchmarks vs RTX Pro 6000 and RTX 5090](https://www.hardware-corner.net/m5-max-local-llm-benchmarks-20261233/) — Hardware Corner's early benchmarks of a 128 GB M5 Max MacBook Pro running 120B-class models in MLX at about 55 to 88 tokens per second, much slower than an RTX Pro 6000 or RTX 5090 at prompt processing but able to hold large models on one portable machine.
- [bartowski/Qwen3.8-27B-GGUF](https://huggingface.co/bartowski/Qwen3.8-27B-GGUF) — Bartowski's imatrix GGUF quantisations of Qwen3.8-27B, from a 29 GB Q8_0 down to an 8.9 GB IQ2_XXS, recommending the 17.4 GB Q4_K_M as the usual balance of size and quality.
- [GPT-OSS 120B: Offloading MoE Layers to CPU Boosts RTX 3090 and 5090 Performance](https://www.hardware-corner.net/gpt-oss-offloading-moe-layers/) — Hardware Corner's tests of llama.cpp's --n-cpu-moe flag, which keeps attention on the GPU and moves expert layers to system RAM, lifting gpt-oss-120b from about 3.4 to over 8 tokens per second on an RTX 5090.
- [guide: running gpt-oss with llama.cpp](https://github.com/ggml-org/llama.cpp/discussions/15396) — A llama.cpp community guide to running gpt-oss-20b and gpt-oss-120b locally, with memory needs and llama-server commands for Apple Silicon, NVIDIA, AMD and low-VRAM machines, user benchmarks, and tips such as offloading MoE layers to the CPU.
- [ggml-org/gpt-oss-120b-GGUF](https://huggingface.co/ggml-org/gpt-oss-120b-GGUF) — The ggml-org GGUF build of OpenAI's 117B-parameter gpt-oss-120b in MXFP4, Q8_0 and BF16, with instructions for running it in llama.cpp, Ollama, vLLM and other local tools.
- [NVIDIA RTX PRO 6000 Blackwell Workstation Edition](https://www.nvidia.com/en-us/products/workstations/professional-desktop-gpus/rtx-pro-6000/) — NVIDIA's product page for the RTX PRO 6000 Blackwell workstation card, with 96 GB of GDDR7 and a 600 W power limit, pitched at local inference, agentic AI, data science and rendering.
- [Running Qwen3.8-27B on DGX Spark](https://blog.kubesimplify.com/qwen3-8-27b-on-dgx-spark) — Benchmarks Qwen3.8-27B on a DGX Spark across llama.cpp, Ollama, vLLM and SGLang with setup recipes. Ollama had the fastest single-stream decode at about 26.5 tokens per second, vLLM with NVFP4 led multi-user throughput, and speculative decoding on vLLM hard-rebooted the machine twice under deep-context load.
- [AA-AgentPerf-Local: Benchmarking local AI agents on laptops and workstations](https://artificialanalysis.ai/articles/aa-agentperf-local) — Artificial Analysis introduces its open-source tool that replays recorded agent sessions to time local hardware, finding the RTX 5090 fastest for any model that fits in 32 GB and completion time tracking active parameters more than total size.
- [vLLM on the DGX Spark: Architecture, Configuration, and Local Evaluation](https://vllm.ai/blog/2026-06-01-vllm-dgx-spark) — The vLLM team explains running vLLM on the GB10-based DGX Spark: its unified memory, a Docker deployment with an OpenAI-compatible API, Prometheus metrics and flags for NVFP4 models. A single Spark decoded a 120B NVFP4 model at about 23 tokens per second, and the post stresses validating model, image and flag choices.
- [M5 Ultra Mac Studio Review: The Dream Mac for Local AI Agents](https://www.macstories.net/stories/m5-ultra-mac-studio-review-the-dream-mac-for-local-ai-agents/) — Federico Viticci's MacStories review of a 256 GB M5 Ultra Mac Studio against the M3 Ultra and an RTX 5090 PC, finding its faster prompt processing makes local agents practical, though the 5090 is still quicker.
- [YouTuber Daniel Owen And Club386 Got Their RTX 5090 Connectors Cooked](https://wccftech.com/youtuber-daniel-owen-and-club386-got-their-rtx-5090-connectors-cooked-club386-calls-it-a-flawed-design/) — Wccftech on melted 16-pin power connectors on RTX 5090 cards reported by Club386 and YouTuber Daniel Owen, with Club386 calling the connector a flawed design.
- [Nvidia reportedly insists the RTX 5090 isn't dead despite severe shortages](https://www.tomshardware.com/pc-components/gpus/nvidia-reportedly-insists-the-rtx-5090-isnt-dead-despite-severe-shortages-and-removed-listings-at-multiple-retailers-flagship-gpu-is-missing-from-nvidias-store-and-commands-usd8-500-on-amazon) — Tom's Hardware reports NVIDIA saying the RTX 5090 is not discontinued despite tight supply, while the card is missing from NVIDIA's store and selling for about $8,500 on Amazon through third parties.
- [dgx-spark.md (llama.cpp benches)](https://github.com/ggml-org/llama.cpp/blob/master/benches/dgx-spark/dgx-spark.md) — llama.cpp's benchmark table for an NVIDIA DGX Spark, showing prompt processing and generation speed for models such as gpt-oss 20B and 120B and Qwen3-Coder 30B at different batch sizes and context depths.
- [Mac Studio M5 Max Review: The Best Reason to Run AI Locally](https://tbreak.com/mac-studio-m5-max-review-local-ai/) — tbreak's review of a 128 GB M5 Max Mac Studio, which ran a 65 GB, 120B-parameter model offline and is recommended for buyers who need that much memory and GPU power over a Mac mini.
- [Override macOS Metal VRAM Cap](https://github.com/ivanopcode/devnote-override-macos-metal-vram-cap) — A dev note on raising macOS's default GPU memory cap of about 75% of unified RAM with the iogpu.wired_limit_mb sysctl so bigger local models fit on the GPU, with advice on headroom, checking and reverting.
- [Hard power-off under sustained GPU load at ~90W persists after full platform firmware update](https://forums.developer.nvidia.com/t/hard-power-off-under-sustained-gpu-load-at-90w-persists-after-full-platform-firmware-update/378315) — An NVIDIA forum thread where a DGX Spark hard-powers off under sustained GPU load above about 90 W even after firmware updates; an NVIDIA moderator calls it a known issue and suggests lowering the maximum GPU clock.
- [gb10-clock-cap](https://github.com/agjs/gb10-clock-cap) — A measurement harness for capping GPU clocks on NVIDIA GB10 machines; in the author's vLLM tests a 2200 MHz cap cut peak temperature from 90 C to 78 C and GPU power by about 36% with almost no loss in decode speed.
- [DGX Spark Warranty](https://www.nvidia.com/en-us/support/warranty/dgx-spark/) — NVIDIA's limited warranty for DGX Spark: one year for new units and three months for refurbished ones, US original owners only, void for datacenter or cluster use, with a mandatory arbitration clause.
- [GPU Cloud Pricing](https://www.runpod.io/pricing) — RunPod's pricing page for per-second GPU pods, serverless endpoints, clusters and storage, with example rates such as $4.39 an hour for an H100 SXM.
- [GPU Rental Prices: RunPod vs Vast.ai, Updated Daily](https://www.madebyagents.com/hardware/gpu-rental-prices) — A price index comparing hourly GPU rental rates across RunPod, Vast.ai, DigitalOcean, Vultr and GPU Mart for cards like the H100, A100, RTX 4090 and RTX 5090, with 30-day trends and its method explained.
- [Enverge Spark](https://spark.enverge.ai/) — Enverge's page for renting DGX Spark machines with a GB10 GPU and 128 GB of unified memory by the hour, from $0.85 an hour for one node, with SSH and Docker access.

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
