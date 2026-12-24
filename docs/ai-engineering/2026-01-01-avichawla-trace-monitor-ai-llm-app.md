---
title: "Trace and Monitor Any AI/LLM App"
source: "Daily Dose of Data Science"
date: 2026-01-01
topic: ai-engineering
tags: [llm-observability, tracing, llm-evals, explainability, statistics]
link: "https://blog.dailydoseofds.com/p/trace-and-monitor-any-aillm-app-003"
gmail_thread: "19b7766eff04b57f"
---

## Summary

A two-part issue. The first part introduces Opik, an open-source LLM evaluation and observability platform: you wrap LLM logic in a function, add a `@track` decorator, and Opik records every LLM call (with cost), evaluation metrics and intermediate logs, in development, in CI/CD before a release and in production; the example traces a CrewAI app. The second part is a quick reference to 11 plots every data scientist should know (KS, SHAP, ROC, precision-recall, QQ, cumulative explained variance, elbow, silhouette, Gini vs entropy, bias-variance and partial dependence), with what question each one answers. The issue opens with a lifetime-membership sale.

## Key takeaways

- LLM apps need tracing from day one: a decorator-based tracer such as Opik's `@track` captures each model call, its cost and intermediate steps with almost no code change, and the same traces feed evaluations in CI and production.
- Use the KS plot to test whether two samples come from the same distribution (the maximum gap between their CDFs) and the QQ plot to check data against a theoretical distribution (points off the diagonal mean a mismatch).
- ROC curves trade true positive rate against false positive rate across thresholds; precision-recall curves are the better view when positives are rare.
- Pick the number of PCA components from the cumulative explained variance plot, and the number of k-means clusters from the elbow curve; switch to the silhouette curve when there are many clusters and the elbow is unclear.
- SHAP summarises how high or low values of each feature push predictions, including interactions; partial dependence plots show the marginal effect of one feature (1-way) or two (2-way) on the target.

## Links

- [Trace and Monitor Any AI/LLM App](https://blog.dailydoseofds.com/p/trace-and-monitor-any-aillm-app-003) — The issue on the web.
- [A Practical Guide to Integrate Evaluation and Observability into LLM Apps](https://www.dailydoseofds.com/a-practical-guide-to-integrate-evaluation-and-observability-into-llm-apps/) — Free tutorial that sets up Opik with OpenAI and local Ollama models, traces Python functions with a decorator, logs a LlamaIndex RAG pipeline, then runs evaluation experiments on a Q&A dataset with LLM-judge metrics such as hallucination and reviews them in the dashboard.
- [A Crash Course on Model Interpretability, part 1](https://www.dailydoseofds.com/a-crash-course-on-model-interpretability-part-1/) — Explains partial dependence plots (hold all but one or two features fixed and average the predictions) with scikit-learn code on a random forest; the ICE plot sections and the rest are members-only (not read: paywall, beyond the first section).
- [Formulating the Principal Component Analysis (PCA) Algorithm From Scratch](https://www.dailydoseofds.com/formulating-the-principal-component-analysis-algorithm-from-scratch/) — Frames PCA as an optimisation problem, starting from why dropping low-variance features fails when features are correlated and how projecting onto a unit vector changes mean, variance and covariance; the optimisation itself is members-only (not read: paywall, beyond the setup).

## Packages and tools

- [Opik](https://github.com/comet-ml/opik) — Open-source LLM tracing, evaluation and monitoring platform from Comet; `@track` decorator traces calls and costs · area: observability
- [CrewAI](https://github.com/crewAIInc/crewAI) — Multi-agent framework used in the tracing example · area: ai-llm
- [LlamaIndex](https://github.com/run-llama/llama_index) — RAG framework whose pipeline the guide traces with Opik · area: ai-llm
- [Ollama](https://github.com/ollama/ollama) — Runs local models; used in the guide as an alternative to OpenAI · area: ai-llm
- [SHAP](https://github.com/shap/shap) — Shapley-value explanations behind the SHAP summary plot · area: ai-llm
- [scikit-learn](https://scikit-learn.org/) — ML library used for PDP, ROC and clustering examples · area: ai-llm

## Worth learning next

- Add tracing to a Node.js LLM service with an OpenTelemetry-compatible tracer (Opik, Langfuse) and compare traces across a staging release.
- Build a small eval set and an LLM-judge hallucination metric that runs in CI before each deploy.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/trace-and-monitor-any-aillm-app-003
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19b7766eff04b57f)
