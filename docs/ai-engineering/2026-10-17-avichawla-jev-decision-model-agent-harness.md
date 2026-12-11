---
title: "Run Jev Inside an Open Agent Harness"
source: "Daily Dose of Data Science"
date: 2026-10-17
topic: ai-engineering
tags: [agents, agent-harness, fine-tuning, lora, ai-cost]
link: "https://blog.dailydoseofds.com/p/run-jev-inside-an-open-agent-harness"
---

## Summary

Many agent steps are really "pick one option from a short list", such as matching a client request to the right GitHub issue, yet they are usually paid for with full LLM generation. The issue shows a follow-up agent built on an open-source harness (TrueForge) that hands those picks to a decision model (Jev), which scores the choices and returns a calibrated confidence instead of generating text. On 40 test requests it matched the accuracy of letting Opus decide everything, at about 150x lower decision cost, with low-confidence picks escalated to Opus. The second half explains how to turn an LLM into such a decision model with a frozen backbone, LoRA and a new decision head.

## Key takeaways

- Route classification-style decisions to a scoring model and reserve the large LLM for low-confidence cases: in the test, that escalation caught 5 wrong matches.
- Recipe: freeze the backbone weights, add LoRA adapters, replace the language-model head with a decision head that scores each choice, apply softmax per question, and train with cross-entropy on the correct labels.
- One forward pass scores all choices for several questions at once (for example "which team" and "refund yes/no" for a support ticket).
- Calibrate on held-out examples after training so the predicted probabilities match observed accuracy; otherwise confidence-based routing is meaningless.
- A small local run on a 0.8B Qwen model went from 37% to 65% accuracy in 60 steps (about 10 minutes on 4 GB of VRAM).
- Harness tricks that keep context small: load tool definitions only when needed, write large tool outputs to files, process data in scripts rather than in the conversation, keep credentials out of the sandbox and hold writes for approval.

## Worth learning next

- Probability calibration (temperature scaling, reliability diagrams) for confidence-based routing
- LoRA fine-tuning of small open models for classification tasks
- Designing escalation paths between cheap and expensive models in an agent pipeline
