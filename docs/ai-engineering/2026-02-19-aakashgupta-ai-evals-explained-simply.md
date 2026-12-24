---
title: "AI Evals Explained Simply by Ankit Shukla"
source: "Product Growth (Aakash Gupta)"
date: 2026-02-19
topic: ai-engineering
tags: [ai-evals, llm-as-judge, evaluation-rubrics, production-monitoring, ai-pm]
link: "https://www.news.aakashg.com/p/ai-evals-explained-simply"
gmail_thread: "19c734af67314441"
---

## Summary

A podcast episode with Ankit Shukla (HelloPM) plus a written guide on AI evals from first principles, aimed at PMs but directly usable by engineers shipping LLM features. It explains why non-deterministic outputs need offline, online and human evals, how LLM properties (sampling temperature, lost-in-the-middle, prompt sensitivity, hallucination) shape what to test, how to build a rubric with reference examples, which metrics fit which task, how to build and calibrate an LLM judge, and a three-layer production monitoring setup with rollback criteria.

## Key takeaways

- Run all three eval types: offline (before launch, is it ready?), online (in production, is it working?) and human spot checks (do users actually like it?); most teams only do offline.
- Evaluate at the production temperature; evals at temperature 0 say little about a feature shipped at 0.7. Also test long contexts (quality drops for information in the middle) and several prompt phrasings.
- Rubrics: start from the top ~10 user scenarios, write specific success criteria ("states the 30-day return window and links the portal"), use 4 to 6 categories (correctness, completeness, clarity, tone, safety, efficiency) on 1-5 scales with reference examples per level, and check inter-rater agreement across 2-3 graders before trusting it.
- Metrics by task: precision/recall/F1, MRR and NDCG for retrieval; BERTScore over BLEU/ROUGE for generation; compile/test-pass/style checks for code; LLM-as-judge for holistic quality.
- LLM judge pitfalls: judging with the same model as the product, never calibrating against human scores, too many dimensions in one call, and non-zero temperature (use 0 for judges).
- Set per-criterion pass thresholds as release gates (e.g. correctness and completeness ≥4.0, clarity and tone ≥3.5) and re-run on every release, prompt change and model update, plus nightly on ~1% of production traffic.
- Monitor three layers: system (p50/p95/p99 latency, errors, tokens, cost), quality (judge scores, thumbs, task success, hallucination rate) and business (adoption, retention, CSAT, ticket deflection). Feed bad production outputs back into the test set and agree rollback triggers in advance (e.g. quality down >10% from baseline).

## Links

- [Episode and full guide on the web](https://www.news.aakashg.com/p/ai-evals-explained-simply) — The episode page with the written evals guide summarised above; other links in the email were podcast players, a sponsor and the author's tool bundle.

## Packages and tools

- [Arize](https://arize.com/) — LLM observability and evaluation platform, listed in the author's AI tool stack. · area: observability
- [Claude Code](https://www.anthropic.com/claude-code) — Used in the guide to generate the eval pipeline (CSV of cases, judge calls, score summaries, pass/fail gates, nightly runs with Slack alerts). · area: ai-llm

## Worth learning next

- Build a small LLM-as-judge pipeline in Node.js for one feature: CSV test cases, rubric prompt, temperature 0 judge, per-criterion thresholds in CI.
- Retrieval metrics (MRR, NDCG) for evaluating a RAG retriever separately from the generator.

## Source

- Issue on the web: https://www.news.aakashg.com/p/ai-evals-explained-simply
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c734af67314441)
