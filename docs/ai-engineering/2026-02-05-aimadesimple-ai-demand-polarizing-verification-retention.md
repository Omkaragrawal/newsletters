---
title: "A quick note about this newsletter"
source: "Artificial Intelligence Made Simple"
date: 2026-02-05
topic: ai-engineering
tags: [ai-industry, kv-cache, ai-evals, agent-memory, inference-cost]
link: "https://www.artificialintelligencemadesimple.com/p/a-quick-note-about-this-newsletter"
gmail_thread: "19c2abf875156a49"
---

## Summary

A paid-subscription appeal from Devansh that carries a full copy of a recent paywalled analysis of how AI is really used. Built on the OpenRouter "100 trillion token" usage study, it argues that demand is polarising rather than spreading: long-context programming and role-play/creative chat are growing while translation, casual Q&A and one-off help stay thin. The split is explained by verification cost, and retention data (the "Glass Slipper" effect) suggests value settles in the layers that keep state intact (memory, orchestration, recovery, cache management) rather than in the models themselves.

## Key takeaways

- Programming is where agentic AI compounds because its output can be checked cheaply: run the code and tests, and the environment tells you what failed. Legal or financial work cannot be "executed", so automation stalls on expensive human review.
- Most domains have no verification layer at all, so even crude additions (an uncertainty estimate, a second or third judge model) give outsized gains; going from 0 to 20% on several evaluation dimensions beats moving one from 70 to 75%.
- Price elasticity is fractured by task: in failure-intolerant, long-context agentic work, users stick with a setup that works and cheaper models do not pull demand; low-stakes chat switches freely.
- Glass Slipper effect: a model that first fits a previously unsolved workload keeps that cohort (about 40% retention at month 5 for the mid-2025 Gemini 2.5 Pro and Claude 4 Sonnet cohorts), while later cohorts churn fast.
- For long agentic sessions, losing KV cache state (GPU memory pressure or routing to another server) forces recompute that can raise inference cost by roughly an order of magnitude, even as per-token prices fall; session affinity and cache tiers matter.
- Early AI gains show up as compression (fewer retries, less rework, shorter cycles) before they show up as revenue.

## Links

- [State of AI: An Empirical 100 Trillion Token Study with OpenRouter](https://arxiv.org/abs/2601.10088) — The OpenRouter and a16z study of usage by task, context length and cohort retention that the analysis is built on, including the Glass Slipper retention framing. (not read: fetch limit)
- [a16z State of AI](https://a16z.com/state-of-ai/) — a16z's page for the same OpenRouter usage report. (not read: fetch limit)
- From Gold Miners to AI Titans: The Sectors Driving 2025 Returns — Market data the author uses to show returns pooling in slow-to-scale constraints (miners, semiconductor equipment); only a tracking link was given. (not read: failed)
- [How One Startup is Breaking Nvidia's Memory Bottleneck](https://www.artificialintelligencemadesimple.com/p/how-one-startup-is-breaking-nvidias) — The newsletter's earlier deep dive on Weka and the "recompute tax" of evicted KV cache in agentic workloads (filed as its own note). (not read: fetch limit)
- [The Hardware Lottery](https://arxiv.org/abs/2009.06489) — Sara Hooker's essay on research ideas winning because they suit available hardware and software, cited as an example of tech co-evolution around GPUs. (not read: fetch limit)
- Latent-space evaluation and multi-judge systems — The newsletter's earlier piece on using several imperfect judges to shrink the error surface in domains without cheap verification; only a tracking link was given. (not read: failed)

## Packages and tools

- [OpenRouter](https://openrouter.ai) — API gateway that routes requests across many LLM providers; its usage data underpins the study. · area: ai-llm

## Worth learning next

- KV-cache reuse, prefix caching and session affinity in LLM serving, and how cache eviction changes the cost of long agent runs.
- Designing automated verification (tests, schema checks, multi-judge evals) for LLM features outside code generation.

## Source

- Issue on the web: https://www.artificialintelligencemadesimple.com/p/a-quick-note-about-this-newsletter
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c2abf875156a49)
