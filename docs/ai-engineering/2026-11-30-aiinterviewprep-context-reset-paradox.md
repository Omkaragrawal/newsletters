---
title: "AI Agent Engineering Interview #57 - The Context Reset Paradox"
source: "AI Interview Prep"
date: 2026-11-30
topic: ai-engineering
tags: [agent-harness, context-engineering, evals, interview-prep]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-57"
gmail_thread: "1a22b88b51760641"
---

## Summary

An interview scenario: an agent loop degrades around iteration 15 (rushing, skipping steps, declaring victory early), fixed by summarising state between iterations. When upgrading to a stronger model, should that scaffolding stay? The answer treats each harness component as a bet against a specific model weakness and decides by ablation, not intuition.

## Key takeaways

- "Context anxiety": as the window fills, some models cut corners and wrap up early; Anthropic reported needing context resets for Sonnet but dropping them for Opus.
- Summarisation is lossy: it can drop exact stack traces, already-failed approaches and early edge cases, and it adds LLM calls and latency.
- Split the harness into compensating scaffolding (exists because of the model: forced summaries, "don't stop to ask" prompts, rigid plans) and structural harness (exists because of environment and risk: sandboxing, permissions, tests as definition of done, linters, token-budget-triggered context management).
- On every model upgrade, run harness ablation: tag each component with the failure it fixes, re-run long-horizon evals with it on and off, track success rate, tokens, wall-clock and where quality degrades, and delete components that give parity without them.
- "Remove the training wheels, never the brakes."

## Links

### Related papers (from the author's comment on the post)

- [Lost in the Middle: How Language Models Use Long Contexts](https://arxiv.org/abs/2307.03172) — Tests how models use long inputs on multi-document question answering and key-value lookup. Accuracy is highest when the relevant text sits at the start or end of the context and drops when it is in the middle, even for long-context models.
- [SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering](https://arxiv.org/abs/2405.15793) — Introduces SWE-agent and its purpose-built interface for navigating repos, editing files and running tests. It set state-of-the-art results on SWE-bench and HumanEvalFix and argues that interface design drives agent performance.
- [Agentless: Demystifying LLM-based Software Engineering Agents](https://arxiv.org/abs/2407.01489) — Replaces an autonomous agent with a fixed localize, repair and validate pipeline where the model makes no control-flow decisions. It solved 32% of SWE-bench Lite at about $0.70 per issue, the best open-source result at the time, and introduces a cleaned SWE-bench Lite-S subset.
- [LLMs Get Lost In Multi-Turn Conversation](https://arxiv.org/abs/2505.06120) — A large simulation comparing single-turn and multi-turn use of top LLMs across six generation tasks. Performance falls by 39% on average in multi-turn settings, mostly because answers become far less reliable rather than because ability drops.

## Packages and tools

- [Claude](https://www.anthropic.com/claude) — Anthropic's model family; the scenario upgrades from a Sonnet model to an Opus model and asks whether the old scaffolding should stay · area: ai-llm

## Worth learning next

- Building long-horizon eval suites for your own agents so model upgrades can be ablated quickly.
- Context management strategies (compaction, memory files, sub-agents) in coding agents you use daily.

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-57
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a22b88b51760641)
