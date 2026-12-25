---
title: "Clouded Judgement 6.5.26 - Where Are the American Open Source Models?"
source: "Clouded Judgement (Jamin Ball)"
date: 2026-06-05
topic: business-strategy
tags: [open-source-models, open-source, business-models, distillation, saas]
link: "https://cloudedjudgement.substack.com/p/clouded-judgement-6526-where-are"
gmail_thread: "19e97f4a9fb3b611"
---

## Summary

Jamin Ball (Altimeter) asks why the US has no strong open-source model ecosystem when the leading open-weight models (DeepSeek, Qwen, Kimi) all come from Chinese labs. He recaps how commercial open source worked in software (become the default, then charge for hosting, enterprise features and support), then argues open models lack that playbook: hosted inference competes with every inference provider, and fine-tuning services compete with the same players. With costs now pushing buyers toward cheaper models for routine work, open models should be the natural winner, but distillation from frontier models is getting harder, so he expects the gap to widen unless a funder like Nvidia or governments steps in. The issue ends with the weekly SaaS valuation and operating-metrics tables.

## Key takeaways

- Three licence buckets matter in software: permissive (MIT, Apache 2.0), copyleft (GPL, AGPL) and source-available (BSL, SSPL, used at times by HashiCorp and MongoDB), which allows almost everything except selling a hosted version. Models map onto a similar spectrum: open weights with no limits, Llama-style weights with commercial limits at scale, and fully open (data, pipeline, evals), which almost nobody ships.
- The commercial open-source playbook (Spark, Kafka, Mongo) was to become the default first, then monetise hosting, proprietary features and support; investors only funded it once successful examples proved it.
- An open model lab's obvious revenue lines (hosted inference, fine-tuning and eval loops) put it head to head with Baseten, Fireworks and the hyperscalers, who can serve the same weights, so lasting high margins are doubtful.
- Cost pressure favours cheap models: Ball's illustrative split is that maybe 80% of use cases don't need frontier tokens ("don't drive the Ferrari to the grocery store"), which should help open models if good ones exist.
- Distillation is getting harder now that frontier models ship inside complex harnesses or products (he runs Claude Code workstreams with 50+ parallel agents), and pre-training from scratch is very expensive, so he leans toward the frontier-to-open gap widening; hopes rest on an open-first research breakthrough or closed labs releasing older or slimmer models.
- SaaS comps this week: overall median EV/NTM revenue 3.4x, top-5 median 28.9x, high-growth median 16.3x; median net retention 110%, gross margin 76%, FCF margin 21% and CAC payback 42 months.

## Packages and tools

- [Apache Spark](https://spark.apache.org/) — Open-source engine for large-scale data processing, cited as a project that became the default before its company monetised · area: databases-orms
- [Apache Kafka](https://kafka.apache.org/) — Open-source event streaming platform, cited as the default for real-time ingestion · area: messaging-queues
- [MongoDB](https://www.mongodb.com/) — NoSQL database that moved to the source-available SSPL licence · area: databases-orms
- [DeepSeek](https://github.com/deepseek-ai) — Chinese lab whose open-weight models lead the open ecosystem · area: ai-llm
- [Qwen](https://github.com/QwenLM) — Alibaba's open-weight model family · area: ai-llm
- [Fireworks AI](https://fireworks.ai/) — Inference and fine-tuning platform for open models, named as competition for open labs · area: ai-llm
- [Baseten](https://www.baseten.co/) — Model inference platform, also named as competition · area: ai-llm

## Worth exploring next

- Open-weight licences (Llama, Qwen, DeepSeek, Gemma) and what each allows for commercial self-hosting.
- When a smaller open model is good enough: routing routine requests away from frontier models to cut LLM costs.

## Source

- Issue on the web: https://cloudedjudgement.substack.com/p/clouded-judgement-6526-where-are
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e97f4a9fb3b611)
