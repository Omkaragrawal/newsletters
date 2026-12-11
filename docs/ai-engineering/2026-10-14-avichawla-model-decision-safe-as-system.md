---
title: "A Model Decision Is Only as Safe as the System That Executes It"
source: "Daily Dose of Data Science"
date: 2026-10-14
topic: ai-engineering
tags: [ai-agents, guardrails, code-review, speculative-decoding, kv-cache, gpu]
link: "https://blog.dailydoseofds.com/p/a-model-decision-is-only-as-safe"
---

## Summary

The main piece (sponsored by an AI code review tool) builds an incident-response agent where a model picks from a fixed set of actions and returns a probability for each, and a policy layer decides whether the chosen action may run. The generated code passed all 46 tests, yet review found that when the chosen action was missing from the probability map, the code used the highest probability of any option as its confidence, which could let a low-confidence "page the team" through the gate. Review also found a stored XSS path from the API through shared state to the dashboard, missing authorization, an unrestricted model URL, and a fixture mode that could fall through to live calls. Two shorter sections explain why local decoding on a laptop is capped by memory bandwidth and how speculative decoding beats it, and list the four parts of GPU memory used during LLM inference.

## Key takeaways

- Keep model judgment and execution separate: a policy gate should decide whether a proposed action becomes a tool call, using thresholds (e.g. act, gather more evidence, or hand to a human).
- Never "repair" a missing confidence value with another option's score; treat malformed model output as zero confidence or route it to human review.
- Tests built from well-formed fixtures will not catch bugs in how the system handles unexpected model responses; test the contract, including missing fields.
- Safety properties that span several files need review along the runtime data flow, not file by file.
- Untrusted text that enters via an API and is later rendered in a dashboard is a stored XSS risk; encode on output and add ownership checks to every endpoint.
- Single-token decoding is bounded by memory bandwidth divided by model size; speculative decoding verifies several drafted tokens per pass to get past that ceiling.
- GPU memory for serving = weights + KV cache (grows with context and concurrency) + peak activations/workspace + runtime overhead, so a model that loads can still run out of memory under load.

## Worth learning next

- Build a small Node.js agent loop with a schema-validated model response and an explicit policy gate before any tool call, plus tests for malformed responses.
- Learn the KV cache sizing formula and how grouped-query attention reduces it, to estimate GPU needs before deploying a model on Kubernetes.
