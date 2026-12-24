---
title: "Most Important AI Updates of the week. Feb 16th 2026-Feb 22 2026 [Livestreams]"
source: "Artificial Intelligence Made Simple"
date: 2026-02-23
topic: ml-fundamentals
tags: [ai-news, multi-agent, benchmarks, reinforcement-learning, ai-hardware, context-window]
link: "https://www.artificialintelligencemadesimple.com/p/most-important-ai-updates-of-the-175"
gmail_thread: "19c894c9bcab144a"
---

## Summary

Devansh's weekly livestream companion. He reads Claude Sonnet 4.6 and Opus 4.6's 1M-token context as a bet on agents (Sonnet as orchestrator, Opus as executor), argues that Gemini 3.1 Pro's benchmark jump comes from post-training aimed at benchmark distributions and won't carry over to agentic work, and reads GPT-5.3-Codex and the Cerebras-hosted Codex-Spark as OpenAI shifting towards inference economics. It also covers NVIDIA Blackwell Ultra throughput claims, the Meta-NVIDIA GPU and CPU deal, research on predicting model properties from weight geometry before training, and a community spotlight on Recursive Language Models.

## Key takeaways

- Design agent systems as orchestrator plus executors: a long-context model keeps the meta-view (what's done, what's next, where problems are) while a stronger model executes narrow subtasks that don't need huge context.
- Large context windows in agent models are for operational awareness (full debug logs, whole trajectories, repository state), not just dumping documents for Q&A.
- Treat benchmark wins sceptically: RL post-training on synthetic data shaped like a benchmark can teach the "texture" of test questions; check a model on your own off-distribution tasks before adopting it.
- Agentic reliability came from training on long synthetic tool-call chains with branching, which is why instruction following over many tool calls improved more than raw reasoning.
- Inference hardware is diversifying: Codex-Spark on Cerebras WSE-3 runs at over 1,000 tokens per second (about 15x standard Codex), and NVIDIA bundling CPUs with GPUs is a lock-in play.
- Recursive Language Models keep the long input as a variable in a REPL that the model inspects and splits, launching sub-model calls instead of reading everything at once.

## Links

### Community spotlight and recommendations

- [Recursive Language Models (rlm)](https://github.com/alexzhang13/rlm) — Implementation of RLMs, where `rlm.completion` replaces a plain completion call and the model explores its context programmatically and recursively. (not read: fetch limit)
- [The Watchers: Persona code leak coverage](https://www.secure.com/blog/the-watchers-persona-code-leak) — Coverage of researchers finding public source maps in identity-verification code used by OpenAI's vendor Persona that reference watchlist screening, risk scoring and reporting paths to FinCEN and FINTRAC; the newsletter notes the claims were unconfirmed. (not read: fetch limit)
- [Rubric-Based Rewards for RL](https://cameronrwolfe.substack.com/p/rubric-rl) — Cameron Wolfe's deep dive on using rubrics as reward signals for RL beyond verifiable domains. (not read: fetch limit)
- [The Molecular Structure of Thought: Mapping the Topology of Long Chain-of-Thought Reasoning](https://arxiv.org/abs/2601.06002) — Paper proposing that learnable long CoT has stable structures from deep reasoning, self-reflection and self-exploration, and introducing Mole-Syn to synthesise such traces for better RL stability. (not read: fetch limit)
- [The Gala, the Suburbs, and the "Months Behind" Myth in LLM Labs (Part I)](https://substack.com/@gshao/p-188576197) — Grace Shao's analysis of the Chinese AI lab ecosystem and whether it really trails US labs. (not read: fetch limit)

## Packages and tools

- [rlm](https://github.com/alexzhang13/rlm) — Recursive Language Model inference library using a REPL and sub-LM calls for very long contexts. · area: ai-llm
- [@openai/codex](https://www.npmjs.com/package/@openai/codex) — Codex coding agent; GPT-5.3-Codex and the faster Codex-Spark model shipped this week. · area: ai-llm

## Worth learning next

- Building an orchestrator and worker agent pattern in Node.js with clear hand-off contracts between them.
- Writing a small private eval set from your own production tasks to compare models off the public benchmark distribution.

## Source

- Issue on the web: https://www.artificialintelligencemadesimple.com/p/most-important-ai-updates-of-the-175
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c894c9bcab144a)
