---
title: "How ML Systems Actually Work: From Data to Deployment"
source: "The System Design Newsletter"
date: 2026-05-12
topic: ml-fundamentals
tags: [ml-system-design, feature-engineering, embeddings, data-pipelines, interview-prep]
link: "https://newsletter.systemdesign.one/p/machine-learning-system-design-interview"
gmail_thread: "19e1b71b674df0b8"
---

## Summary

A plain-English field guide (guest post by Paolo Perrone) to the vocabulary of ML system design interviews, using Netflix, Uber and Spotify as examples. The free part covers the data side (features, feature engineering, labels and ground truth, train/validation/test splits, class imbalance and leakage, ETL pipelines, data versioning) and the start of the learning side (training and loss functions, parameters vs hyperparameters, embeddings). The remaining concepts of the 38 promised, starting with overfitting and regularization, are behind the paid tier, so this note covers only the first ten.

## Key takeaways

- If a model scores above 95% on the first try, suspect data leakage (a feature that only exists because of the outcome); above 99%, check class imbalance too.
- With rare classes (fraud at 1 in 10,000), accuracy is meaningless; use oversampling, undersampling or a weighted loss.
- Use time-based splits (train on earlier months, validate and test on later ones) because real-world data drifts, and never let the test set influence development.
- The label definition decides what the model optimises ("did the user enjoy it" can mean finished, rated or watched something similar next).
- Silent pipeline failures (dropped rows, nulls, late runs) degrade predictions without errors, so pipelines need monitoring and quality checks.
- Version training data (DVC, MLflow) so you can tell whether a regression came from the model or the data, and reproduce past decisions for audits.
- Loss choice shapes behaviour: mean squared error punishes big misses, mean absolute error is more robust to outliers, cross-entropy suits classification.

## Links

- [harness-as-membrane](https://www.agentfield.ai/blog/harness-as-membrane) — Partner slot's architecture post on treating coding-agent harnesses as programmable services. (not read: fetch limit)

## Packages and tools

- [DVC](https://github.com/iterative/dvc) — Git-like version control for datasets and ML pipelines. · area: devops-infra
- [MLflow](https://github.com/mlflow/mlflow) — Experiment tracking, model registry and reproducibility for ML. · area: devops-infra
- [AgentField](https://github.com/Agent-Field/agentfield) — Partner: open-source orchestration to call coding agents (Claude Code, Codex, Cursor, Gemini) from Python, TypeScript or Go. · area: ai-llm

## Worth learning next

- Feature stores and online/offline feature consistency.
- Model drift monitoring in production.
- Designing a recommendation system end to end for interviews.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/machine-learning-system-design-interview
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e1b71b674df0b8)
