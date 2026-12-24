---
title: "The Sequence Radar #880: Last Week in AI: A $60B Cursor Deal, Google's Brain Drain, and Midjourney's Body Scanner"
source: "TheSequence"
date: 2026-06-21
topic: ai-engineering
tags: [ai-industry, ai-funding, coding-agents, context-engineering, benchmarks]
link: "https://thesequence.substack.com/p/the-sequence-radar-880-last-week"
gmail_thread: "19ee9e3bec415566"
---

## Summary

TheSequence's weekly radar. The editorial reads the week as AI leaking out of the model-and-API box: SpaceX agreeing to buy Cursor for $60B in stock to feed xAI, Noam Shazeer leaving Google for OpenAI and John Jumper leaving DeepMind for Anthropic, and Midjourney announcing an ultrasonic full-body scanner. Research picks include OpenAI's LifeSciBench, FastContext (a trained repository-exploration subagent for coding agents), Qwen-RobotWorld and discriminator-guided RL for flow-matching models; releases include Alibaba's Qwen-Robot suite and Liquid AI's LFM2.5 retrievers, followed by ten funding and talent news items.

## Key takeaways

- FastContext splits repository exploration into a small, trained on-demand subagent so the main coding agent keeps its context clean; it raises resolution rates while cutting token use with little overhead, a concrete pattern for context engineering.
- LifeSciBench (750 expert-written life-science tasks) is far from saturated: the best model passed only 36.1%, showing realistic workflow benchmarks still separate models where recall tests don't.
- Acqui-hires buy a retention window, not loyalty: Google paid about $2.7B to bring Shazeer back and lost him in under two years.
- AI tooling is being treated as strategic infrastructure: a rocket company buying a code editor signals how load-bearing the model layer has become.
- Inference and private deployment are drawing capital (Baseten near $13B valuation, Prem AI for air-gapped models), as is formal verification for high-stakes AI (Pramaana Labs).

## Links

### AI research

- [LifeSciBench](https://openai.com/index/introducing-life-sci-bench) — OpenAI and Tacit Labs' benchmark of 750 expert tasks on practical life-science workflows; GPT-Rosalind tops it at 36.1%. (not read: fetch limit)
- [FastContext: Training Efficient Repository Explorer for Coding Agents](https://arxiv.org/abs/2606.14066) — An exploration subagent trained to find relevant code on demand, preserving the solver's token budget. (not read: fetch limit)
- Qwen-RobotWorld Technical Report — A language-conditioned video world model that predicts future visual trajectories for robotics and navigation, usable for synthetic data and planning. (not read: link not resolved)
- The Reward Was in Your Data All Along: Correcting Flow Matching with Discriminator-Guided RL (Meta FAIR and others) — Uses a discriminator's density-ratio logit as a reward to fix flow-matching failures without human preference data. (not read: link not resolved)

### AI tech releases

- Qwen-Robot Suite — Three Alibaba foundation models for embodied intelligence. (not read: link not resolved)
- LFM2.5 Retrievers — Two Liquid AI multilingual retrieval models covering 11 languages. (not read: link not resolved)

### AI news

- Noam Shazeer leaves Google for OpenAI; John Jumper leaves Google DeepMind for Anthropic. (not read: link not resolved)
- Baseten nears a $1.5B round at a $13B valuation; General Intuition in talks at about $2B; Odyssey raises $310M; Pramaana Labs $27M seed for formal verification; Sarvam becomes India's newest AI unicorn; Prem AI raising $100M. (not read: link not resolved)
- SpaceX agrees to acquire Cursor for $60B in stock, expected to close in Q3. (not read: link not resolved)
- Midjourney unveils Midjourney Medical and an ultrasonic CT body scanner. (not read: link not resolved)

## Packages and tools

- [FastContext](https://huggingface.co/papers/2606.14066) — Trained repository-explorer subagent for coding agents. · area: ai-llm

## Worth learning next

- Exploration subagents and context isolation for coding agents (how to keep the main agent's context small).
- Building domain-specific eval suites that mirror real workflows rather than recall.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-radar-880-last-week
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ee9e3bec415566)
