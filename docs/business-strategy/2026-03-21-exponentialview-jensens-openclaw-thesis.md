---
title: "Jensen's OpenClaw thesis"
source: "Exponential View (Azeem Azhar)"
date: 2026-03-21
topic: business-strategy
tags: [ai-industry, inference, ai-agents, nvidia, tokens]
link: "https://www.exponentialview.co/p/jensens-openclaw-thesis"
gmail_thread: "19d0fe39de07a1a5"
---

## Summary

Azeem Azhar picks up Jensen Huang's GTC 2026 line that "every company needs an OpenClaw strategy" and argues that AI's economics have moved from training to inference. He explains why decode, not prefill, is the bottleneck (and why Nvidia paid $20 billion for Groq), estimates a million-fold jump in inference demand in about two years, and uses his own agent setup as evidence. His central claim is that the "harness" (the product wrapped around a model, like a car around an engine) drives diffusion, and that companies treating tokens as an IT cost are falling behind. The section on what organisations should do is for paid subscribers.

## Key takeaways

- Inference has two phases with different bottlenecks: prefill processes input tokens in parallel and suits GPUs; decode emits one token at a time, is bound by memory bandwidth, and leaves most GPU cores idle. Nvidia's Vera Rubin plus Groq design claims 35x more throughput per megawatt than Blackwell.
- Demand maths: about 10,000x more compute per interaction (chat to reasoning to agents) times about 100x more users gives roughly a million-fold rise in inference demand in two years.
- Azhar's own usage went from 100,000-150,000 tokens a day in mid-2024 to about 100 million a day on average, peaking at 870 million in one day with an OpenClaw chief-of-staff agent and four specialist sub-agents.
- The debate on model capability walls misses the diffusion curve: a good harness on an older engine beats a great engine with no chassis. The harness moment came in late 2025, when Claude Code became reliable enough to leave running overnight.
- Tokens are a productive input like electricity or office space, not an IT line item; rationing them through a central cost centre slows adoption.

## Links

- [Nvidia's $20 billion Groq deal produces its first chip (Tom's Hardware)](https://www.tomshardware.com/tech-industry/semiconductors/nvidias-20-billion-groq-deal-produces-its-first-chip) — Nvidia unveiled the Groq 3 LPU at GTC 2026, an SRAM-based decode co-processor for the Vera Rubin platform, built by Samsung on 4nm and shipping in Q3 2026; it appears to have displaced the Rubin CPX accelerator.
- [From ChatGPT to a billion agents](https://www.exponentialview.co/p/from-chatgpt-to-a-billion-agents) — Earlier Exponential View piece arguing that 2025 would be the year agents move from chat assistants to billions of background workers handling multi-step tasks with tools; most of it is paywalled.
- [The hundred-million-token day](https://www.exponentialview.co/p/the-hundred-million-token-day) — Azhar logs 97 million tokens in one day through the Claude API and argues each tenfold jump in usage (1,000 tokens a day in 2022, then 10,000, 100,000, 1 million, 10 million) is a different kind of work, not just more of it.

## Packages and tools

- [OpenClaw](https://github.com/openclaw/openclaw) — Open-source personal AI agent harness that Azhar runs as an always-on chief of staff with sub-agents. · area: ai-llm
- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's coding agent, cited as the first harness reliable enough to run unattended overnight. · area: ai-llm

## Worth exploring next

- Prefill versus decode in LLM serving (KV cache, batching, speculative decoding) and why decode is memory-bandwidth bound.
- Token budgets as a cost model for agent workloads: how to meter, attribute and cap them per team.

## Source

- Issue on the web: https://www.exponentialview.co/p/jensens-openclaw-thesis
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d0fe39de07a1a5)
