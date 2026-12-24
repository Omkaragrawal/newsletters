---
title: "The Sequence Radar #795: The New Inference Kids"
source: "TheSequence"
date: 2026-01-25
topic: ai-engineering
tags: [ai-news, inference-serving, kv-cache, vllm, sglang, ai-research]
link: "https://thesequence.substack.com/p/the-sequence-radar-795-the-new-inference"
gmail_thread: "19bf5106d988e76b"
---

## Summary

TheSequence's weekly radar argues the money in AI is moving from training models to serving them. The editorial uses three funding stories to make the point: Baseten as the hardware and orchestration layer for model serving, and two Berkeley spin-outs, Inferact (vLLM) and RadixArk (SGLang), working at the kernel and KV-cache level. It explains the core trick of each engine, then lists six papers on agentic reasoning, safety probes and RL for reasoning, two small model releases and the week's funding and policy news.

## Key takeaways

- The two big open inference engines optimise different things: vLLM's PagedAttention splits the KV cache into non-contiguous blocks (like OS memory pages) so fragmentation stops limiting batch size, while SGLang's RadixAttention keeps KV blocks in an LRU-style prefix tree and reuses them whenever requests share a prefix.
- Prefix reuse pays off most for agent workloads, where a long, fixed system prompt or few-shot block is sent on every turn; keep that prefix stable and first in the prompt so the engine (or a provider's prompt cache) can skip recomputing it.
- The editorial's framing: in the inference era latency and cost per turn are product quality; an agent that takes 5 seconds or costs $0.10 a turn feels broken or kills the business model.
- Cheap activation probes can stand in for LLM safety classifiers: DeepMind's long-context probes cost over 10,000x less, and a cascade that hands under 10% of queries to Gemini 2.5 Flash beats Flash alone on false negatives at about 1/50th of the cost.
- Small reasoning models now fit on phones: Liquid's LFM2.5-1.2B-Thinking runs in about 900 MB and roughly matches Qwen3-1.7B on reasoning benchmarks.

## Links

### AI research

- [Agentic Reasoning for Large Language Models](https://arxiv.org/abs/2601.12538) — A survey that frames LLMs as agents that plan, act and learn, organised into three layers: single-agent skills, self-improvement through feedback and memory, and multi-agent collaboration; it closes with open problems such as personalisation and governance.
- [Building Production-Ready Probes For Gemini](https://arxiv.org/html/2601.11516v2) — Shows existing activation probes break when inputs move from short to long contexts and proposes MultiMax and rolling-mean attention probes that hold up; the best match Gemini 2.5 Flash and Pro classifiers at a tiny fraction of the cost, and a cascade deferring under 10% of queries to Flash beats Flash alone.
- [Reasoning Models Generate Societies of Thought](https://arxiv.org/html/2601.10825v1) — Argues models like DeepSeek-R1 and QwQ-32B reason better by simulating several internal voices that challenge and reconcile each other; steering a "surprise" feature in DeepSeek-R1-Llama-8B raised Countdown accuracy from 27.1% to 54.8%.
- [Multimodal Reinforcement Learning with Agentic Verifier for AI Agents](https://arxiv.org/html/2512.03438v1) — Microsoft's Argos picks teacher-model or rule-based scorers per sample to grade accuracy, grounding and reasoning, and uses the scores for SFT data curation and GRPO training of Qwen2.5-VL 7B; it reaches 85.3% on CounterCurate versus 61.4% for the base model.
- [Multiplex Thinking](https://arxiv.org/abs/2601.08808) — Samples several candidate tokens per step and merges their embeddings into one continuous token, so the model can keep multiple reasoning paths open without longer sequences; beats discrete chain-of-thought and RL baselines on hard maths from Pass@1 to Pass@1024 with shorter outputs.
- [ToolPRMBench](https://arxiv.org/abs/2601.12294) — Benchmark for process reward models on tool-using agents, built by turning trajectories into single-step cases that pair a correct action with a plausible wrong one, with multi-LLM checks to cut label noise; tool-specialised PRMs look most promising.

### AI tech releases

- [GLM-4.7-Flash](https://x.com/Zai_org/status/2013261304060866758) — Z.ai open-sourced a smaller, faster GLM-4.7 variant aimed at coding and agent tasks. (not read: failed)
- [LFM2.5-1.2B-Thinking](https://www.liquid.ai/blog/lfm2-5-1-2b-thinking-on-device-reasoning-under-1gb) — Liquid AI's 1.2B reasoning model fits in about 900 MB on a phone and decodes about 82 tokens/s on a Snapdragon 8 Elite NPU; it matches or beats Qwen3-1.7B with 40% fewer parameters (87.96 on MATH-500).

### AI radar

- [Baseten funding](https://www.baseten.co/blog/announcing-baseten-150m-series-d/) — The link opens Baseten's earlier $150M Series D post (led by BOND, with CapitalG, IVP and others), not the new $300M round the newsletter describes; the newsletter says NVIDIA put in half of the new round at about a $5B valuation.
- [Investing in Inferact](https://a16z.com/announcement/investing-in-inferact/) — a16z leads the seed for the vLLM maintainers' company, noting vLLM runs on over 400,000 GPUs with 2,000+ contributors; Inferact plans to keep the project open and sell a "universal inference layer".
- [RadixArk spins out of SGLang](https://techfundingnews.com/radixark-sglang-spinoff-400m-valuation-ai-inference/) — SGLang, started in 2023 in Ion Stoica's Berkeley lab, becomes RadixArk at about a $400M valuation (Accel among backers); it keeps SGLang open source, builds the Miles RL framework and will sell hosting.
- [Quadric Series C](https://vcnewsdaily.com/quadric.io/venture-capital-funding/pkwtwdkhgr) — Quadric, which makes inference software for on-device AI chips, closed an oversubscribed $30M round, bringing total funding to $72M.
- [Sequoia to invest in Anthropic](https://www.digitimes.com/news/a20260121PD209/anthropic-startup-openai-funding-investment.html) — Report that Sequoia will back Anthropic despite also holding OpenAI, breaking the usual rule against funding direct rivals. (not read: failed)
- [Bolna seed round](https://www.techinasia.com/news/y-combinator-backed-indian-voice-ai-firm-bolna-nets-6-3m-round) — Bengaluru voice-agent platform raised $6.3M led by General Catalyst; it supports 10+ Indian languages and grew from 1,500 to over 200,000 daily calls since May 2025.
- [LiveKit raises $100M](https://livekit.com/blog/livekit-series-c) — The real-time audio and video infrastructure behind ChatGPT's voice mode raised a new round to grow its platform for voice and multimodal agents. (not read: fetch limit)
- [World Labs funding talks](https://www.bloomberg.com/news/articles/2026-01-23/fei-fei-li-s-ai-startup-world-labs-in-funding-talks-at-5-billion-valuation) — Fei-Fei Li's spatial-intelligence startup is reportedly raising at about a $5B valuation. (not read: paywall)
- [Google AI blog](https://blog.google/technology/ai/) — The link goes to Google's general AI blog index, not a specific post; the newsletter says Gemini now offers free, personalised SAT practice tests with feedback.
- [China preps NVIDIA H200 orders](https://www.bloomberg.com/news/articles/2026-01-23/china-tells-alibaba-top-tech-firms-to-prep-nvidia-h200-orders) — Beijing reportedly told Alibaba and other large firms to prepare orders for NVIDIA's H200. (not read: paywall)
- [Google invests in Sakana AI](https://x.com/SakanaAILabs/status/2014686043711406355) — Sakana AI announced a Google investment and a partnership on smaller models tuned for Japanese. (not read: failed)

## Packages and tools

- [vLLM](https://github.com/vllm-project/vllm) — Open-source LLM inference engine built on PagedAttention; now commercialised by Inferact. · area: ai-llm
- [SGLang](https://github.com/sgl-project/sglang) — Open-source LLM serving framework with RadixAttention prefix caching; now commercialised by RadixArk. · area: ai-llm
- [Baseten](https://www.baseten.co/) — Managed model inference and GPU orchestration platform. · area: ai-llm
- [LiveKit](https://github.com/livekit/livekit) — Open-source real-time audio/video (WebRTC) server used for voice agents. · area: http-networking
- [LFM2.5-1.2B-Thinking](https://www.liquid.ai/blog/lfm2-5-1-2b-thinking-on-device-reasoning-under-1gb) — Liquid AI's open-weight on-device reasoning model under 1 GB. · area: ai-llm
- [GLM-4.7-Flash](https://huggingface.co/zai-org) — Z.ai's open-weight coding and agent model. · area: ai-llm

## Worth learning next

- Read the vLLM PagedAttention and SGLang RadixAttention papers side by side and work out which one suits a chat-agent backend with a long fixed system prompt.
- Measure prompt-cache hit rates in an LLM feature you run: put stable instructions first and per-request data last, then compare latency and cost.
- Look at probe-plus-LLM cascades as a pattern for cheap content moderation in an API.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-radar-795-the-new-inference
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bf5106d988e76b)
