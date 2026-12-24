---
title: "The Sequence Radar #832: Last Week in AI: Compression, Voice, and Why It All Matters"
source: "TheSequence"
date: 2026-03-29
topic: ai-engineering
tags: [ai-news, kv-cache, quantization, voice-ai, llm-inference, mcp]
link: "https://thesequence.substack.com/p/the-sequence-radar-832-last-week"
gmail_thread: "19d39483a4bbec0a"
---

## Summary

The editorial calls this an efficiency week rather than a capability week. Google's TurboQuant compresses the KV cache to about 3 bits with no measured accuracy loss, close to the theoretical limit, and two voice launches take opposite bets: Gemini 3.1 Flash Live replaces the VAD → STT → LLM → TTS chain with one native audio model, while Mistral's Voxtral TTS is a small open-weights model meant to run on your own hardware. The research section covers self-improving "hyperagents", a financial MCP tool-use benchmark, a small JEPA world model and Meta's brain-activity foundation model, followed by funding and policy news.

## Key takeaways

- KV cache memory grows linearly with context and dominates GPU memory in long-context serving, so it sets how many users you can serve per dollar; TurboQuant (rotation plus a scalar quantizer, then a 1-bit QJL residual correction) gives about 6x less cache memory and up to 8x faster attention on H100s, training-free.
- Because TurboQuant's error is near the Shannon bound, the editor expects further long-context gains to come from sparse attention, new architectures or smarter cache eviction, not more compression.
- Native audio models collapse four sequential latency budgets into one and handle barge-in; Scale's Audio MultiChallenge (coherence under interruption) is the benchmark to watch, where Flash Live scored 36.1%.
- Voxtral TTS (4B, about 90 ms time-to-first-audio, voice cloning from a few seconds of audio) sells data sovereignty: voice processing that never leaves your datacenter.
- FinMCP-Bench shows models still over-call tools and struggle most with multi-turn, multi-tool dependencies, a useful warning when designing MCP tool sets.

## Links

### AI research

- [TurboQuant: redefining AI efficiency with extreme compression](https://research.google/blog/turboquant-redefining-ai-efficiency-with-extreme-compression/) — Google Research explains the method (random rotation, standard quantizer, one residual bit) and claims no accuracy loss, at least 6x KV memory reduction, 3-bit cache quantization without training and up to 8x faster attention at 4 bits on H100s.
- [Hyperagents](https://arxiv.org/abs/2603.19461) — Merges a task-solving agent and the meta agent that modifies it into one editable program, so the self-improvement process itself improves; the DGM-Hyperagents version beats earlier self-improving systems, and gains such as persistent memory and performance tracking transfer across domains.
- [Agentic AI and the next intelligence explosion](https://arxiv.org/html/2603.20639v1) — Argues transformative intelligence will come from many interacting agents and humans rather than one monolithic system, so "agent institutions" with constitutional checks matter. (not read: fetch limit)
- [Voxtral TTS technical report](https://arxiv.org/html/2603.25551v1) — Hybrid model with autoregressive semantic tokens and flow-matching acoustic tokens, a low-bitrate speech tokenizer, served with vLLM-Omni; beats ElevenLabs Flash v2.5 in human preference for voice cloning. (not read: fetch limit)
- [A foundation model of vision, audition and language for in-silico neuroscience](https://ai.meta.com/research/publications/a-foundation-model-of-vision-audition-and-language-for-in-silico-neuroscience/) — Meta's TRIBE v2, trained on over 1,000 hours of fMRI, predicts brain activity from video, audio and text and reproduces classic neuroscience findings zero-shot. (not read: fetch limit)
- [FinMCP-Bench](https://arxiv.org/html/2603.24943v1) — 613 samples over 65 real financial MCP tools in 10 scenarios (single-tool, multi-tool, multi-turn); Qwen3 models did best among six tested, multi-turn was hardest, and models often called more tools than needed.
- [LeWorldModel](https://arxiv.org/html/2603.19312v2) — A 15M-parameter JEPA world model trained end to end from pixels with a next-embedding loss plus Gaussian regularization, planning up to 48x faster than foundation-model-based alternatives. (not read: fetch limit)

### AI tech releases

- [Gemini 3.1 Flash Live](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-1-flash-live/) — Google's top real-time audio model, in developer preview and behind Gemini Live and Search Live; better multi-step function calling and tone reading, faster replies, about twice the conversational context, SynthID watermarking on all audio.
- [Dispatch and computer use in Claude](https://claude.com/blog/dispatch-and-computer-use) — Claude in Cowork and Claude Code can operate the user's computer (apps, browser, dev tools) when no connector exists, asking permission first, and tasks can be sent from a phone via Dispatch; research preview (the page now notes Dispatch in Cowork was later retired).
- [Voxtral TTS](https://mistral.ai/news/voxtral-tts) — Mistral's 4B text-to-speech model: open weights with reference voices under CC BY-NC 4.0, full model via paid API, nine languages, voice adaptation from a 3-second clip, including cross-lingual.

### AI news

- [Deccan AI raises $25M](https://techcrunch.com/2026/03/25/deccan-ai-raises-25m-as-ai-training-push-relies-on-india-based-workforce/) — Post-training data and evaluation startup using an India-based expert network raises a Series A led by A91 Partners. (not read: fetch limit)
- [Deccan AI announcement](https://x.com/TradedVC/status/2037218510082826456) — Social post on the same round. (not read: failed)
- [Harvey raises at an $11B valuation](https://www.prnewswire.com/news-releases/harvey-raises-at-11-billion-valuation-to-scale-agents-across-law-firms-and-enterprises-302724309.html) — Legal AI company closes $200M co-led by GIC and Sequoia. (not read: fetch limit)
- [Granola Series C](https://www.granola.ai/blog/series-c) — AI meeting notetaker raises $125M at $1.5B and moves into enterprise workspaces and APIs. (not read: fetch limit)
- [Kleiner Perkins new funds](https://www.kleinerperkins.com/perspectives/our-new-funds-kp22-select-iv-flex/) — $3.5B across early-stage and growth AI funds. (not read: fetch limit)
- [Doss raises $55M Series B](https://www.doss.com/news/doss-raises-55m-series-b) — AI-native inventory layer that plugs into existing ERPs instead of replacing them. (not read: fetch limit)
- [Air Street Capital Fund III](https://press.airstreet.com/p/fund-iii) — $232M solo-GP fund for early-stage AI in Europe and North America. (not read: fetch limit)
- [Periodic Labs in talks at about $7B](https://www.bloomberg.com/news/articles/2026-03-25/ai-science-startup-periodic-labs-is-in-deal-talks-at-about-7-billion-valuation) — Materials-science AI startup in early talks, up from $1.3B at its seed. (not read: paywall)
- [Anthropic wins injunction against the Trump administration](https://techcrunch.com/2026/03/26/anthropic-wins-injunction-against-trump-administration-over-defense-department-saga/) — A judge ordered the government to drop its "supply chain risk" designation of Anthropic on free-speech grounds. (not read: fetch limit)
- [SoftBank secures $40B bridge loan for OpenAI](https://money.usnews.com/investing/news/articles/2026-03-27/softbank-secures-40-billion-loan-to-fund-further-openai-investment) — Unsecured loan maturing March 2027 to fund more OpenAI investment. (not read: fetch limit)
- [Meta raises El Paso data center investment to $10B](https://datacenters.atmeta.com/2026/03/big-things-are-happening-el-paso/) — Up from $1.5B. (not read: fetch limit)

## Packages and tools

- [TurboQuant](https://research.google/blog/turboquant-redefining-ai-efficiency-with-extreme-compression/) — Training-free KV-cache and vector quantization from Google Research. · area: ai-llm
- [Voxtral TTS](https://mistral.ai/news/voxtral-tts) — Mistral's 4B open-weights text-to-speech model with voice cloning. · area: ai-llm
- [Gemini 3.1 Flash Live](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-1-flash-live/) — Native real-time audio model in the Gemini Live API. · area: ai-llm
- [vLLM](https://github.com/vllm-project/vllm) — LLM serving engine; vLLM-Omni serves Voxtral TTS. · area: ai-llm
- [Granola](https://www.granola.ai/) — AI meeting notetaker adding team workspaces and APIs. · area: ai-llm

## Worth learning next

- How KV cache size scales with context length and batch size, and how cache quantization changes serving capacity in vLLM.
- Designing MCP tool sets that keep agents from over-calling tools in multi-turn flows.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-radar-832-last-week
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d39483a4bbec0a)
