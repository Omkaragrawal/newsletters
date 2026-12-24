---
title: "The Sequence Radar #845: Last Week in AI: Anthropic and OpenAI Enter a New Phase"
source: "TheSequence"
date: 2026-04-19
topic: ai-engineering
tags: [ai-news, frontier-models, codex, diffusion-llm, reinforcement-learning, prompt-injection]
link: "https://thesequence.substack.com/p/the-sequence-radar-845-last-week"
gmail_thread: "19da56d331adc9d6"
---

## Summary

The editorial reads a week of Anthropic and OpenAI launches (Claude Opus 4.7, Claude Design, GPT-Rosalind, the new Codex) as frontier AI splitting into three product forms: the general reasoning model, the domain specialist and the workflow-native agent. The research section covers introspective diffusion LMs, experience replay for LLM reinforcement learning, NVIDIA's Lyra 2.0 3D worlds, two looped-transformer papers and a many-tier instruction hierarchy benchmark for agents. Releases include Gemini for Mac, Chrome Skills and Qwen3.6-35B-A3B, and the news section is a funding roundup (Cursor near $50B, Cerebras IPO filing, Factory, Accel's $5B, Jane Street and CoreWeave).

## Key takeaways

- Agents that take instructions from many sources (system prompt, user, tool output, retrieved documents, other agents) need more than a two- or three-level privilege model; the ManyIH benchmark shows frontier models do poorly at resolving conflicts across many privilege tiers, which matters for prompt-injection defence.
- Codex's new version operates a computer, uses apps, remembers preferences and connects to remote environments, moving "coding assistant" towards an agent that runs ongoing work across environments.
- Experience replay can work for LLM RL: reusing past rollouts from a well-built replay buffer cut inference compute during training without hurting final quality or diversity, against the assumption that RL needs fresh on-policy data.
- Looped architectures (re-running a weight-shared block) add compute without adding parameters; Parcae stabilises them by constraining the spectral norm of injection parameters and finds predictable scaling laws, and DeepMind's ELT allows "any-time" inference that trades cost for quality at test time.
- Introspective diffusion LMs verify and generate tokens together with strided decoding, matching autoregressive quality while serving faster.

## Links

### AI research

- [Introspective Diffusion Language Models](https://arxiv.org/abs/2604.11035) — Together AI, UIUC, UT Austin, Princeton and Stanford fix diffusion LMs' failure to agree with their own tokens using a strided decoding algorithm that verifies while generating. (not read: fetch limit)
- Efficient RL Training for LLMs with Experience Replay (FAIR at Meta, NYU) — A systematic study showing a well-designed replay buffer lowers rollout compute while keeping or improving quality. (not read: fetch limit)
- Lyra 2.0: Explorable Generative 3D Worlds (NVIDIA) — Uses per-frame 3D geometry for history retrieval and self-augmented training to stop spatial forgetting and drift, producing persistent 3D worlds from one image. (not read: fetch limit)
- Parcae: Scaling Laws For Stable Looped Language Models (UCSD, Together AI) — A stable looped architecture with scaling laws for training and test-time compute at fixed parameter count. (not read: fetch limit)
- ELT: Elastic Looped Transformers for Visual Generation (Google DeepMind) — Weight-shared looped blocks with intra-loop self-distillation for image and video generation with adjustable test-time compute. (not read: fetch limit)
- [Many-Tier Instruction Hierarchy in LLM Agents](https://arxiv.org/abs/2604.09443) — Johns Hopkins proposes arbitrary-depth privilege levels for agent instructions and the MANYIH-BENCH benchmark, where current models struggle. (not read: fetch limit)

### AI tech releases

- [GPT-Rosalind](https://openai.com/gpt-rosalind/) — OpenAI's frontier reasoning model for biology, drug discovery and translational medicine. (not read: fetch limit)
- Gemini on Mac — Google's Gemini app for macOS. (not read: fetch limit)
- [Codex for (almost) everything](https://openai.com/index/codex-for-almost-everything/) — OpenAI's expanded Codex agent that works beyond code: computer use, apps, memory and remote environments. (not read: fetch limit)
- Chrome Skills — Google's feature for running saved AI workflows inside Chrome. (not read: fetch limit)
- Claude Design — Anthropic Labs' collaborative tool for designs, prototypes, slides and one-pagers. (not read: fetch limit)
- Qwen3.6-35B-A3B — Alibaba's open-weight, more efficient version of its agentic coding model (35B total, 3B active parameters). (not read: fetch limit)

### AI news

- Cursor in talks at $50B valuation — A $2B+ round led by Thrive and a16z; Cursor projects a $6B+ ARR run rate by end of 2026. (not read: fetch limit)
- OpenAI's former product chief and Sora head leave — Kevin Weil and Bill Peebles depart as OpenAI cuts "side quests" to focus on enterprise and its superapp. (not read: fetch limit)
- Cerebras files publicly for US IPO (second attempt) — S-1 shows $510M 2025 revenue and $87.9M net income. (not read: fetch limit)
- Factory hits $1.5B valuation — $150M Series C for its enterprise "Droids" coding-agent platform. (not read: fetch limit)
- Upscale AI at $2B valuation — A seven-month-old AI infrastructure startup raising its third round with no product shipped. (not read: fetch limit)
- Hightouch hits $100M ARR — $70M of it from its AI marketing product in 20 months. (not read: fetch limit)
- Gitar exits stealth with $9M — Building agentic quality gates for code review and CI validation. (not read: fetch limit)
- TSMC Q1 profit beats estimates — Net income up 58% year on year, full-year revenue growth guided above 30%. (not read: fetch limit)
- Accel raises $5B for late-stage AI bets — Mostly a fifth Leaders Fund for AI, robotics, defence and data-centre infrastructure. (not read: fetch limit)
- Jane Street invests $1B in CoreWeave, commits $6B in cloud spend — Includes NVIDIA Vera Rubin capacity. (not read: fetch limit)

## Packages and tools

- [Codex](https://openai.com/codex/) — OpenAI's coding agent; new version adds computer use, app use, memory and remote environments. · area: ai-llm
- [Qwen3.6-35B-A3B](https://huggingface.co/Qwen) — Alibaba's open-weight MoE agentic coding model. · area: ai-llm
- [Factory](https://www.factory.ai/) — Enterprise platform for "Droids" software-engineering agents. · area: ai-llm
- [Gitar](https://gitar.ai/) — AI quality gates for code review and CI. · area: devops-infra

## Worth learning next

- Design an explicit trust order for every input your agent reads (system, user, tool output, fetched web text) and test what happens when two tiers conflict.
- Look at state-space models and text diffusion as transformer alternatives (TheSequence's next series) to understand serving-latency trade-offs.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-radar-845-last-week
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19da56d331adc9d6)
