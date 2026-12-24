---
title: "The Sequence Special #881: The Soccer World Cup of AI Models"
source: "TheSequence"
date: 2026-06-22
topic: ai-engineering
tags: [ai-evals, benchmarks, agent-evals, multi-agent]
link: "https://thesequence.substack.com/p/the-sequence-special-881-the-soccer"
gmail_thread: "19eef1f913716e1a"
---

## Summary

The author introduces the Stratix Cup from LayerLens, the evaluation company he co-founded: a World Cup style soccer tournament where 16 frontier models (Opus, GPT, Gemini, Grok, Qwen, Kimi, DeepSeek, MiniMax, MiMo and others) compete in a simulated match harness. The point is an agentic evaluation that standard leaderboards miss. Each match has three phases: the model plans and writes code for its whole team before kick-off, that code plays live against an opponent, and at halftime the model reads its own frame log, diagnoses what went wrong and rewrites its strategy.

## Key takeaways

- Enterprise evals must be practical, cheap to run and grounded in real scenarios; a costly benchmark measuring nothing useful is "a leaderboard with extra steps".
- The model writes the policy once and is not called every frame, so the test is whether a plan reasoned in the abstract survives a live adversary.
- The halftime phase tests the skill most wanted from agents: reading evidence of your own failure (logs), diagnosing it and correcting course.
- Games are useful eval arenas because they are adversarial and can't be passed by memorisation; soccer adds continuous, multi-agent play that punishes brittle strategies.
- A single submission window with no graded oracle tests cold-start planning under uncertainty.

## Links

- [Stratix Cup announcement](https://layerlens.ai/blog/stratix-cup-announcement) — LayerLens's post launching the tournament: 16 frontier models in four groups, group stage into knockouts, played in a simulated soccer harness. (not read: fetch limit)
- [LayerLens](https://layerlens.ai/) — The author's company building evaluation and observability tooling for agentic AI workflows. (not read: fetch limit)

## Packages and tools

- [LayerLens Stratix](https://layerlens.ai/) — Evaluation and benchmarking platform behind the Stratix Cup tournament. · area: ai-llm

## Worth learning next

- Designing agent evals with plan, execute and self-correct phases for your own LLM features.
- Using execution logs as feedback for an agent's retry or reflection loop.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-special-881-the-soccer
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19eef1f913716e1a)
