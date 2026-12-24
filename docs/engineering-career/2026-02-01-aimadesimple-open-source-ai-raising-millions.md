---
title: "Why Open Source AI is Suddenly Raising Hundreds of Millions of Dollars"
source: "Artificial Intelligence Made Simple"
date: 2026-02-01
topic: engineering-career
tags: [open-source, sglang, kv-cache, ai-industry, strategy]
link: "https://www.artificialintelligencemadesimple.com/p/why-open-source-ai-is-suddenly-raising"
gmail_thread: "19c17d8b0455b7d2"
---

## Summary

The essay uses three recent deals (Databricks' new raise, SGLang spinning out as RadixArk, and Google's partnership with and investment in Sakana AI) to argue that open source in AI is a way to earn serious expert attention before revenue exists. It separates two strategies: "infrastructure capture", where engineers adopt an open tool until teams depend on it, and "authority formation", where open research shows a team's taste to labs, hyperscalers and investors. The author's advice is to pick one path and not blur the two.

## Key takeaways

- Open code wins expert mindshare because it can be inspected: a staff engineer can profile it, read the scheduler and benchmark it on their own workload instead of trusting a pitch.
- SGLang spread on a concrete technical edge: RadixAttention reuses the KV cache across calls with shared prefixes, which matters for workloads like coding assistants that resend the same file again and again.
- Infrastructure capture lowers execution risk and is monetised through hosted service, support and enterprise hardening of something teams already depend on; authority formation lowers epistemic risk and is paid back in partnerships and distribution.
- Open strategies fail when they draw attention without creating dependency or authority (stars but no pricing power); mixing both signals usually leaves a project stuck in the middle.
- Inference is ongoing operating cost that grows with usage, unlike one-off training spend, which is why inference engines became a fought-over layer.

## Packages and tools

- [SGLang](https://github.com/sgl-project/sglang) — Open-source LLM inference engine from Berkeley with RadixAttention for KV-cache reuse across calls; now commercialised as RadixArk. · area: ai-llm
- [Apache Spark](https://github.com/apache/spark) — Cited as the original open-source-to-company playbook behind Databricks. · area: devops-infra

## Worth learning next

- Prefix caching in inference engines (SGLang RadixAttention, vLLM automatic prefix caching) and how to shape prompts so a Node.js service gets cache hits.
- Judging an open-source dependency for production: reading its core code paths, benchmarking on your workload, and the lock-in it creates.

## Source

- Issue on the web: https://www.artificialintelligencemadesimple.com/p/why-open-source-ai-is-suddenly-raising
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c17d8b0455b7d2)
