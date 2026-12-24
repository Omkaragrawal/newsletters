---
title: "The Sequence Radar - Issue 919: Last Week in AI: Stripe Wants to Own the Token Economy"
source: "TheSequence"
date: 2026-08-23
topic: ai-engineering
tags: [model-routing, ai-industry, agent-skills, reinforcement-learning, ai-news]
link: "https://thesequence.substack.com/p/the-sequence-radar-issue-919-last"
gmail_thread: "1a02e55df769d782"
---

## Summary

TheSequence's weekly radar argues that the week's biggest AI story was Stripe agreeing to buy OpenRouter, the gateway that routes requests across hundreds of models: picking which model handles each request is turning into a cost and finance decision. Ramp's Router.com, Etched's inference-chip round and DeepSeek's first vision model are read as layers of one "token economy" stack (intelligence, compute, routing, metering). The research section covers agent-training environments (EnvHarness), a harness-based agentic RL framework (Agent Lightning v1.0), automated discovery of open math problems, an agent that evolves GPU attention kernels (AVO), a PTX kernel benchmark, and a study of when agent skills help. Ten funding and revenue items close the issue.

## Key takeaways

- Model routing is becoming a standard primitive: route each request to the cheapest model that clears a quality bar, with price, latency and reliability as inputs. Stripe buying OpenRouter (400+ models, 80+ providers, reported about $7.5B) and Ramp launching Router.com make the gateway layer a place where engineering and cost control meet.
- Agent skills mostly work as procedural anchors that keep execution on track, not as a way to inject missing facts; they fail when retrieval from a large skill pool picks the wrong one or when guidance is applied in a context it wasn't written for. So keep skill catalogs small and precise.
- Harness-based RL trains an agent inside the same harness it is deployed with: Agent Lightning v1.0 does this in about 3,500 lines and lifted a coding agent's SWE-bench score by 14.6%, dealing with retokenization and variable sample counts.
- Agents can now beat expert kernels: NVIDIA's AVO ran a coding agent as the mutation step of evolutionary search for 7 days and produced Blackwell attention kernels faster than cuDNN and FlashAttention-4.
- Customising environments instead of rebuilding them: EnvHarness wraps static simulators with plug-ins that change starting states, rules or task chains, and EnvRigger generates wrappers aimed at an agent's observed weaknesses.

## Links

### AI research

- [EnvHarness: Awakening Static Worlds for Agent Learning](https://arxiv.org/abs/2608.19880) — Google Cloud AI Research and university co-authors add a plug-in layer that alters environments without touching simulators or verifiers, plus EnvRigger to target an agent's weaknesses. (not read: fetch limit)
- [Agent Lightning v1.0: Towards Harnessed Agentic RL](https://arxiv.org/abs/2608.17528) — Microsoft's lightweight framework where the deploy-time harness runs the interaction loop during RL post-training; +14.6% on SWE-bench for a coding agent. (not read: fetch limit)
- [The Problem Is the Problem: Towards Scalable Mathematical Discovery](https://arxiv.org/abs/2608.16977) — CMU and Anysphere's Find, Attempt, Recommend pipeline mines open conjectures from combinatorics papers, recovering thousands of open problems and 77 publishable results. (not read: fetch limit)
- [AVO: Agentic Variation Operators for Autonomous Evolutionary Search](https://arxiv.org/abs/2603.24517) — NVIDIA replaces mutation in evolutionary search with a coding agent that plans, edits, tests and debugs; its attention kernels beat cuDNN and FlashAttention-4 on Blackwell. (not read: fetch limit)
- [PTXBench: Benchmark and Adapt LLMs for GPU Kernel Optimization with Architecture-specific PTX](https://arxiv.org/abs/2608.17379) — A benchmark for writing optimised PTX kernels; fine-tuning on execution feedback helps, but results vary across hardware and harder workloads. (not read: fetch limit)
- [Demystifying Agent Skills: Why They Work-Until They Don't](https://arxiv.org/abs/2608.14036) — Contrastive trajectory analysis shows skills stabilise procedure rather than add knowledge, and fail through poor retrieval or misapplication. (not read: fetch limit)

### AI tech releases

- [DeepSeek-V4-Flash-Vision-Exp](https://api-docs.deepseek.com/news/news260821) — DeepSeek's experimental open multimodal model that reasons over images and screenshots. (not read: fetch limit)
- [Sonic 3.6](https://cartesia.ai/blog/sonic-3.6/) — Cartesia's streaming text-to-speech model, which the issue says leads the voice leaderboards. (not read: fetch limit)

### AI news

- [Stripe agrees to acquire OpenRouter](https://stripe.com/newsroom/news/stripe-agrees-to-acquire-openrouter) — Stripe's announcement of buying the model-routing gateway, framed around optimising token routing and usage. (not read: fetch limit)
- [Micro1 hits a $500M gross run rate](https://techcrunch.com/?p=3155270) — Expert-generated training data demand took Micro1 from $100M to $500M gross run rate in eight months, keeping roughly 60 to 70% as net. (not read: fetch limit)
- [Etched raises $700M at a $21B valuation](https://techcrunch.com/2026/08/18/etcheds-valuation-doubles-to-21b-in-a-month/) — Jane Street led the round after testing the hardware and became the first customer for Etched's inference rack. (not read: fetch limit)
- [Anthropic's revenue run rate passes $65B](https://axios.com/2026/08/17/anthropic-revenue-run-rate-ipo-openai) — Annualised run rate at end of July, up about sevenfold from year-end, with preliminary Q2 revenue above $11.5B ahead of an expected IPO. (not read: fetch limit)
- [Ramp launches Router](https://ramp.com/blog/router-launch) — One endpoint that sends each request to the cheapest model meeting a set performance bar, based on Ramp's three-year internal router and free through 2026. (not read: fetch limit)
- [Groq raises $350M to fuel its pivot to a neocloud](https://techcrunch.com/2026/08/17/groq-raises-350m-to-fuel-its-pivot-from-ai-chips-to-neocloud/) — A $3.5B Series A as Groq shifts from its own LPU chips to an Nvidia-powered inference cloud across 13 data centers. (not read: fetch limit)
- [Temporal in talks to raise about $500M at $12B+](https://siliconangle.com/2026/08/19/application-reliability-startup-temporal-reportedly-in-talks-for-500m-funding-round/) — More than double its February valuation, driven by durable execution that lets agent workflows resume after failures. (not read: fetch limit)
- [NVIDIA guarantees SB Energy's PORTS-Pike campus](https://nvidianews.nvidia.com/news/nvidia-guarantees-sb-energy-s-ports-pike-technology-campus-in-ohio-to-exclusively-host-nvidia-ai-compute) — A $1.5B investment and up to $105B in lease guarantees make Nvidia the exclusive compute provider at the Ohio campus leased to OpenAI for 20 years. (not read: fetch limit)
- [Fractile seeks a $6.5B valuation after an Anthropic deal](https://sifted.eu/articles/uk-chip-startup-fractile-in-talks-to-raise-at-6-5bn-valuation-reports-say/) — The UK inference-chip startup is in talks for about $600M after an initial roughly $250M chip order from Anthropic shipping in 2027. (not read: fetch limit)
- [Starcloud adds $250M to its Series A at $2.3B](https://www.datacenterdynamics.com/en/news/starcloud-closes-250m-series-a-extension-at-23bn-valuation-to-scale-ai-on-orbital-data-centers/) — Funding for a new factory and the Starcloud-3 orbital data center spacecraft planned to fly on Starship. (not read: fetch limit)

## Packages and tools

- [OpenRouter](https://openrouter.ai/) — Gateway routing one API across hundreds of models and providers; being acquired by Stripe · area: ai-llm
- [Ramp Router](https://ramp.com/router) — Model router that picks the cheapest model above a quality threshold · area: ai-llm
- [Agent Lightning](https://github.com/microsoft/agent-lightning) — Microsoft's framework for RL training of agents inside their real harness · area: ai-llm
- [Temporal](https://temporal.io/) — Durable execution platform so long-running workflows resume after failures · area: devops-infra
- [Cartesia Sonic](https://cartesia.ai/) — Streaming text-to-speech model; version 3.6 released · area: ai-llm

## Worth learning next

- Building a model router in a Node.js backend: quality thresholds, per-request cost tracking and fallbacks across providers.
- Durable execution (Temporal) for agent workflows versus hand-rolled retries and queues.
- How to write small, precise agent skills so retrieval picks the right one.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-radar-issue-919-last
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a02e55df769d782)
