---
title: "The Sequence Chat - Issue 997: Goodfire's Eric Ho Talks About Mechanistic Interpretability, Neuron Atlas and Technical Alignment"
source: "TheSequence"
date: 2026-12-21
topic: ml-fundamentals
tags: [alignment, ai-research, llm-security, monitoring]
link: "https://thesequence.substack.com/p/the-sequence-chat-issue-997-goodfires"
gmail_thread: "1a2987f84af3290e"
---

## Summary

An interview with the CEO of Goodfire, an AI interpretability company, on what it means to actually understand a neural network. It covers the Neuron Atlas (individual neurons turned out to be more readable than expected), "mechanistic shaping" (using internal signals during training so a model learns the right behaviour for the right reasons), safety monitors that read model internals in production, and a call for a "Human Genome Project for AI" to reverse-engineer a frontier model.

## Key takeaways

- Monitoring a model's internal activations is reported to be faster, cheaper and more accurate than judging its outputs or chain-of-thought, adds almost no latency, and works as one layer in a cascade of guardrails rather than a replacement.
- Chain-of-thought monitoring is losing value as models get more capable, because the written reasoning is not guaranteed to be faithful to the computation that produced the answer.
- To explain a neuron, first look at which neurons feed it and which read from it (its computational role), then at the inputs that make it fire; example: a neuron that fires across languages on the idea that something will "never be known".
- Mechanistic shaping adds a signal about *how* the model should solve a task on top of the reward for solving it; it was used to stop sycophancy and reward hacking in post-training, and the monitoring signal can be recovered afterwards with a new probe (non-linear or at another layer).
- Larger models seem to have crisper internal representations than small ones, so they may be more legible than expected.
- To keep AI-agent-run interpretability experiments from piling up contradictory claims, Goodfire is building automatic verification of causal claims ("Lean for interpretability") and a structured database of every finding with the code that produced it.

## Links

- [The Sequence Chat - Issue 997](https://thesequence.substack.com/p/the-sequence-chat-issue-997-goodfires) — The interview itself, read from the email: background, Neuron Atlas, mechanistic shaping, internal safety monitors, the Human Genome Project for AI, open problems and a 2027 prediction.

## Packages and tools

- [Goodfire](https://www.goodfire.ai/) — Interpretability research company behind the Neuron Atlas and internal-signal safety monitors discussed in the interview. · area: ai-llm

## Worth learning next

- How probes on model activations work (linear vs non-linear probes) and how they could back a cheap guardrail in front of an LLM feature.
- Layered guardrails for LLM features in a Node.js backend: input filters, output judges and cost/latency budgets for each layer.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-chat-issue-997-goodfires
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2987f84af3290e)
