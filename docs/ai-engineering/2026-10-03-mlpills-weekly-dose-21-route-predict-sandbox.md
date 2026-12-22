---
title: "Weekly Dose #21 - Route Better, Predict Faster, Sandbox Everything"
source: "Machine Learning Pills"
date: 2026-10-03
topic: ai-engineering
tags: [llm-news, llm-cost, decision-models, agent-security, tabular-ml]
link: "https://mlpills.substack.com/p/weekly-dose-21-route-better-predict"
gmail_thread: "1a10251b2e648a84"
---

## Summary

A weekly roundup (26 September to 3 October 2026) of AI news with practical consequences for builders: GPT-6.1 Sol's pricing, Claude Sonnet 5.5's cheaper-per-task claim, Cloudflare's open Clef decision models, NVIDIA's Kumo Tabular foundation model, NVIDIA's OpenShell agent sandbox, and Gemini 4 Argon's million-token outputs. Each item has a "why it matters", the unspoken subtext and a practical takeaway; the Hacker News section is paid.

## Key takeaways

- The price table is a poor proxy for agent cost: GPT-6.1 Sol kept its headline token prices but halved cached input to $0.10 per million, and Sonnet 5.5 claims up to 30% lower cost per task at the same token prices by using fewer tokens. Measure cost per successful task on replayed production traces.
- Not every agent branch needs another LLM generation: Clef and Clef-flash (Apache 2.0, on Workers AI and Hugging Face) return typed decisions with probabilities for routing, escalation and handoff; benchmark one high-volume routing step on accuracy, calibration, p95 latency and cost.
- A prompt saying "don't touch this file" is not access control: OpenShell sandboxes agents with no direct network access and kernel-level filesystem and process filtering, and the Sentry reference design moves policy enforcement off the agent's host entirely. Treat the model as an untrusted component.
- Kumo Tabular (28M to 215M parameters, trained on synthetic tables) predicts new rows in one forward pass from labelled context rows, up to 10 classes; use it as a zero-training challenger baseline against tuned gradient boosting, checking calibration on held-out data.
- Gemini 4 Argon allows up to 1 million output tokens per trajectory; that also means an agent can be wrong for much longer and at greater cost, so checkpoints and stopping criteria matter more.
- To-do: add per-component observability so traces show which model, tool, cache miss, retry or routing decision drives cost and latency.

## Worth learning next

- Replaying production agent traces to compare models on cost per successful task
- Least-privilege sandboxing (containers, seccomp, egress allowlists) for agents that run code

## Source

- Issue on the web: https://mlpills.substack.com/p/weekly-dose-21-route-better-predict
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a10251b2e648a84)
