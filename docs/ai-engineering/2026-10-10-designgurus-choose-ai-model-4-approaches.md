---
title: "How to Choose an AI Model: 4 Approaches and Their Trade-offs"
source: "System Design Nuggets"
date: 2026-10-10
topic: ai-engineering
tags: [model-selection, classical-ml, system-design, generative-ai]
link: "https://designgurus.substack.com/p/beyond-llms-4-ai-approaches-every"
gmail_thread: "1a126910ef3bed65"
---

## Summary

A guide to the four kinds of AI model (classical ML, deep learning, hybrid, generative) and the different system design decisions each implies: feature pipelines and model versioning for classical ML versus serving infrastructure, latency, output validation and cost for generative AI. The email covers the framing and the classical ML part (supervised, unsupervised, feature engineering, when to use it) before cutting off.

## Key takeaways

- Justify the model choice per task, e.g. a gradient-boosted tree for a fraud score (interpretable, microsecond serving, good on tabular features) and a fine-tuned language model only for open-ended dispute narratives.
- Classical ML learns from human-engineered features; raw text, images or audio must first be turned into numeric vectors (bag-of-words, TF-IDF, n-grams, or embeddings from a pretrained network, the simplest hybrid).
- Gradient-boosted trees (XGBoost, LightGBM, CatBoost) dominate production tabular problems: fast to train and serve, modest compute, feature importance for interpretability.
- Linear/logistic regression are maximally interpretable but need manual features for non-linearity; SVMs suit small-to-medium data and scale poorly.
- Unsupervised tools: K-means, DBSCAN and hierarchical clustering for segmentation and anomaly detection; PCA and t-SNE for visualisation and compression.
- Feature engineering is where domain knowledge pays off but also a maintenance burden when the data distribution shifts.

## Links

- [How to Choose an AI Model: 4 Approaches and Their Trade-offs](https://designgurus.substack.com/p/beyond-llms-4-ai-approaches-every) — The post itself; the email has no outbound content links.

## Packages and tools

- [XGBoost](https://github.com/dmlc/xgboost) — Gradient-boosted tree library named for tabular production models. · area: ai-llm
- [LightGBM](https://github.com/microsoft/LightGBM) — Fast gradient-boosting framework named alongside XGBoost. · area: ai-llm
- [CatBoost](https://catboost.ai/) — Gradient boosting with native categorical feature handling. · area: ai-llm

## Worth learning next

- Serving a gradient-boosted model behind a low-latency Node.js API (ONNX runtime) vs calling an LLM.
- Feature stores and model versioning basics.

## Source

- Issue on the web: https://designgurus.substack.com/p/beyond-llms-4-ai-approaches-every
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a126910ef3bed65)
