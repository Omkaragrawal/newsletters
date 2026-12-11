---
title: "AI Agent Engineering Interview #57 - The Context Reset Paradox"
source: "AI Interview Prep"
date: 2026-11-30
topic: ai-engineering
tags: [agent-harness, context-engineering, evals, interview-prep]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-57"
---

## Summary

An interview scenario: an agent loop degrades around iteration 15 (rushing, skipping steps, declaring victory early), fixed by summarising state between iterations. When upgrading to a stronger model, should that scaffolding stay? The answer treats each harness component as a bet against a specific model weakness and decides by ablation, not intuition.

## Key takeaways

- "Context anxiety": as the window fills, some models cut corners and wrap up early; Anthropic reported needing context resets for Sonnet but dropping them for Opus.
- Summarisation is lossy: it can drop exact stack traces, already-failed approaches and early edge cases, and it adds LLM calls and latency.
- Split the harness into compensating scaffolding (exists because of the model: forced summaries, "don't stop to ask" prompts, rigid plans) and structural harness (exists because of environment and risk: sandboxing, permissions, tests as definition of done, linters, token-budget-triggered context management).
- On every model upgrade, run harness ablation: tag each component with the failure it fixes, re-run long-horizon evals with it on and off, track success rate, tokens, wall-clock and where quality degrades, and delete components that give parity without them.
- "Remove the training wheels, never the brakes."

## Worth learning next

- Building long-horizon eval suites for your own agents so model upgrades can be ablated quickly.
- Context management strategies (compaction, memory files, sub-agents) in coding agents you use daily.
