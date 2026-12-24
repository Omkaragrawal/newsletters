---
title: "The Sequence Radar #787: Rubin, Raises, and Returns: 2026 Starts Fast"
source: "TheSequence"
date: 2026-01-11
topic: ai-engineering
tags: [ai-news, gpu, long-context, agent-evals, reinforcement-learning, ai-research]
link: "https://thesequence.substack.com/p/the-sequence-radar-787-rubin-raises"
gmail_thread: "19bacf999f908bca"
---

## Summary

TheSequence's weekly radar for the first full week of 2026. The editorial groups the week into three stories: NVIDIA's Rubin platform and AMD's rack-scale and on-device chips at CES, roughly $30B of new money for xAI and Anthropic, and the Hong Kong IPOs of MiniMax and Zhipu (z.AI). The research section covers six papers, led by MIT's Recursive Language Models for very long inputs, plus agent training environments, execution-free patch verification and multi-reward RL. The rest is releases (Liquid's LFM2.5, ChatGPT Health) and funding and acquisition news.

## Key takeaways

- Recursive Language Models treat a long prompt as an environment the model explores through a Python REPL, calling itself on pieces; with GPT-5 they beat context compaction and Claude Code on long-context benchmarks at similar cost, and an 8B post-trained model gained 28% over its base.
- Agentic Rubrics have an agent read the repository and write a task-specific checklist, then grade candidate patches against it without running tests, beating other execution-free verifiers on SWE-Bench Verified by 3.5+ points.
- GRPO can give identical advantages to different combinations of several rewards ("reward collapse"); GDPO normalises each reward separately and trains more stably on tool calling and maths.
- VideoAuto-R1 answers first and only reasons when its confidence is low, cutting average output from about 149 to 44 tokens while keeping state-of-the-art accuracy: a reason-when-needed pattern worth copying for cost control.
- NVIDIA now sells the rack (Vera CPU, Rubin GPU, NVLink 6, BlueField-4 and more as one NVL72 system), claiming up to 10x lower cost per inference token than Blackwell; the unit of compute is the rack, not the GPU.
- Small on-device models keep improving: Liquid's LFM2.5 1.2B decodes about 116 tokens/s on a laptop CPU in under 1GB of memory.

## Links

### AI research

- [Recursive Language Models](https://arxiv.org/abs/2512.24601) — MIT proposes letting the model inspect, split and recursively query a long prompt held outside its context; median gains of 26% over compaction and 13% over Claude Code with GPT-5, and RLM-Qwen3-8B nearly matches GPT-5 on three tasks.
- [WebGym](https://arxiv.org/abs/2601.02439) — Open environment of about 300,000 rubric-scored tasks on real websites with an asynchronous rollout system that samples 4-5x faster; RL on it lifts Qwen-3-VL-8B from 26.2% to 42.9% on unseen sites, ahead of GPT-4o and GPT-5-Thinking.
- [Agentic Rubrics as Contextual Verifiers for SWE Agents](https://arxiv.org/abs/2601.04171) — Scale AI's agent-written, repository-aware checklists score patches without execution, reaching 54.2% on SWE-Bench Verified with Qwen3-Coder-30B-A3B under parallel test-time scaling.
- [Token-Level LLM Collaboration via FusionRoute](https://arxiv.org/abs/2601.05106) — A small router picks an expert model per decoding step and adds a trained correction logit; beats sequence-level collaboration, merging and fine-tuning on Llama-3 and Gemma-2 across maths, code and instruction tasks.
- [GDPO](https://arxiv.org/abs/2601.05242) — NVIDIA and HKUST decouple per-reward normalisation in GRPO-style training so distinct reward mixes keep distinct advantages; consistently better than GRPO on tool calling, maths and code reasoning.
- [VideoAuto-R1](https://arxiv.org/abs/2601.05175) — Video model trained to give an answer, then reason and revise, and at inference to reason only when the first answer is low-confidence; about 3.3x shorter responses at state-of-the-art accuracy.

### Tech releases

- [LFM2.5](https://www.liquid.ai/blog/introducing-lfm2-5-the-next-generation-of-on-device-ai) — Liquid AI's open-weight on-device family: 1.2B text models (pretraining raised from 10T to 28T tokens), a 1.6B vision-language and a 1.5B audio model; 86.2 on IFEval for the 1.2B Instruct.
- [ChatGPT Health](https://fidjisimo.substack.com/p/chatgpt-health) — OpenAI's separate, privacy-focused space for health conversations that can link records and apps such as Apple Health and Peloton; waitlist access.

### AI radar

- [a16z raises $15B](https://a16z.com/why-did-we-raise-15b/) — The firm says the new funds equal over 18% of US venture dollars allocated in 2025 and frames the raise around US technology leadership.
- [Allianz and Anthropic partnership](https://www.allianz.com/en/mediacenter/news/media-releases/260109-allianz-and-anthropic-forge-global-partnership.html) — Claude models go into Allianz's internal AI platform, with agents for motor and health claims (humans handle sensitive cases) and logging of every AI decision and data source for audit.
- [OpenAI acqui-hires the Convogo team](https://techcrunch.com/2026/01/08/openai-to-acquire-the-team-behind-executive-coaching-ai-tool-convogo/) — All-stock deal for the three founders to work on OpenAI's AI cloud; the product and IP are not part of it and Convogo shuts down.
- [Snowflake to acquire Observe](https://www.snowflake.com/en/news/press-releases/snowflake-announces-intent-to-acquire-observe-to-deliver-ai-powered-observability-at-enterprise-scale/) — Observe's AI SRE correlates logs, metrics and traces; Snowflake wants cheaper telemetry storage and automated diagnosis inside its data cloud.
- [Gmail AI Inbox](https://techcrunch.com/2026/01/08/gmail-debuts-a-personalized-ai-inbox-ai-overviews-in-search-and-more/) — A to-do and topic view plus natural-language answers over your mail for paid tiers; Help Me Write, thread summaries and suggested replies become free.
- [Spangle AI raises $15M](https://www.businesswire.com/news/home/20260108311127/en/Spangle-AI-Raises-%2415M-Series-A-as-AI-Agents-Reshape-%246.8T-Commerce-Market) — Commerce infrastructure linking AI product discovery to brand storefronts; Series A brings total funding to $21M.
- [Anthropic reportedly raising $10B](https://techcrunch.com/2026/01/07/anthropic-reportedly-raising-10b-at-350b-valuation/) — Round led by Coatue and GIC at a $350B valuation, nearly double the $183B of three months earlier.
- [Articul8 Series B](https://techcrunch.com/2026/01/07/intel-spin-off-articul8-is-halfway-to-70m-ai-funding-round-at-500m-valuation/) — Intel spin-off is past halfway to a $70M round at $500M pre-money, reporting $90M+ contract value from 29 customers.
- [xAI $20B Series E](https://x.ai/news/series-e) — Raise to expand the Colossus cluster; the link now redirects to another domain, so it was not followed. (not read: failed)
- [AMD Ryzen AI Embedded](https://www.amd.com/en/newsroom/press-releases/2026-1-5-amd-introduces-ryzen-ai-embedded-processor-portfol.html) — The linked release introduces Ryzen AI Embedded P100 chips for automotive and industrial edge AI: 4-6 Zen 5 cores, RDNA 3.5 GPU and a 50 TOPS NPU in a 15-54 W range.
- [NVIDIA Rubin platform](https://nvidianews.nvidia.com/news/rubin-platform-ai-supercomputer) — Six co-designed chips sold as NVL72 and NVL8 systems, claiming up to 10x lower inference token cost and 4x fewer GPUs to train MoE models versus Blackwell; partner products in the second half of 2026.
- [OpenAI and SoftBank invest in SB Energy](https://openai.com/index/stargate-sb-energy-partnership/) — $500M each; SB Energy builds and runs a 1.2 GW Stargate data center in Texas.
- [MiniMax Hong Kong IPO](https://www.reuters.com/world/asia-pacific/chinas-ai-startup-minimax-group-raises-619-million-hong-kong-ipo-2026-01-08/) — The Chinese AI company raised $619M and its shares jumped on day one. (not read: failed)
- [Nscale eyes $2B](https://www.bloomberg.com/news/articles/2026-01-08/nvidia-backed-nscale-is-said-to-eye-2-billion-funding-round) — NVIDIA-backed UK GPU cloud is in talks for about $2B, three months after raising over $1.5B.
- [NVIDIA in talks for AI21 Labs](https://www.calcalistech.com/ctechnews/article/rkbh00xnzl) — Reported $2-3B deal aimed mainly at AI21's roughly 200 staff.

## Packages and tools

- [LFM2.5](https://www.liquid.ai/blog/introducing-lfm2-5-the-next-generation-of-on-device-ai) — Open-weight small models for on-device text, vision and audio. · area: ai-llm
- [WebGym](https://arxiv.org/abs/2601.02439) — Open training environment for visual web agents with async rollouts. · area: ai-llm
- [Observe](https://www.observeinc.com/) — AI-powered observability platform being acquired by Snowflake. · area: observability

## Worth learning next

- Read the Recursive Language Models paper and compare it with RAG and context compaction for agents that must read very large logs or codebases.
- Try a reason-when-needed pattern in an LLM feature: answer cheaply first, escalate to a reasoning model only when a confidence check fails, and measure cost.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-radar-787-rubin-raises
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bacf999f908bca)
