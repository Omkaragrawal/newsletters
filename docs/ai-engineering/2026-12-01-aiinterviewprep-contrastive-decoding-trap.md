---
title: "AI Agent Engineering Interview #58 - The Contrastive Decoding Trap"
source: "AI Interview Prep"
date: 2026-12-01
topic: ai-engineering
tags: [agent-harness, prompt-optimization, decoding, interview-prep]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-58"
gmail_thread: "1a231917cf94c2e5"
---

## Summary

A paid interview-prep post; only the opening is public. The visible question asks how to optimise an agent harness (prompts, tools, memory logic, workflow code) that has no gradient, and what an optimiser LLM must see to propose a better harness rather than just a different one. The subtitle teases a second point on contrastive decoding: it assumes the small "amateur" model is always wrong, so when both models agree the useful signal cancels out and decoding picks tail noise. The detailed techniques are behind the paywall.

## Key takeaways

- Asking a stronger LLM to "improve the prompt" and keeping the higher-scoring version is a random walk with a judge, not optimisation: without failure signal it polishes wording while the same failure repeats.
- Treat the optimiser LLM's context window as the gradient: you have to build the signal (what failed and why) yourself and feed it in as text.
- Contrastive decoding (expert logits minus amateur logits) breaks down where both models agree, since subtracting cancels the real signal and amplifies low-probability tokens.
- Rest of the answer (what exactly the optimiser must see) not available: paywall.

## Links

- [AI Agent Engineering Interview #58](https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-58) — The post; only the question, the wrong answer and the core mental model are public (not read: paywall for the rest).

## Worth learning next

- Prompt/harness optimisation methods that use execution traces as feedback (e.g. reflective prompt evolution).
- Contrastive and speculative decoding: how a small model is used alongside a large one.

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-58
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a231917cf94c2e5)
