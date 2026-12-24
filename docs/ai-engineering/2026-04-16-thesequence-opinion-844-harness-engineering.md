---
title: "The Sequence Opinion #844: Harness Engineering: The Operating System for Agentic Software"
source: "TheSequence"
date: 2026-04-16
topic: ai-engineering
tags: [agent-harness, ai-agents, context-engineering]
link: "https://thesequence.substack.com/p/the-sequence-opinion-844-harness"
gmail_thread: "19d95f970044aff8"
---

## Summary

An opinion essay that takes OpenAI's term "harness engineering" as a starting point and adds the author's own lessons from running agents on long tasks. The core claim is that getting a model to write code is a demo, while getting it to reliably build software is an engineering discipline. That discipline is about the environment around the model: tools, constraints, plans, observability, documentation and feedback loops. Only the opening and the first lesson heading are in the free email; the numbered lessons are paywalled.

## Key takeaways

- Treat the model as a capable but imperfect operator inside a designed environment: make good behaviour easy, bad behaviour visible and failure recoverable.
- On long-horizon work the bottleneck is rarely wording; it is structure, visibility, memory, validation and recovery, so the product is the harness, not the prompt.
- Lesson 1: when an agent fails, assume the environment is underbuilt before blaming the model.

## Links

- [Harness engineering (OpenAI)](https://openai.com/index/harness-engineering/) — OpenAI's post naming the pattern: building tools, constraints, plans, observability and feedback loops so Codex agents work reliably in production code. (not read: fetch limit)

## Worth learning next

- Build a small harness for a coding agent on a Node.js repo: test runner as verifier, lint rules as constraints, a plan file and logs of each step.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-opinion-844-harness
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d95f970044aff8)
