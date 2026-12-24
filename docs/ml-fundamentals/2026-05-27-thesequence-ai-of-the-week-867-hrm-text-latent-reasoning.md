---
title: "The Sequence AI of the Week #867: Thinking in Latents: Why Sapient's HRM-Text Is a Quiet Rebuke to Chain-of-Thought"
source: "TheSequence"
date: 2026-05-27
topic: ml-fundamentals
tags: [reasoning-models, chain-of-thought, latent-reasoning, small-models, llm-architecture]
link: "https://thesequence.substack.com/p/the-sequence-ai-of-the-week-867-thinking"
gmail_thread: "19e6921ba52cd00c"
---

## Summary

An opinionated look at Sapient Intelligence's HRM-Text, which carries their Hierarchical Reasoning Model idea from puzzles into language. The author argues that chain-of-thought is a workaround for transformers' fixed depth: the model "rents" sequential compute by writing intermediate steps out as tokens. HRM-Text instead gives the architecture variable internal depth, so reasoning happens in the latent space rather than in the token stream. Free preview only: the email stops before the details of what Sapient built and what it proves.

## Key takeaways

- A fixed-depth transformer (for example 70 layers) sits in shallow complexity classes (AC0/TC0), so a single forward pass cannot solve problems that need long sequential computation.
- Chain-of-thought works around that by pushing every intermediate step out of the residual stream into human-language tokens and back through the embeddings: like a CPU spilling every register to disk as plain English.
- Sapient's bet is not a bigger model or more CoT training data but variable, internal depth: iterate in latent space and emit only the answer.
- If latent reasoning holds up, it could mean small models that reason well with far fewer output tokens, so lower latency and cost than visible reasoning traces.

## Links

- [The Sequence AI of the Week #867](https://thesequence.substack.com/p/the-sequence-ai-of-the-week-867-thinking) — The full analysis of HRM-Text's architecture and what it does and doesn't prove yet (not read: paywall).

## Worth learning next

- The original Hierarchical Reasoning Model paper (a slow high-level module and a fast low-level module that loop) and how it differs from looped or recurrent-depth transformers.
- Why reasoning tokens drive LLM API cost and latency, and when a latent-reasoning model would change that trade-off.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-ai-of-the-week-867-thinking
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e6921ba52cd00c)
