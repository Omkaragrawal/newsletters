---
title: "Clouded Judgement 3.6.26 - Get in the Token Path"
source: "Clouded Judgement (Jamin Ball)"
date: 2026-03-06
topic: business-strategy
tags: [saas, valuations, ai-infrastructure, pricing]
link: "https://cloudedjudgement.substack.com/p/clouded-judgement-3626-get-in-the"
gmail_thread: "19cc37c4321220bd"
---

## Summary

Jamin Ball argues that the biggest infrastructure winners of the cloud era tied their revenue to the platform's core consumption unit (compute, storage, network I/O), and that in AI that unit is the token. Snowflake (query compute), Databricks (job compute), Datadog (telemetry from workloads), Cloudflare (requests) and MongoDB Atlas grew automatically as cloud usage grew, while Docker, despite defining containers, monetised around the edges and let hyperscalers capture the spend. In AI, model providers are the token primitive, coding agents like Cursor and inference clouds sit directly in the token path, and seat-based tools risk repeating the Docker story. Being in the path is not enough, though: commodity pipes get squeezed, as the CDN era showed. The weekly SaaS valuation and operating-metric snapshot follows.

## Key takeaways

- Consumption pricing alone isn't the edge; the edge is when your billing unit is the same unit the whole ecosystem is scaling, so you grow without selling more seats.
- Docker is the cautionary tale: huge adoption and the defining primitive, but revenue from seats and support rather than from the compute containers drove; Kubernetes and managed container services took the value.
- Being in the meter's path is necessary but not sufficient: Limelight had record traffic and falling revenue (bandwidth commoditised; it became Edgio and went bankrupt), while Cloudflare added security, dev tools and edge compute on the same base.
- For AI builders: sit where tokens are generated or consumed, then add a layer that makes those tokens more valuable (developer experience, vertical models, compliance, proprietary data), and do it before falling inference prices compress unit economics.
- Cursor reportedly reached about $2B ARR, and its seats now carry usage limits, so revenue tracks token use.
- SaaS snapshot that week: median EV/NTM revenue 3.5x (top five 17.7x; high growth 10.4x, mid 6.5x, low 2.7x), 10-year yield 4.1%, median NTM growth 13%, gross margin 75%, FCF margin 20%, net retention 109%, CAC payback 34 months.

## Packages and tools

- [Cursor](https://cursor.com) — AI coding editor cited as the clearest example of a product whose revenue scales with token use · area: ai-llm
- [Baseten](https://www.baseten.co) — Inference cloud for serving models, one of the "AWS of tokens" players · area: ai-llm
- [Fireworks AI](https://fireworks.ai) — Inference platform selling model serving by the token · area: ai-llm
- [Together AI](https://www.together.ai) — Inference and training cloud for open models · area: ai-llm

## Worth exploring next

- Usage-based pricing design for APIs: metering, rate limits and billing pipelines (the backend side of "owning the meter").
- Token cost accounting in LLM features: measuring tokens per request and per user to keep margins as prices fall.

## Source

- Issue on the web: https://cloudedjudgement.substack.com/p/clouded-judgement-3626-get-in-the
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cc37c4321220bd)
