---
title: "Weekly Dose #26 - Cheaper Agents, Faster Gemini, and AI That Verifies Real Code"
source: "Machine Learning Pills"
date: 2026-11-13
topic: ai-engineering
tags: [model-routing, llm-cost, ai-agents, formal-verification, classification]
link: "https://mlpills.substack.com/p/weekly-dose-26-cheaper-agents-faster"
gmail_thread: "1a1d4874f66fecea"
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

## Links

### This week's news
- [Claude Fable 5.2 and Mythos 5.2 announcement](https://x.com/claudeai/status/2119867114450268322) — Anthropic's post on Fable 5.2, which the issue says is up to 30 percent faster than 5.1 with lower API prices and an optional fast mode, while Mythos 5.2 is limited to vetted security and life-science organisations. (not read: failed)
- [Gemini 4 Hydrogen announcement](https://x.com/GoogleDeepMind/status/2120940338869055788) — Google DeepMind's post on a fast model for coding and agent work with a 1M-token context and four reasoning levels, plus an orchestrator in Antigravity that switches models during a task. (not read: failed)
- [Gemini Decisions API announcement](https://x.com/Google/status/2120583966272983331) — Google's post on a non-generative API that returns probabilities for yes/no, multiple-choice or rubric questions, up to 1,000 per request, with input-only pricing. (not read: failed)
- [Muse Ember announcement](https://x.com/AIatMeta/status/2119853591703998787) — Meta's post on its smallest hosted Muse model for repetitive agent steps such as tool calls, extraction and routing, with cheaper pricing below 200K prompt tokens. (not read: failed)
- [AlphaProof Code verifies Signal's library](https://x.com/GoogleDeepMind/status/2120484246401777737) — DeepMind's post on using agents and human-reviewed specs to produce over 6 million lines of Lean proofs for libsignal in about four weeks, linked to the compiled code. (not read: failed)

## Packages and tools

- [Claude Fable 5.2](https://www.anthropic.com/claude-fable-and-mythos-5-2) — Anthropic's top model; this release is faster than 5.1 and cheaper at $8/$40 per million input/output tokens · area: ai-llm
- [Gemini 4 Hydrogen](https://ai.google.dev/) — Google's fast coding and agent model, available through the Gemini API and AI Studio at $1.50/$7.50 per million tokens · area: ai-llm
- [Gemini Decisions API](https://ai.google.dev/) — New Google API backed by the Gemini Decision 1 model that returns structured probabilities for bounded decisions instead of text · area: ai-llm
- [Google Antigravity](https://antigravity.google/) — Google's agentic coding environment, whose Orchestrator feature can switch models in the middle of a task · area: ai-llm
- [Muse Ember](https://ai.meta.com/muse) — Meta's low-cost hosted model for high-volume agent steps, served through the Meta Model API · area: ai-llm
- [AlphaProof Code](https://deepmind.google/) — DeepMind's AI-assisted formal verification system, applied here to Signal's cryptographic library · area: security
- [libsignal](https://github.com/signalapp/libsignal) — Signal's reference implementation of its protocol and cryptographic primitives, the target of the verification work · area: security
- [Lean](https://lean-lang.org/) — Proof assistant and language in which the machine-checked proofs were written · area: testing

## Worth learning next

- Building a model router with escalation (cheap model first, strong model on low confidence) in a Node.js LLM service.
- Replacing generative LLM calls used for classification with structured-output or classic ML classifiers.

## Source

- Issue on the web: https://mlpills.substack.com/p/weekly-dose-26-cheaper-agents-faster
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1d4874f66fecea)
