---
title: "Jev for RAG, clearly explained!"
source: "Daily Dose of Data Science"
date: 2026-09-30
topic: ai-engineering
tags: [rag, reranking, agent-memory, decision-models, retrieval]
link: "https://blog.dailydoseofds.com/p/jev-for-rag-clearly-explained"
gmail_thread: "1a0f2fa536cf588b"
---

## Summary

Three parts. A sponsored primer on agent memory: short-term (session state) vs long-term memory split into semantic (facts), episodic (past runs) and procedural (rules and procedures), each needing its own write and retrieval policy. The main piece adds an evidence-scoring stage to RAG: retrieve broadly with BM25 plus dense search merged by reciprocal rank fusion, have the Jev decision model score every candidate's relevance in one request, keep only passages above a threshold set in code, and gate the whole answer on "can this be answered from the retained passages?". Finally, twelve agent use cases for a fast decision model, from browser next-action to memory promotion.

## Key takeaways

- Retrieval sets the ceiling: optimise the first stage for recall (top ~20 via hybrid search and RRF); no later scorer can recover a passage that wasn't retrieved.
- Score relevance as typed per-passage probabilities and apply the threshold in application code, so the policy is visible, testable and tunable on an eval set.
- Add an answerability gate: if retained evidence can't answer the query, skip generation and return "not in the documents".
- Prompt-injection scores can be one filter input but are not a security boundary; keep input isolation and tool permissions.
- Give each memory type its own lifetime: preferences persist until changed, tool outputs usually only matter in the current session.
- Cheap decision calls suit context compaction (keep events verbatim), skill loading, citation verification, semantic regression tests in CI and entity matching.

## Links

- [Jev for RAG, clearly explained!](https://blog.dailydoseofds.com/p/jev-for-rag-clearly-explained) — the post itself; links to the Oracle memory write-up, Jev, the Opik judge example and the use-case article were tracking redirects that could not be resolved.

## Packages and tools

- [agent-beacon](https://github.com/Asymptote-Labs/agent-beacon) — Captures coding-agent sessions and promotes reusable lessons across agents. · area: ai-llm
- [Opik](https://github.com/comet-ml/opik) — Open-source LLM evaluation and tracing platform used in the judge example. · area: ai-llm

## Worth learning next

- Reciprocal rank fusion and hybrid search in Postgres or Elasticsearch.
- Designing memory write policies for long-running agents.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/jev-for-rag-clearly-explained
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0f2fa536cf588b)
