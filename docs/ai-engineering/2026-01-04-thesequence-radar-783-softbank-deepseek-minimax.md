---
title: "The Sequence Radar #783: Softbank, DeepSeek, MiniMax and The Sequence 2026"
source: "TheSequence"
date: 2026-01-04
topic: ai-engineering
tags: [ai-news, deepseek, world-models, reasoning, reinforcement-learning]
link: "https://thesequence.substack.com/p/the-sequence-radar-783-softbank-deepseek"
gmail_thread: "19b88e6957f70609"
---

## Summary

The first radar of 2026 announces format changes (interviews, longer concept pieces, engineering-practice posts, flexible coverage) and frames the new year as a split between capital-heavy consolidation and efficiency-driven challengers: SoftBank finishing its OpenAI investment and buying data-centre operator DigitalBridge, DeepSeek's efficiency work, and MiniMax's Hong Kong IPO. Research picks cover rubric-reward training for AI co-scientists, Web World Models, unsupervised discovery of reasoning behaviours with sparse auto-encoders, physics-aware video generation, DeepSeek's mHC residual architecture and a surgical-robot world model.

## Key takeaways

- Web World Models split a world into deterministic web code (state, rules, "physics") and LLM-generated content on top, giving persistent, controllable environments for agents — a useful pattern for any LLM feature that must stay consistent: keep state and rules in code, let the model write narrative.
- Rubrics extracted from existing papers can serve as RL rewards graded by a frozen copy of the model; experts preferred the tuned Qwen3-30B-A3B's research plans 70% of the time, with 12-22% relative gains on other domains.
- RISE finds sentence-level "reasoning vectors" (reflection, backtracking, confidence) with sparse auto-encoders and steers them at inference without retraining.
- DeepSeek's mHC restores the identity mapping in multi-stream residual connections by constraining their mixing to a manifold, improving training stability at scale.
- The editorial credits DeepSeek's GRPO (dropping the separate critic model in RL) for matching frontier reasoning at a fraction of the GPU hours.
- Market signals: SoftBank's full $41B OpenAI round closed (about an 11% stake) and it agreed to buy DigitalBridge for about $4.0B; MiniMax sought up to US$538M in its Hong Kong IPO.

## Links

### AI research

- [Training AI Co-Scientists Using Rubric Rewards](https://arxiv.org/abs/2512.23707) — Extracts research goals and grading rubrics from papers and trains with RL using a frozen model as grader, no human labels; human experts preferred the fine-tuned model's plans in 70% of ML goals.
- [Web World Models](https://arxiv.org/abs/2512.23676) — Middle ground between database-backed web apps and fully generative worlds: code holds state and rules, LLMs generate narrative and high-level decisions; prototypes include a real-geography travel atlas and galaxy explorers.
- [Fantastic Reasoning Behaviors and Where to Find Them](https://arxiv.org/abs/2512.23988) — RISE trains sparse auto-encoders on step-level activations to find disentangled vectors for reflection and backtracking, plus a confidence vector, all steerable without retraining.
- [PhyGDPO](https://arxiv.org/abs/2512.24551) — Physics-aware groupwise DPO for text-to-video, with a 135K physics-rich dataset built by a VLM pipeline and VLM physics rewards; beats open-source baselines on PhyGenBench and VideoPhy2.
- [mHC: Manifold-Constrained Hyper-Connections](https://arxiv.org/abs/2512.24880) — Projects hyper-connection residual mixing onto a manifold to restore identity mapping, with kernel-level optimisations, for stable and scalable LLM training.
- [SurgWorld / surgical world model](https://arxiv.org/abs/2512.23162) — NVIDIA's surgical world model (listed on arXiv as Cosmos-H-Surgical) generates surgical videos and infers pseudo-kinematics to create synthetic video-action pairs; robot policies trained with them beat those trained on real demos alone.

### AI tech releases

- [Qwen-Image-2512](https://qwen.ai/blog?id=qwen-image-2512) — December update to Qwen's open text-to-image model with more realistic people and finer natural textures and fur.

### AI radar

- [OpenAI bets big on audio](https://techcrunch.com/2026/01/01/openai-bets-big-on-audio-as-silicon-valley-declares-war-on-screens/) — OpenAI merged teams to overhaul its audio models ahead of an audio-first device expected in about a year, part of a wider industry push to voice interfaces.
- [Manus joins Meta](https://manus.im/blog/manus-joins-meta-for-next-era-of-innovation) — The general-purpose agent company is joining Meta; its subscription service continues and it keeps operating from Singapore.
- [MeitY India](https://www.meity.gov.in/) — Ministry homepage linked for India's $4.6B electronics-manufacturing package; the page itself gave no detail on it. (not read: failed)
- [xAI expands Colossus compute](https://www.reuters.com/business/musks-xai-buys-third-building-expand-ai-compute-power-2025-12-30/) — xAI reportedly bought a third building to grow its Colossus data-centre capacity. (not read: failed)
- [SoftBank to acquire DigitalBridge](https://group.softbank/en/news/press/20251229) — Agreement to buy the digital-infrastructure asset manager at about $4.0B enterprise value ($16.00 per share), closing expected in the second half of 2026.
- [US renews TSMC export licence](https://www.investing.com/news/stock-market-news/us-grants-annual-approval-to-tsmc-for-chipmaking-tool-exports-to-china-4426797) — Commerce granted TSMC an annual licence to ship chipmaking tools to its Nanjing fab before its previous authorisation expired.
- [MiniMax Hong Kong IPO](https://www.scmp.com/business/china-business/article/3338239/china-ai-start-minimax-kicks-us538-million-hong-kong-ipo) — MiniMax offered 25.39M shares at up to HK$165 to raise up to US$538M, trading from January 9.
- [SoftBank completes OpenAI investment](https://group.softbank/en/news/press/20251231) — A further $22.5B completed SoftBank's up-to-$40B commitment, about an 11% stake, with co-investors bringing the round to $41B.

## Packages and tools

- [Qwen-Image](https://github.com/QwenLM/Qwen-Image) — Alibaba's open text-to-image foundation model, updated as Qwen-Image-2512 · area: ai-llm
- [Manus](https://manus.im/) — General-purpose AI agent product, now part of Meta · area: ai-llm

## Worth learning next

- The "deterministic state in code, LLM for content" split from Web World Models applied to agent features in a Node.js backend.
- How GRPO differs from PPO-style RLHF and why dropping the critic saves compute.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-radar-783-softbank-deepseek
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19b88e6957f70609)
