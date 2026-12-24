---
title: "Phases of ML Modeling"
source: "Daily Dose of Data Science"
date: 2026-01-30
topic: ml-fundamentals
tags: [baselines, mlops, model-selection, classical-ml]
link: "https://blog.dailydoseofds.com/p/phases-of-ml-modeling"
gmail_thread: "19c1028378472aa2"
---

## Summary

The issue lays out a staged path for building an ML system: start without ML, then add the simplest model, squeeze it with features, tuning and data, and only then move to deep or pretrained models. Each step must beat the best result of the step before it, which keeps risk low and makes bugs easy to spot. The point is that complexity should be earned with evidence, not assumed.

## Key takeaways

- Ship a non-ML baseline first (rules, heuristics, "top-10 most popular" for recommendations); if a model can't beat it, either ML adds no value or the pipeline has a bug.
- Phase 2 is the simplest learnable model (logistic regression, shallow tree, k-NN, linear model); its real job is to prove the end-to-end pipeline: ingestion, features, training, evaluation and serving.
- Phase 3 keeps the same model family and improves it with feature engineering, hyperparameter search and more or cleaner data; this is usually where return on effort is highest.
- Many production systems stop at a tuned gradient-boosted tree or small ensemble; move to deep nets or transformers only when the data says the simpler options are exhausted.
- At every phase the previous phase's best model becomes the new baseline, so each jump in complexity has to pay for itself.

## Links

- [MLOps crash course, part 1](https://www.dailydoseofds.com/mlops-crash-course-part-1/) — Opening lesson of the author's MLOps/LLMOps course: why a model's quality drops after deployment, what infrastructure MLOps adds around the model, and how ML work differs from ordinary software engineering. Only the introduction is open; the rest is for members. (not read: paywall)

## Worth learning next

- Setting up an offline evaluation harness that compares any new model against a stored heuristic baseline before it ships.
- Gradient-boosted trees (XGBoost/LightGBM) as the usual "phase 3" production model, and how to serve one behind a Node.js API.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/phases-of-ml-modeling
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c1028378472aa2)
