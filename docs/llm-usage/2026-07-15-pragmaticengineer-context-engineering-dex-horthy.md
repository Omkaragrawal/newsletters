---
title: "Context engineering with Dex Horthy"
source: "The Pragmatic Engineer"
date: 2026-07-15
topic: llm-usage
tags: [context-engineering, compaction, loop-engineering, agent-harness, coding-agents]
link: "https://newsletter.pragmaticengineer.com/p/context-engineering-with-dex-horthy"
gmail_thread: "19f669024fa3e494"
---

## Summary

Gergely Orosz interviews Dex Horthy, HumanLayer's CEO, who coined "context engineering" and wrote 12-Factor Agents. The episode notes list twelve lessons: why shipping unread AI code failed for his team, why today's coding models may degrade codebases, where the "dumb zone" of a context window starts, how intentional compaction works, and three ways to run a "software factory". It also covers harness engineering and slow nightly agent loops.

## Key takeaways

- Watch for the "dumb zone": output quality drops as the context fills. Dex stops around 300-400K tokens on a 1M-token model and around 100K on smaller ones, then starts fresh.
- Intentional compaction: one session reads lots of code and writes a research doc, the next turns tickets into a design doc, the next writes a plan from both; the human reviews the design and architecture, where models are weakest.
- Only four things matter in context: size, information quality (anything in context is treated as fact), missing information (the agent guesses to fill gaps) and trajectory. "You're completely right!" after repeated corrections signals a poisoned trajectory, so restart instead of arguing.
- Shipping code nobody reads failed within four months: a primary-key bug spread through the codebase, the model couldn't find it, and re-onboarding humans took three weeks.
- Benchmarks like SWE-bench reward reproducing a known fix and can't score bad architecture, so models may make codebases worse over time; a better eval would build 20 features in a row without seeing what's next.
- Three software-factory modes: no review (failed), review everything (about a 30-50% lift), or put human time where it has leverage (design, architecture, key decisions) and skip reviewing every line (2-3x faster, in his view).
- Start with the smartest model; optimise cost only at real scale, then move simple steps to cheap models (GPT-OSS-120B at about 1/1,000th of Opus's price).
- Slow loops: nightly agents each open one code-quality PR; a person still reads every PR before merging.

## Links

- [12-Factor Agents: principles for building reliable LLM applications](https://github.com/humanlayer/12-factor-agents) — Dex's guide, drawn from about 100 AI engineers who dropped agent frameworks for their own pipelines: own your prompts, own your context window, keep control flow explicit. (not read: fetch limit)
- [Improving Deep Agents with harness engineering (LangChain)](https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering) — LangChain on improving agent results by changing the harness (tools, prompts, loop) around the model. (not read: fetch limit)
- [Skill Issue: Harness Engineering for Coding Agents (HumanLayer)](https://www.humanlayer.dev/blog/skill-issue-harness-engineering-for-coding-agents) — HumanLayer's argument that most coding-agent failures are harness and context problems, not model limits. (not read: fetch limit)
- [Harness engineering for coding agent users (Martin Fowler)](https://martinfowler.com/articles/harness-engineering.html) — Fowler's site on how users of coding agents can shape the harness: instructions, tools and feedback loops. (not read: fetch limit)
- [How AI will change software engineering, with Martin Fowler](https://newsletter.pragmaticengineer.com/p/martin-fowler) — Earlier Pragmatic Engineer episode with Fowler on AI's effect on the craft. (not read: fetch limit)
- [Everything is a ralph loop (Geoffrey Huntley)](https://ghuntley.com/loop) — Huntley's essay on running coding agents in repeated loops against a fixed spec until it is met. (not read: fetch limit)
- [The creator of Clawd: "I ship code I don't read"](https://newsletter.pragmaticengineer.com/p/the-creator-of-clawd-i-ship-code) — Counterpoint episode with a developer who ships agent code without reading it. (not read: fetch limit)
- [Paul Graham, Live from Stockholm (YC Library)](https://www.ycombinator.com/library/Q7-paul-graham-live-from-stockholm) — Paul Graham talk mentioned in the conversation. (not read: fetch limit)
- [Dykstra's projection algorithm (Wikipedia)](https://en.wikipedia.org/wiki/Dykstra%27s_projection_algorithm) — Optimisation method Dex worked with earlier in his career. (not read: fetch limit)
- Book picks: [Refactoring](https://www.amazon.com/dp/0134757599), [Clean Code](https://www.amazon.com/dp/0132350882) and [The Pragmatic Programmer](https://www.amazon.com/dp/020161622X) — Classic code-design books recommended at the end. (not read: fetch limit)

## Packages and tools

- [HumanLayer](https://www.humanlayer.dev) — Dex's company; tooling to automate more of the software lifecycle with agents while keeping humans on key decisions. · area: ai-llm
- [GPT-OSS-120B](https://huggingface.co/openai/gpt-oss-120b) — OpenAI's open-weight model, suggested for cheap, simple pipeline steps at scale. · area: ai-llm

## Worth learning next

- Practise research, design, plan sessions with a Markdown hand-off doc between them on a real Node.js change.
- Set up a nightly agent loop that opens one small refactor PR, with tests as the gate.
- Read 12-Factor Agents alongside your own agent code and note which factors you break.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/context-engineering-with-dex-horthy
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f669024fa3e494)
