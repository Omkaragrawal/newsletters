---
title: "How Do LLMs Work?"
source: "Daily Dose of Data Science"
date: 2026-02-13
topic: ml-fundamentals
tags: [llm-fundamentals, next-token-prediction, sampling, temperature, generative-ui]
link: "https://blog.dailydoseofds.com/p/how-do-llms-work-f2b"
gmail_thread: "19c53b95412a83a9"
---

## Summary

A visual explainer of how a trained LLM produces text. It starts from conditional probability (the chance of A given that B happened), then frames generation as repeatedly estimating the probability of every possible next token given the tokens so far, with the trained weights being the parameters of that distribution. Always taking the most likely token gives repetitive output, so models sample instead, and temperature reshapes the softmax before sampling. The issue opens with a pointer to two Generative UI resources (MCP Apps, A2UI and AG-UI) and closes with a link to the author's Llama 4 pre-training walkthrough.

## Key takeaways

- An LLM is a next-token predictor: for each step it computes P(next token | all previous tokens) over the whole vocabulary, and pre-training is supervised learning of that distribution.
- Greedy decoding (always the top token) makes text repetitive and dull, which is why production models sample from the distribution instead.
- Temperature divides the logits before softmax: low values concentrate probability on the top token (close to greedy, more deterministic), high values flatten the distribution (more random, more errors).
- For backend use (extraction, classification, JSON output) use low temperature; raise it only for creative or brainstorming tasks.
- Generative UI is becoming a standard layer for agent apps: MCP Apps (Anthropic), A2UI (Google) and AG-UI (CopilotKit) let an agent render and update UI at runtime instead of returning only text.

## Links

- [The Developer's Guide to Generative UI in 2026](https://www.copilotkit.ai/blog/the-developer-s-guide-to-generative-ui-in-2026) — CopilotKit's guide to what generative UI means, the A2UI and MCP Apps specs, three practical patterns and how AG-UI keeps agent state, tools and UI in sync. (not read: fetch limit)
- [Generative UI examples (CopilotKit on GitHub)](https://github.com/CopilotKit/generative-ui) — Runnable examples of the static, declarative and open-ended generative UI patterns with AG-UI, A2UI and MCP Apps. (not read: fetch limit)
- [4 Stages of Training LLMs from Scratch](https://blog.dailydoseofds.com/p/4-stages-of-training-llms-from-scratch-f5e) — The earlier visual this issue builds on: random initialisation, pre-training, instruction tuning, preference tuning and reasoning fine-tuning. (not read: fetch limit)
- [Implementing Llama 4 from scratch](https://blog.dailydoseofds.com/p/implementing-llama-4-from-scratch) — Walkthrough of pre-training a small Llama 4 style model: character-level tokenizer, multi-head self-attention with RoPE, sparse mixture-of-experts MLPs, RMSNorm, residuals, causal masking, then training and generation. (not read: fetch limit)

## Packages and tools

- [CopilotKit](https://github.com/CopilotKit/CopilotKit) — Framework for in-app AI copilots and agent UIs; author of the AG-UI protocol. · area: ai-llm

## Worth learning next

- Decoding strategies beyond temperature: top-k, top-p (nucleus) and why temperature 0 is still not fully deterministic on GPUs.
- Structured output (JSON schema, constrained decoding) for using LLMs safely from a Node.js backend.
- AG-UI and MCP Apps if you plan to build agent-driven UIs on top of your APIs.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/how-do-llms-work-f2b
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c53b95412a83a9)
