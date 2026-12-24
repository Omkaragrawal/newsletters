---
title: "CODE Connections 21: May–July Training + Q‑Day (Quantum security) + State of Fabric Houston"
source: "CODE Magazine"
date: 2026-05-01
topic: llm-usage
tags: [local-llm, ai-cost, implementation-prompts, post-quantum-cryptography, microsoft-fabric]
link: ""
gmail_thread: "19de488343897cd9"
---

## Summary

The May CODE Connections newsletter is mostly a calendar of CODE training classes and free webinars (a Q-Day webinar on quantum threats to cryptography, a June series on local AI), but it carries several useful reads. John Miller's greenfield series reaches implementation prompts that turn architecture into slice-by-slice coding instructions; Ginger Grant covers Microsoft Fabric's new Plan feature; and three "worth your time" pieces argue about AI cost: when to self-host models, why local AI gives predictable performance, and an NVIDIA executive saying compute can cost more than the people doing the work.

## Key takeaways

- "AI saves money" is not automatic: NVIDIA's Bryan Catanzaro says compute cost can exceed employee cost, so measure token burn and infrastructure cost per workload before scaling agents.
- Decide API versus self-hosted GPUs with numbers, and consider hybrid routing (cheap or local model first, frontier API when needed); the referenced blog includes vLLM, Kubernetes and Python router snippets.
- Local AI (for example Open WebUI on Docker) trades some quality for predictable performance, fixed cost and data control, a hedge as coding-agent limits tighten.
- Harvest-now-decrypt-later means quantum risk is current for long-lived data; inventory which cryptographic primitives you depend on.
- Implementation prompts should translate architectural intent into disciplined, one-slice-at-a-time instructions rather than one big "build it" prompt.

## Links

### CODE blogs

- [AI-Assisted Greenfield Software Development, Part 7: Implementation Prompts](https://codemag.com/Blog/AIPractitioner/AIAGSD7) — John Miller on writing prompts that turn architecture into slice-by-slice coding instructions. (not read: fetch limit)
- [Plan: The Most Interesting Thing That Came Out of FabCon in April 2026](https://codemag.com/Blog/fabric-intelligence/fabric-plan) — Ginger Grant on Fabric Plan, built from a partnership with Lumel's EPM tool: import from semantic models or Excel, ML forecasts, what-if analysis and validation against history. (not read: fetch limit)

### Worth your time

- Your influence matters more than you thought — A blog with numbers-backed criteria for staying on model APIs versus running your own GPUs, plus a hybrid router, vLLM deployment and Kubernetes configs. (not read: failed)
- Go local or go broke (a practical case for local AI) — Philipp Bauer's argument for personal AI sovereignty with an Open WebUI plus Docker starting point. (not read: failed)
- [Nvidia executive: cost of AI is greater than cost of employees](https://fortune.com/2026/04/28/nvidia-executive-cost-of-ai-is-greater-than-cost-of-employees/) — Fortune on Bryan Catanzaro saying his team's compute spend exceeds its payroll. (not read: fetch limit)

### Magazine

- [AI-Assisted Development with Gemini](https://codemag.com/Article/266021/AI-Assisted-Development-with-Gemini) — Sahil Malik's May/June 2026 article on what you can get from Gemini on a free plan. (not read: fetch limit)

## Packages and tools

- [Open WebUI](https://github.com/open-webui/open-webui) — Self-hosted chat UI for local and remote models, runs on Docker · area: ai-llm
- [vLLM](https://github.com/vllm-project/vllm) — High-throughput LLM inference server for self-hosted models · area: ai-llm
- [Microsoft Fabric](https://www.microsoft.com/en-us/microsoft-fabric) — Analytics platform; new Plan feature for budgeting and forecasting · area: databases-orms
- [Syncfusion](https://www.syncfusion.com/) — UI component suite included with eligible Visual Studio subscriptions · area: frontend-ui

## Worth learning next

- Build a small cost model for an agent workload: tokens per task, tasks per day, API price versus a vLLM node on Kubernetes.
- Post-quantum basics: which TLS and signing primitives are at risk and what crypto-agility means for a Node.js backend.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19de488343897cd9)
