---
title: "The Sequence Knowledge - 928: The Missing 5%: Why Distillation Is Harder Than It Looks"
source: "TheSequence"
date: 2026-09-08
topic: ml-fundamentals
tags: [distillation, evals, small-models, llm-training]
link: "https://thesequence.substack.com/p/the-sequence-knowledge-928-the-missing"
gmail_thread: "1a080a413cd0b2c1"
---

## Summary

An essay on what a distilled student model loses when it keeps "95% of the teacher's performance". Free preview only: the email stops after the opening, which argues that the missing 5% is not spread evenly and may hold the capabilities that matter most in production.

## Key takeaways

- A headline like "7B student keeps 95% of a 70B teacher" hides where the loss lands; check the behaviours your system depends on, not just aggregate benchmark scores.
- Likely casualties of distillation: knowing when it is confused, recovering after a failed tool call, judgment behind safety language, and reasoning that holds up when a problem takes an unfamiliar turn.
- Before swapping a smaller model into an agent loop, evaluate error recovery and out-of-distribution tasks specifically.

## Links

- [The Sequence Knowledge #928](https://thesequence.substack.com/p/the-sequence-knowledge-928-the-missing) — The full essay on distillation's hidden losses (not read: paywall, free preview only).

## Worth learning next

- Building task-specific evals (tool-call recovery, calibration) before replacing a frontier model with a cheaper one.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-knowledge-928-the-missing
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a080a413cd0b2c1)
