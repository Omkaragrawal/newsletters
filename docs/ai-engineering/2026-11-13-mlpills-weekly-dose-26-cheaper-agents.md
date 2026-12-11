---
title: "Weekly Dose #26 - Cheaper Agents, Faster Gemini, and AI That Verifies Real Code"
source: "Machine Learning Pills"
date: 2026-11-13
topic: ai-engineering
tags: [model-routing, llm-cost, ai-agents, formal-verification, classification]
link: "https://mlpills.substack.com/p/weekly-dose-26-cheaper-agents-faster"
---

## Summary

A weekly AI news digest (7 to 13 November 2026) framed for builders. It covers Anthropic's Fable 5.2, Google's Gemini 4 Hydrogen with in-task model orchestration, Google's non-generative Decisions API for classification, Meta's low-cost Muse Ember model for repetitive agent steps, and DeepMind's AlphaProof Code for AI-assisted formal verification of Signal's library. The common thread is specialisation: route each step to the cheapest model or deterministic tool that can do it, and verify results independently.

## Key takeaways

- Fable 5.2 pricing dropped to $8/$40 per million input/output tokens (fast mode $16/$80), but Anthropic still recommends Opus 5.5 as the default and Fable as an advisor/orchestrator for the hardest problems.
- Gemini 4 Hydrogen ($1.50/$7.50, 1M context, four reasoning levels) plus an orchestrator that switches models mid-task reached near-frontier success with 24% less quota and 19% faster runs in Google's tests.
- Many LLM calls are really classification/routing; a decision model (yes/no, multiple choice, rubric) returns calibrated probabilities at ~150 to 250 ms and input-only pricing, but calibration must be validated on your labels.
- Cheap workhorse models (Muse Ember at $0.10/$0.50 under 200K tokens, higher beyond) pair with a strong planner for agent workflows; check long-context pricing tiers before switching.
- AI-assisted formal verification produced 6M+ lines of machine-checked Lean proofs for libsignal, tied to compiled code; guarantees are only as good as the human-reviewed specs.
- Evaluate models on whole tasks: success rate, total tokens, latency, retries and cost per successful task, not benchmark headlines.

## Worth learning next

- Building a model router with escalation (cheap model first, strong model on low confidence) in a Node.js LLM service.
- Replacing generative LLM calls used for classification with structured-output or classic ML classifiers.
