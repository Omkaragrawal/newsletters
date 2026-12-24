---
title: "How OpenAI Optimized AI Agents For Scale"
source: "Engineering Leadership"
date: 2026-07-30
topic: ai-engineering
tags: [agent-harness, inference-optimization, websockets, prompt-caching, speculative-decoding, kubernetes]
link: "https://newsletter.eng-leadership.com/p/how-openai-optimized-ai-agents-for"
gmail_thread: "19faf7194c43b580"
---

## Summary

Gregor Ojstersek interviewed members of OpenAI's Core Agent, Agent Harness and API teams about the optimisations behind Codex and ChatGPT Work, which have grown to roughly 10M users. He splits agent efficiency into three layers (agent harness, API, model inference) and goes beyond model choice (the GPT-5.6 Sol, Terra and Luna tiers) to infrastructure changes in each. The piece overlaps with ByteByteGo's article on the same topic the same day but adds concrete impact numbers and interview details: which API metrics matter, availability targets, and how they run REST and WebSocket APIs side by side.

## Key takeaways

- Sending only new items over a persistent WebSocket, with conversation state kept on the server, made end-to-end execution roughly 40% faster than resending full context over REST.
- The API team tracks time to first token (TTFT), time between tokens (TBT) and end-to-end time, with TTFT treated as the most important; availability (99.99% target) is prioritised over raw speed.
- REST and WebSocket APIs run side by side on the same core logic; REST stays as a fallback for poor networks, and deploys must reconnect many long-lived WebSocket clients.
- Kubernetes nodes with the same instance type had different CPU generations; older CPUs used about 2x the CPU for the same work, and shifting traffic to newer ones improved TTFT by 20%.
- GPT-5.6 Sol, working in Codex, autonomously optimised production GPU kernels (written in OpenAI's Triton and Gluon), cutting end-to-end serving cost by 20%, and improved speculator training, raising token-generation efficiency by more than 15%.
- Load balancing happens twice: globally by geography, capacity and accelerator type, then within a cluster by load, context length and cache availability.
- The harness uses deferred discovery for MCP tools and skills, caps tool output at 10k tokens by default, and relies on stable prompt prefixes for caching; their performance dashboards are mostly generated on demand by an internal data agent.

## Links

- [Triton](https://github.com/triton-lang/triton) — OpenAI's open-source language and compiler for writing GPU kernels; the model was trained on it, which helped it optimise production kernels. (not read: fetch limit)
- [Inside our in-house data agent (OpenAI)](https://openai.com/index/inside-our-in-house-data-agent/) — OpenAI's post on the internal agent staff use to answer data questions and build dashboards on demand. (not read: fetch limit)

## Packages and tools

- [Triton](https://github.com/triton-lang/triton) — Open-source GPU programming language and compiler maintained by OpenAI. · area: ai-llm
- [Gluon](https://github.com/triton-lang/triton) — Lower-level GPU programming language from the Triton project, also maintained by OpenAI. · area: ai-llm
- [Codex](https://openai.com/codex/) — OpenAI's coding agent whose infrastructure is described. · area: ai-llm
- [Grafana](https://grafana.com/) — Dashboarding tool mentioned alongside OpenAI's on-demand data-agent dashboards. · area: observability

## Worth learning next

- Running WebSocket and REST endpoints on one service core in Node.js, with graceful reconnects on deploy.
- Measuring TTFT, TBT and end-to-end latency for LLM features in your own APIs.
- Checking CPU model heterogeneity in a Kubernetes cluster (node labels, `lscpu`) before capacity planning.

## Source

- Issue on the web: https://newsletter.eng-leadership.com/p/how-openai-optimized-ai-agents-for
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19faf7194c43b580)
