---
title: "The Sequence Radar #820: GPT-5.4, Cursor, and the New Desktop"
source: "TheSequence"
date: 2026-03-08
topic: ai-engineering
tags: [ai-news, computer-use, coding-agents, open-weight-models, ai-research]
link: "https://thesequence.substack.com/p/the-sequence-radar-820-gpt-54-cursor"
gmail_thread: "19ccd210bb0e4d2b"
---

## Summary

The editorial contrasts fast progress in proprietary agents with turmoil in open-weight AI. OpenAI's GPT-5.4 (and GPT-5.4 Thinking) adds native computer use (reading screenshots, clicking, scrolling, multi-step desktop workflows) with a 1M-token context, and Cursor's Automations runs coding agents in the background, triggered by code changes, PagerDuty incidents or schedules. Google ships Gemini 3.1 Flash-Lite and Nano Banana 2 (Gemini 3.1 Flash Image) for speed and cost, while Alibaba's Qwen team loses its tech lead and key researchers right after the Qwen 3.5 small models, reportedly over a reorganisation into KPI-driven units. The research section covers six papers; the news section covers funding, Cursor's revenue, a Claude outage and the Pentagon's dealings with OpenAI and Anthropic.

## Key takeaways

- Coding agents are moving from interactive copilots to event-driven background workers: Cursor Automations fires agents on commits, incidents or timers to review PRs, investigate logs and run test suites.
- Native computer use plus a 1M-token context in GPT-5.4 targets agents that work through ordinary desktop software rather than APIs.
- Agentic code reasoning (Meta): structured "semi-formal" prompting templates let an agent judge patch equivalence and localise faults without running code.
- Sparse MoE for coding agents: Qwen3-Coder-Next has 80B parameters but activates only 3B per token, trained at scale on verifiable tasks with executable environments.
- LLMs tend to stop updating beliefs after one exchange in multi-turn interactions; fine-tuning them to imitate a Bayesian model ("Bayesian teaching") fixes this and generalises to new tasks.
- In unified multimodal pretraining, vision turns out to be much more data-hungry than language.
- Open-weight ecosystems depend on a few teams: leadership exits at Qwen (600M+ downloads) show how fragile that supply is.

## Links

The mail's links are tracking redirects; the pages below were found by searching for each item's title.

### AI research

- [Beyond Language Modeling: An Exploration of Multimodal Pretraining](https://arxiv.org/abs/2603.03276) — FAIR, Meta and NYU study unified language-and-vision pretraining from scratch with the Transfusion framework, finding representation autoencoders work best for images and vision needs far more data than language. (not read: fetch limit)
- [Qwen3-Coder-Next Technical Report](https://arxiv.org/abs/2603.00729) — Alibaba's 80B-parameter MoE coding-agent model that activates 3B parameters at inference, trained with large-scale agentic RL on verifiable tasks in executable environments. (not read: fetch limit)
- [DREAM: Where Visual Understanding Meets Text-to-Image Generation](https://arxiv.org/abs/2603.02667) — MIT CSAIL and Meta jointly optimise discriminative and generative objectives, using a progressive "Masking Warmup" schedule and semantically aligned decoding to improve both understanding and image synthesis. (not read: fetch limit)
- [KARL: Knowledge Agents via Reinforcement Learning](https://arxiv.org/abs/2603.05218) — Databricks trains enterprise search agents with multi-task off-policy RL and an agentic data-synthesis pipeline, claiming better cost-efficiency and generalisation than leading closed models. (not read: fetch limit)
- [Agentic Code Reasoning](https://arxiv.org/abs/2603.01896) — Meta shows LLM agents can navigate codebases and analyse semantics without executing code, using semi-formal reasoning templates to improve patch-equivalence and fault-localisation accuracy. (not read: fetch limit)
- [Bayesian Teaching Enables Probabilistic Reasoning in Large Language Models](https://arxiv.org/abs/2503.17523) — MIT, Meta and Google researchers find off-the-shelf LLMs plateau after one round of belief updating and fix it by fine-tuning them to mimic a normative Bayesian model. (not read: fetch limit)

### AI tech releases

- [GPT-5.4 launch coverage (The Next Web)](https://thenextweb.com/news/openai-gpt-54-launch-computer-use-benchmarks) — OpenAI's GPT-5.4 in ChatGPT, the API and Codex, with native computer use and a 1M-token context; the issue linked OpenAI's own announcement. (not read: fetch limit)
- [Gemini 3.1 Flash-Lite: built for intelligence at scale](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-1-flash-lite/) — Google's cheapest, fastest Gemini 3.1 variant, in preview for high-volume, low-latency workloads. (not read: fetch limit)
- [Cursor Automations](https://cursor.com/blog/automations) — Cursor's system for always-on coding agents triggered by code changes, incidents or schedules. (not read: fetch limit)
- Qwen 3.5 Small — Alibaba's series of small Qwen 3.5 models; no clean link found. (not read: failed)
- [Phi-4-reasoning-vision and the lessons of training a multimodal reasoning model (Microsoft Research)](https://microsoft.com/en-us/research/blog/phi-4-reasoning-vision-and-the-lessons-of-training-a-multimodal-reasoning-model) — Microsoft's 15B open-weight multimodal reasoning model. (not read: fetch limit)

### AI news

- Decagon completes first tender offer at $4.5B valuation — The AI customer-support startup let 300+ employees sell vested shares at a valuation three times June's. (not read: failed)
- Cursor surpasses $2B in annualised revenue — Run rate reportedly doubled in three months, with corporate customers about 60% of revenue. (not read: failed)
- Anthropic's Claude experiences widespread outage — Claude.ai and Claude Code login paths failed for thousands of users while the API stayed up, after a surge of new sign-ups. (not read: failed)
- OpenAI announces Pentagon deal with "technical safeguards" — The DoD contract bars domestic mass surveillance and keeps humans responsible for use of force, the same lines Anthropic had pushed for. (not read: failed)
- Pentagon designates Anthropic a supply chain risk — Defense contractors are barred from Claude, though the military still uses it in classified networks; Anthropic plans a court challenge. (not read: failed)
- Meta plans custom chips for AI training — Meta's CFO says in-house training processors will extend its custom silicon beyond ranking and recommendation. (not read: failed)
- Alibaba's Qwen tech lead Junyang Lin steps down — The third senior Qwen departure of 2026, tied to a reorganisation; Alibaba's Hong Kong shares fell 5.3%. (not read: failed)
- Mistral AI launches AI services for finance — A suite letting banks and hedge funds run tailored AI inside their own infrastructure. (not read: failed)
- Nvidia invests $4B in data center optics companies — $2B each in Lumentum and Coherent for laser and optical networking capacity and silicon photonics. (not read: failed)

## Packages and tools

- [Cursor](https://cursor.com/) — AI code editor; Automations adds event- and schedule-triggered background agents. · area: ai-llm
- [Qwen3-Coder-Next](https://huggingface.co/Qwen/Qwen3-Coder-Next) — Open-weight 80B MoE (3B active) coding-agent model. · area: ai-llm
- [Phi-4-reasoning-vision-15B](https://huggingface.co/microsoft/phi-4-reasoning-vision-15b) — Microsoft's open-weight 15B multimodal reasoning model. · area: ai-llm
- [Gemini 3.1 Flash-Lite](https://ai.google.dev/gemini-api/docs/models/gemini-3.1-flash-lite-preview) — Low-cost, low-latency Gemini model in preview. · area: ai-llm

## Worth learning next

- Event-driven agents: trigger a coding agent from a CI failure or an alert and give it read-only log access.
- Semi-formal reasoning templates for code review prompts (state assumptions, trace paths, conclude).
- Mixture-of-experts basics: total vs. active parameters and what that means for serving cost.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-radar-820-gpt-54-cursor
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ccd210bb0e4d2b)
