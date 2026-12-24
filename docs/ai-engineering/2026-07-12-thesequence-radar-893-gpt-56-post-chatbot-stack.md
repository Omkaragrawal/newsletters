---
title: "The Sequence Radar #893: Last Week in AI: GPT-5.6, Grok 4.5, Muse Spark 1.1 and the Post-Chatbot Stack"
source: "TheSequence"
date: 2026-07-12
topic: ai-engineering
tags: [ai-news, speculative-decoding, coding-agents, benchmarks, ai-safety, voice-ai]
link: "https://thesequence.substack.com/p/the-sequence-radar-893-last-week"
gmail_thread: "19f560a207fe8e1c"
---

## Summary

The weekly roundup argues that this week's launches (GPT-5.6 with its Sol, Terra and Luna tiers, the full-duplex GPT-Live voice model, the ChatGPT Work agent, Grok 4.5 and Meta's Muse Spark 1.1 with a paid API) show the model turning into a runtime and the chat window into a control plane, with finished artifacts rather than answers as the unit of value. It flags that long-running agents need permissions, audit trails, checkpoints and rollback, because a hallucinated workflow is an incident. The research section covers OpenAI's audit of SWE-Bench Pro, Anthropic's removable knowledge modules, a file-system-based agent skill optimiser, DeepSeek's production speculative decoding, an NVIDIA model that switches between autoregressive and diffusion decoding, and a Google Maps rerouting experiment. It ends with ten funding and business items.

## Key takeaways

- OpenAI's audit found about 30% of SWE-Bench Pro tasks broken (over-strict tests, underspecified prompts, misleading instructions) and withdrew its recommendation of the benchmark: check what a benchmark's failures actually are before trusting a leaderboard gap.
- GPT-5.6's programmatic tool calling lets the model write a program that calls tools and processes intermediate results, so orchestration moves from many chat turns into code, which cuts tokens and round trips.
- Agents that act in real systems need the same controls as any automation: scoped permissions, audit logs, checkpoints and rollback.
- DSpark (DeepSeek and Peking University) adapts the speculative draft length to live system load and was run under real traffic in DeepSeek-V4 serving, raising accepted length and per-user speed without hurting aggregate throughput.
- Anthropic and AE Studio's GRAM trains dual-use knowledge (for example virology or cyber) into separate modules that can be removed per deployment without retraining the whole model.
- Rerouting a small share of Google Maps trips off congested segments in 10 US cities raised speeds on those segments by about 2% on average.

## Links

### Editorial and releases

- [GPT-5.6 (OpenAI)](https://openai.com/index/gpt-5-6/) — OpenAI's launch post for the GPT-5.6 family in Sol, Terra and Luna tiers. (not read: fetch limit)
- [Introducing Muse Spark 1.1 and the Meta Model API (Meta AI)](https://ai.meta.com/blog/introducing-muse-spark-meta-model-api/) — Meta's second Muse Spark model, with a million-token context, computer use and multi-agent features, and its first paid model API. (not read: fetch limit)
- [Grok 4.5 (xAI)](https://x.ai/news/grok-4-5) — SpaceXAI's model aimed at coding, agentic tasks and knowledge work, priced aggressively. (not read: fetch limit)
- ChatGPT Work and GPT-Live are only linked through tracking redirects in the email. (not read: failed)

### AI research

- [Separating signal from noise in coding evaluations (OpenAI)](https://openai.com/index/separating-signal-from-noise-coding-evaluations/) — Audit of SWE-Bench Pro finding roughly 30% of tasks flawed, with a call for new evals written by experienced developers. (not read: fetch limit)
- [An off switch for dual-use knowledge in AI models (Anthropic)](https://www.anthropic.com/research/off-switch-dual-use) — Gradient-Routed Auxiliary Modules (GRAM) isolate risky knowledge areas into modules that can be dropped at deployment. (not read: fetch limit)
- [SkillOpt-Lite: Better and Faster Agent Self-evolution via One Line of Vibe (arXiv)](https://arxiv.org/abs/2607.03451) — Stores rollout trajectories as flat files and uses plain coding-agent tools to mine consensus and gate validation, beating heavier skill-optimisation pipelines. (not read: fetch limit)
- [DSpark: Confidence-Scheduled Speculative Decoding with Semi-Autoregressive Generation (arXiv)](https://arxiv.org/abs/2607.05147) — Semi-autoregressive drafting plus a load-aware scheduler that sets verification length; deployed in DeepSeek-V4 serving. (not read: fetch limit)
- [Nemotron-Labs-Diffusion: A Tri-Mode Language Model (arXiv)](https://arxiv.org/abs/2607.05722) — One model that can decode causally, by parallel diffusion or by self-speculation, chosen per deployment constraint. (not read: fetch limit)
- [Urban congestion relief experiments through routing-app interventions (Stanford GSB)](https://www.gsb.stanford.edu/faculty-research/publications/urban-congestion-relief-experiments-through-routing-app-interventions) — Large field study rerouting a small share of Google Maps trips away from congested roads in 10 US cities. (not read: fetch limit)

### AI news

- [Ollama raises $65M (TechCrunch)](https://techcrunch.com/2026/07/09/popular-open-source-ai-developer-tool-ollama-raises-65m-grows-to-nearly-9m-users/) — Series B led by Theory Ventures as the local model runner reaches about 8.9 million monthly developers with 14 employees. (not read: fetch limit)
- The other news items (Lovable's reported $300M round, Prime Intellect's $130M Series A, SambaNova's $1B Series F, CXMT's IPO, Positron's raise, Paradigm's $1.2B fund, Norm Ai's Series C, OpenAI sunsetting Atlas, Gradium's seed extension) are only linked through tracking redirects in the email. (not read: failed)

## Packages and tools

- [Ollama](https://github.com/ollama/ollama) — Runs open-weight LLMs locally behind a simple CLI and HTTP API; raised a $65M Series B. · area: ai-llm
- [SWE-Bench Pro](https://openai.com/index/separating-signal-from-noise-coding-evaluations/) — Coding-agent benchmark that OpenAI's audit found to have about 30% broken tasks. · area: testing

## Worth learning next

- Speculative decoding in practice (draft length, acceptance rate, throughput versus latency) and how vLLM or SGLang expose it.
- Programmatic tool calling: letting an LLM emit a script that orchestrates tools, and how to sandbox and audit that script in a Node.js backend.
- How to build an internal coding eval that avoids the flaws found in SWE-Bench Pro (clear specs, tests that accept valid alternatives).

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-radar-893-last-week
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f560a207fe8e1c)
