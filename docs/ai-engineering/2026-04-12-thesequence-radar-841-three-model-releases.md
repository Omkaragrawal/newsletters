---
title: "The Sequence Radar #841: Three Model Releases, Three Futures"
source: "TheSequence"
date: 2026-04-12
topic: ai-engineering
tags: [model-releases, ai-security, agent-skills, ai-research, ai-industry]
link: "https://thesequence.substack.com/p/the-sequence-radar-841-three-model"
gmail_thread: "19d8160e2ccf1271"
---

## Summary

The editorial reads the week's three big launches as three answers to what a frontier model is for: Anthropic's Claude Mythos Preview, released only to defensive-security partners under Project Glasswing, treats frontier capability as sensitive equipment to meter; Meta's Muse Spark is a small, fast multimodal model built to run across Meta's apps; and Z.ai's open GLM-5.1 targets long-horizon engineering work that runs for hours. The research section covers the Mythos system card, a benchmark showing agent skills lose much of their benefit when agents must find them in large noisy collections, ClawArena for agents in changing information environments, Meta's SandMLE synthetic sandboxes for training ML-engineering agents, "neural computers" that fold compute, memory and I/O into one learned model, and OSGym for running a thousand OS replicas to train computer-use agents. Funding and infrastructure news closes it. Links in the email are tracking redirects and the fetch budget had run out, so bullets are from the issue's text, with clean URLs found by title where possible.

## Key takeaways

- Models are diverging by deployment, not just by capability: where the model lives, how much autonomy it gets, who may use it and whether it optimises for answers, attention or completed work.
- Once a model can find and chain software vulnerabilities with little steering, release becomes a security decision; Mythos went first to infrastructure and security partners for defence only.
- Long-horizon endurance (staying on one task for hours with tools, retries and testing) is becoming the measure that matters for engineering agents, more than one-turn benchmark scores.
- Agent skills help much less "in the wild": when agents must retrieve and adapt skills from a large noisy library, gains drop sharply, and refining a skill for the specific query recovers much of it.
- Training agents on full ML pipelines is too slow for RL; SandMLE's micro-scale synthetic environments run more than 13x faster and make on-policy RL practical.

## Links

### AI research

- [Claude Mythos Preview system card (linked from the Project Glasswing page)](https://www.anthropic.com/project/glasswing) — Anthropic's evaluation of Mythos Preview: big gains in autonomous security and software work, strong alignment results, but new risks of reckless actions during complex autonomous tasks. (not read: fetch limit)
- [How Well Do Agentic Skills Work in the Wild: Benchmarking LLM Skill Usage in Realistic Settings](https://arxiv.org/abs/2604.04323) — UCSB, MIT CSAIL and MIT-IBM show skill benefits degrade when agents must retrieve them from large noisy collections, and query-specific refinement helps recover them. (not read: fetch limit)
- ClawArena: Benchmarking AI Agents in Evolving Information Environments — 64 scenarios with hidden ground truth test how agents keep beliefs up to date across changing, multi-source information; self-evolving skill frameworks look promising. (not read: link not resolved)
- Synthetic Sandbox for Training Machine Learning Engineering Agents (SandMLE, Meta AI) — Multi-agent generation of verifiable synthetic environments with tiny datasets, speeding execution over 13x for on-policy RL. (not read: link not resolved)
- Neural Computers (Meta AI, KAUST) — Proposes models whose learned state holds computation, memory and I/O, with video-based proofs of concept that simulate CLI and GUI interfaces from I/O traces. (not read: link not resolved)
- OSGym: Scalable Distributed Data Engine for Generalizable Computer Agents — Runs over a thousand OS replicas with hardware-aware orchestration and copy-on-write disks so academic labs can afford computer-agent RL. (not read: link not resolved)

### AI tech releases

- [Project Glasswing](https://www.anthropic.com/project/glasswing) — Anthropic's programme to secure critical software with Mythos alongside major partners. (not read: fetch limit)
- [Muse Spark](https://www.axios.com/2026/04/08/meta-muse-alexandr-wang) — Meta Superintelligence Labs' first model, with multimodal reasoning, tool use, visual chain of thought and parallel subagents. (not read: fetch limit)
- GLM-5.1 (Z.ai) — Open-source release of Z.ai's flagship model, aimed at coding and long-running tasks. (not read: link not resolved)

### AI news

- Zero Shot Fund — Ex-OpenAI engineers' $100M fund for AI and robotics startups. (not read: link not resolved)
- Alibaba leads ShengShu (Vidu) funding — About $293M for the Vidu video-generation maker to build a general world model. (not read: link not resolved)
- Elorian — Ex-DeepMind researcher Andrew Dai's visual-reasoning startup, $55M at a $300M valuation. (not read: link not resolved)
- CoreWeave expands Meta deal to $21B — AI cloud capacity through 2032 including early NVIDIA Vera Rubin systems. (not read: link not resolved)
- CoreWeave multi-year agreement with Anthropic — Compute for Claude models in a phased rollout, making CoreWeave a supplier to all four largest model labs. (not read: link not resolved)
- Eclipse Ventures raises $1.3B — For physical AI, robotics, manufacturing and defence startups. (not read: link not resolved)
- Xoople raises $130M Series B — Satellite Earth-observation data built for enterprise AI. (not read: link not resolved)
- Anthropic acquires Coefficient Bio — An all-stock deal of just over $400M for a tiny biotech AI startup, for its life-sciences push. (not read: link not resolved)

## Packages and tools

- [GLM-5.1](https://huggingface.co/zai-org) — Z.ai's open-weight model for coding and long-horizon agent work. · area: ai-llm

## Worth learning next

- When adding skills or tools to an agent, test with the full noisy library loaded, not just the one relevant skill, to see real-world gains.
- Track how long-horizon coding agents (GLM-5.1, Claude) handle multi-hour tasks on a real Node.js codebase.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-radar-841-three-model
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d8160e2ccf1271)
