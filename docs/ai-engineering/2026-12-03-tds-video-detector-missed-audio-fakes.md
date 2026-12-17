---
title: "AI video detector missed 2x audio fakes"
source: "Towards Data Science"
date: 2026-12-03
topic: ai-engineering
tags: [model-evaluation, agent-memory, rag, ab-testing, digest]
link: ""
gmail_thread: "1a238fdf1669dcc7"
---

## Summary

The TDS daily for December 2. The lead piece shows a newer AI video detector that is more accurate overall yet misses twice as many generated-audio fakes. Other picks: an enterprise RAG "advent calendar", A/B testing methods compared on one retention drop, an agent whose first pipeline fix passed the wrong layer, Bayesian VECM for brand effects, and a New Stack piece arguing agent "memory problems" are often mixed-up context layers.

## Key takeaways

- Aggregate accuracy can hide a per-class regression: on 1,000 clips the newer detector went from 952 to 970 correct, but missed 18 generated-audio clips vs 9 before; pick the model by the cost of each error type and the real input mix.
- Separate three agent context layers with their own owner, lifecycle and access rules: workflow state (to resume execution), durable memory (across sessions) and RAG knowledge (for this request).
- A fix that makes an error vanish may sit at the wrong layer: PipelineSleuth's rename lived in `run_pipeline`, but the test called `transform_and_aggregate` directly, so the bug came back; write tests that hit the layer you patched.
- Run agent-proposed patches on a copy of the project in a container and check the agent's evidence against actual tool output, with a human approving the patch.

## Links

### Today's latest

- [A More Accurate AI Video Detector Missed Twice as Many Audio Fakes](https://towardsdatascience.com/a-more-accurate-ai-video-detector-missed-twice-as-many-audio-fakes/) — Compares two versions of a video-forgery detector on 500 real and 500 generated clips; overall accuracy rose but generated-audio misses doubled while false alarms on real videos fell from 39 to 12.
- [Bayesian VECM for Long-Term Brand Effects, Explained and Stress-Tested](https://towardsdatascience.com/bayesian-vecm-for-long-term-brand-effects-explained-and-stress-tested/) — Explains a Bayesian vector error-correction model for measuring whether brand awareness moves base sales (not read: from issue text).
- [Enterprise RAG Advent Calendar: 24 Days to Shape a Perfect Pipeline](https://towardsdatascience.com/enterprise-rag-advent-calendar-24-days-to-shape-a-perfect-pipeline/) — A day-by-day series of steps for building an enterprise RAG pipeline (not read: from issue text).
- [A/B Testing Explained: Three Methods, One 0.82-Point Retention Drop](https://towardsdatascience.com/ab-testing-explained-three-methods-one-082-point-retention-drop/) — Applies three A/B testing methods to the same small retention change (not read: from issue text).
- [Why an AI Agent's First Fix Failed Its Test (PipelineSleuth)](https://towardsdatascience.com/why-an-ai-agents-first-fix-failed-its-test-pipelinesleuth/) — An agent that diagnoses data-pipeline failures and tests patches in Docker; its first fix changed the wrong function, so the test still failed.

### Editor's picks

- [I Built a Bayesian Neural Network From One Neuron and Football Shots](https://towardsdatascience.com/i-built-a-bayesian-neural-network-from-one-neuron-and-football-shots/) — Builds up a Bayesian neural network from a single neuron using shot data (not read: from issue text).
- [Your AI Agent's "Memory Problem" May Be Something Else](https://thenewstack.io/ai-agent-memory-boundaries/) — Argues agent memory failures often come from mixing workflow state, durable memory and RAG knowledge; give each its own scope, retention and deletion rules.
- [Polars 2.0: sort datasets larger than RAM](https://codecut.insightmediagroup.io/quick-tips-polars-2-0-sort-datasets-larger-than-ram-without-crashing) — Quick tip on out-of-core sorting and profiling in Polars (not read: from issue text).

## Packages and tools

- [Polars](https://pola.rs/) — DataFrame library; 2.0 can sort datasets larger than memory · area: databases-orms
- [DuckDB](https://duckdb.org/) — Embedded analytical database; 2.0 adds an agent mode for SQL errors, a server mode (Quack) and DuckLake 1.1 (sponsor slot) · area: databases-orms
- [LangGraph](https://www.langchain.com/langgraph) — Agent workflow framework cited for checkpoints and memory building blocks · area: ai-llm

## Worth learning next

- Per-slice evaluation (confusion matrix by class) before shipping a model upgrade.
- Designing agent state: checkpoints vs long-term memory vs retrieval in a Node.js service.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a238fdf1669dcc7)
