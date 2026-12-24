---
title: "Train Classical ML Models on Large Datasets"
source: "Daily Dose of Data Science"
date: 2026-05-06
topic: ml-fundamentals
tags: [classical-ml, decision-trees, random-forest, bagging, generative-ui]
link: "https://blog.dailydoseofds.com/p/train-classical-ml-models-on-large-f9c"
gmail_thread: "19dfa251a624d86c"
---

## Summary

Most scikit-learn models need the whole dataset in memory, and only a few support a batch (`partial_fit`) API, which hurts for big tabular enterprise data. Besides moving to Spark MLlib, Avi Chawla describes Random Patches: train each tree of an ensemble on a random sample of both rows and columns, so no single model needs all the data. The issue opens with a sponsored segment on CopilotKit's Open Generative UI.

## Key takeaways

- Random Patches: sample a random subset of rows and features, train a tree on that patch, repeat to build the forest; each tree fits in memory even when the full dataset doesn't.
- It only works for ensembles, and per the cited thesis results on 13 datasets it usually matches or beats a standard random forest.
- Why it works: trees trained on less-overlapping data are more different from each other, and averaging more diverse trees reduces variance more (the bagging objective).
- Alternative for very large data: distributed training with Spark MLlib.
- Sponsor note: Open Generative UI streams agent-generated HTML/SVG token by token into a sandboxed iframe with no access to the parent DOM or user data, shaped by prompt "skills"; it runs on the AG-UI protocol.

## Links

The issue's links are to the author's own earlier posts and courses behind tracking redirects (Spark MLlib guide, "Why Bagging is so ridiculously effective at variance reduction"); they could not be resolved. Related reading:

- [Ensembles on Random Patches (Louppe and Geurts)](https://link.springer.com/chapter/10.1007/978-3-642-33460-3_28) — The ECML PKDD 2012 paper introducing random patches for memory-limited ensemble learning. (not read: fetch limit)
- [scikit-learn: strategies to scale computationally](https://scikit-learn.org/stable/computing/scaling_strategies.html) — Docs listing estimators that support incremental learning via `partial_fit`. (not read: fetch limit)

## Packages and tools

- [scikit-learn](https://scikit-learn.org) — Python ML library; `BaggingClassifier` with `max_samples` and `max_features` implements random patches. · area: ai-llm
- [Spark MLlib](https://spark.apache.org/mllib/) — Distributed ML library for training on data that doesn't fit one machine. · area: ai-llm
- [CopilotKit](https://github.com/CopilotKit/CopilotKit) — Open-source frontend framework for agents and generative UI, with React, Next.js, Angular and Vue SDKs (sponsor). · area: frontend-ui
- [AG-UI](https://github.com/ag-ui-protocol/ag-ui) — Agent-user interaction protocol that Open Generative UI runs on, working with LangGraph, CrewAI, Mastra and others. · area: ai-llm

## Worth learning next

- Bias-variance trade-off and why bagging reduces variance but not bias.
- Streaming or chunked feature pipelines (for example from Kafka or Postgres cursors) feeding incremental learners.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/train-classical-ml-models-on-large-f9c
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19dfa251a624d86c)
