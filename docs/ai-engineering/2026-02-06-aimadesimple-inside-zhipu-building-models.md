---
title: "Inside Zhipu: How One of China's AI Tigers Thinks About Building Models [Livestreams]"
source: "Artificial Intelligence Made Simple"
date: 2026-02-06
topic: ai-engineering
tags: [llm-strategy, ai-agents, tool-use, training-data, coding-agents, open-weights]
link: "https://www.artificialintelligencemadesimple.com/p/inside-zhipu-how-one-of-chinas-ai"
gmail_thread: "19c31f835d544b0c"
---

## Summary

A recorded conversation with Zixuan Li of Zhipu AI (Z.ai), with a written companion guide. Zhipu's bet is a "good enough" model aimed at what most users actually do (coding help, homework checking, translation, role-play) rather than the hardest maths and science benchmarks. The guide covers how GLM-4.5 got good at agentic tool use by training on mapped task trajectories, the AutoGLM phone agent, the data economics that decide what is worth training, the GLM Coding Plan that pairs one model with many coding agents, inference partnerships, and where transformers and RL hit limits.

## Key takeaways

- Most agent failures come from the tool definitions, not the model or the system prompt: tool outputs that flood the context window and overlapping tool descriptions that leave the model unsure which tool to use. Expose only the tools a scenario needs, each with a distinct description.
- Zhipu trained tool use by breaking real agent products (Manus, Claude Code) into trajectories (which tools, in what order, with what reasoning between steps) and building scenario-specific training data from them, instead of generic tool-call examples.
- Data economics drive capability choices: in domains with plenty of data (coding, everyday tasks) the bottleneck is judging which response is best; in scarce domains (Olympiad maths) the bottleneck is even writing good training questions, which needs expert annotators.
- Strong coding ability underpins strong tool use, because function calls, state and error handling are code-shaped problems; Zhipu measures itself against Claude plus Claude Code rather than against general chat leaders.
- RL is a finishing tool (taking a skill from about 95% to 100%), not a way to lift a weak skill from 30%; supervised fine-tuning data stays the main lever.
- Aggregators such as OpenRouter and Vercel absorb launch-day inference load and rate limiting, and production integrations double as a real-world evaluation loop that no benchmark gives.

## Links

- [Inside Zhipu (post with livestream)](https://www.artificialintelligencemadesimple.com/p/inside-zhipu-how-one-of-chinas-ai) — The full 53-minute conversation with the companion guide summarised above. (not read: fetch limit)

## Packages and tools

- [GLM (Z.ai)](https://z.ai) — Zhipu's model family; GLM-4.5 is discussed for agentic tool use, and the GLM Coding Plan sells model access meant to pair with any coding agent. · area: ai-llm
- [AutoGLM](https://github.com/zai-org/Open-AutoGLM) — Zhipu's open-source phone-use agent, trained on screen-to-screen interaction paths; the community ported it from Android to iOS within two days. · area: ai-llm
- [Aider](https://github.com/Aider-AI/aider) — Terminal coding agent; some users report GLM plus Aider beating Claude plus Claude Code on certain workflows. · area: ai-llm
- [Cline](https://github.com/cline/cline) — VS Code coding agent and a Zhipu integration partner. · area: ai-llm
- [Kilo Code](https://github.com/Kilo-Org/kilocode) — Open-source coding agent named as one of the frontends paired with GLM. · area: ai-llm
- [Claude Code](https://www.anthropic.com/claude-code) — Anthropic's coding agent, the benchmark combination Zhipu compares against; about 7% of GLM Coding Plan users run GLM through it. · area: ai-llm
- [Manus](https://manus.im/) — General agent product Zhipu studied to understand multi-step tool-use workflows. · area: ai-llm
- [OpenRouter](https://openrouter.ai/) — Model aggregator acting as wholesale inference distribution for new GLM launches. · area: ai-llm

## Worth learning next

- Tool design for agents: writing non-overlapping tool descriptions, trimming tool output before it enters context, and loading tools per scenario (the same discipline as designing a clean API surface).
- How supervised fine-tuning on trajectories differs from RL fine-tuning, and when each is used.

## Source

- Issue on the web: https://www.artificialintelligencemadesimple.com/p/inside-zhipu-how-one-of-chinas-ai
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c31f835d544b0c)
