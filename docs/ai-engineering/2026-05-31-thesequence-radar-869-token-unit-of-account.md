---
title: "The Sequence Radar #869: Last Week in AI: The Token Becomes the Unit of Account"
source: "TheSequence"
date: 2026-05-31
topic: ai-engineering
tags: [ai-news, claude, ai-industry, research-papers, inference]
link: "https://thesequence.substack.com/p/the-sequence-radar-869-last-week"
gmail_thread: "19e7dbbc6f1f0c17"
---

## Summary

The editorial argues that the AI market now measures itself in tokens: Anthropic shipped Claude Opus 4.8 while disclosing it is nearing operating profit, OpenRouter raised on 5x token-throughput growth, Cognition said Devin writes 89% of its own commits, and Snowflake re-priced around agents. It reads Opus 4.8's changes (an effort control, dynamic workflows with parallel sub-agents, mid-run message edits that keep the prompt cache, and better self-flagging of its own bugs) as features for long unattended runs. It ties this to Pope Leo XIV's AI encyclical, warning about decisions quietly moving out of human hands. The research section covers six papers, then ten funding and business news items.

## Key takeaways

- Opus 4.8 is pitched as a modest benchmark step (agentic coding ~64% to ~69%, reasoning with tools ~55% to ~58%, same price as 4.7); the bigger changes are an effort dial for compute vs quality, Claude Code dynamic workflows (plan, fan out parallel sub-agents, verify), and a Messages API that accepts edits to the message array mid-run without breaking the prompt cache.
- Honesty as a measured capability: 4.8 is described as about 4x less likely than 4.7 to let a flaw in its own code pass unflagged, which matters when nobody reads every diff.
- Router economics: OpenRouter takes about 5% of inference spend across 400+ models and grew weekly volume from 5T to 25T tokens in six months.
- Spec autoformalization is still brittle: agents that write correct code often fail to write formal specs that survive adversarial "hacks" (Verus-SpecGym).
- Small-active-parameter MoE is the efficiency theme: MiniMax-M2 activates 9.8B of 229.9B parameters per token; Meta's MobileMoE targets sub-billion active parameters on phones.

## Links

### AI research

- [Verus-SpecGym: An Agentic Environment for Evaluating Specification Autoformalization](https://arxiv.org/pdf/2605.26457) — CMU and Amazon benchmark and agent environment that tests whether models can turn informal intent into Verus formal specs, checking specs against official tests and adversarial cheats; results show the task stays brittle. (not read: fetch limit)
- [Gamma-World: Generative Multi-Agent World Modeling Beyond Two Players](https://arxiv.org/pdf/2605.28816) — Multi-agent generative world model (Tsinghua, NVIDIA, Toronto, Vector) using permutation-symmetric agent encodings and sparse hub attention, distilled for real-time 24 FPS rollouts in games and robotics. (not read: fetch limit)
- [Self-Improving Language Models with Bidirectional Evolutionary Search](https://arxiv.org/pdf/2605.28814) — Harvard and MIT method that pairs forward evolution of candidate solutions with backward goal decomposition and scores against sub-goals, beating open frameworks on hard reasoning tasks. (not read: fetch limit)
- [MobileMoE: Scaling On-Device Mixture of Experts](https://arxiv.org/pdf/2605.27358) — Meta's family of sub-billion active-parameter MoE models for phones, guided by an on-device scaling law and a fused MoE kernel for faster prefill and decode. (not read: fetch limit)
- [Gemini Embedding 2: A Native Multimodal Embedding Model from Gemini](https://arxiv.org/abs/2605.27295) — Google DeepMind embedding model that maps text, image, audio and video into one space without transcription, trained contrastively and topping retrieval benchmarks. (not read: fetch limit)
- [The MiniMax-M2 Series: Mini Activations Unleashing Max Real-World Intelligence](https://arxiv.org/html/2605.26494) — MiniMax's 229.9B MoE that activates 9.8B parameters per token, built for long agentic workflows with agent-driven data pipelines and an RL system called Forge. (not read: fetch limit)

### Releases and news

- [Introducing Claude Opus 4.8](https://www.anthropic.com/news/claude-opus-4-8) — Anthropic's launch post for its new flagship model focused on agentic and coding work. (not read: fetch limit)
- [Anthropic Series H](https://www.anthropic.com/news/series-h) — $65B raise at a $965B post-money valuation, with run-rate revenue above $47B and memory makers joining as strategic partners. (not read: fetch limit)
- [Cognition raises $1B at a $26B valuation (SiliconANGLE)](https://siliconangle.com/2026/05/27/vibe-coding-startup-cognition-doubles-valuation-new-1b-round/) — Devin's maker more than doubled its valuation in eight months on a $492M revenue run-rate. (not read: fetch limit)
- [Robinhood is now open to agents](https://robinhood.com/us/en/newsroom/robinhood-is-now-open-to-agents/) — Beta of Agentic Trading and an Agentic Credit Card that let third-party agents connect over MCP to a separate funded account. (not read: fetch limit)
- [OpenRouter now processes more than a quadrillion tokens a year (Menlo Ventures)](https://menlovc.com/perspective/openrouter-now-processes-more-than-a-quadrillion-tokens-a-year/) — Investor post on OpenRouter's $113M Series B led by CapitalG at about $1.3B and its token growth. (not read: fetch limit)
- [Hark raises $700M Series A (TechCrunch)](https://techcrunch.com/2026/05/21/hark-raises-700m-series-a-for-its-secretive-universal-ai-interface/) — Brett Adcock's startup raised at a $6B valuation to build a universal agentic assistant with its own models and hardware. (not read: fetch limit)
- [Mistral AI Now Summit 2026](https://mistral.ai/news/ai-now-summit-2026) — Mistral's announcements, including Airbus and BMW partnerships for aircraft design, defence and crash simulation, and a new French data center. (not read: fetch limit)
- [SK Hynix joins the $1 trillion club (Reuters via US News)](https://money.usnews.com/investing/news/articles/2026-05-26/sk-hynix-joins-1-trillion-club-after-samsung-micron-on-ai-chip-boom) — The memory maker passed $1T market value on HBM demand, after Samsung and Micron. (not read: fetch limit)
- [Presentation of the encyclical Magnifica Humanitas](https://vatican.va/content/leo-xiv/en/speeches/2026/may/documents/20260525-presentazione-enciclica.html) — Pope Leo XIV's first encyclical, calling for AI to be "disarmed" and kept free of monopolistic control. (not read: fetch limit)
- [Snowflake expands AWS collaboration with $6B commitment](https://www.snowflake.com/en/news/press-releases/snowflake-expands-aws-collaboration-with-6b-commitment-to-accelerate-enterprise-agentic-ai-adoption/) — Five-year commitment centred on Graviton CPUs and GPUs for agentic AI workloads. (not read: fetch limit)

## Packages and tools

- [OpenRouter](https://openrouter.ai) — Inference router that sends requests across 400+ models from one API and takes a share of spend. · area: ai-llm
- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's coding agent CLI; gains dynamic workflows (parallel sub-agents) with Opus 4.8. · area: ai-llm
- [Devin](https://devin.ai) — Cognition's autonomous software engineering agent. · area: ai-llm

## Worth learning next

- Try effort control and prompt-cache-friendly mid-run edits on a long agent job and measure token cost.
- Read the Verus-SpecGym paper to see why spec writing is harder than code writing for agents.
- Compare MoE active-parameter counts against latency for self-hosted inference.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-radar-869-last-week
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e7dbbc6f1f0c17)
