---
title: "Issue #144 - Supervised and Unsupervised Learning Explained"
source: "Machine Learning Pills"
date: 2026-10-19
topic: ml-fundamentals
tags: [classification, clustering, overfitting, anomaly-detection, evaluation]
link: "https://mlpills.substack.com/p/issue-144-supervised-and-unsupervised"
gmail_thread: "1a1536bc512580b1"
---

## Summary

A fundamentals issue contrasting supervised learning (learning from inputs with known targets, as classification or regression) with unsupervised learning (finding structure without labels via clustering, dimensionality reduction or anomaly detection). It covers how to tell whether a supervised model has really learned (held-out test sets, cross-validation, avoiding leakage) and how to judge unsupervised results (stability, interpretability, usefulness). A subscription-app example shows both on one dataset: a churn model predicts a defined outcome, while clustering only describes usage patterns that suggest hypotheses to test.

## Key takeaways

- Overfitting means learning noise that doesn't generalise (a deep decision tree can memorise the training set); underfitting means the model is too simple. Regularisation, simpler models, more representative data, early stopping and dropout help.
- For predictions about the future, split by time: train on earlier data, test on later data, and keep the test set untouched until all model choices are made.
- Avoid leakage by fitting preprocessing (scaling, feature selection) inside each training fold, ideally with a pipeline.
- K-means is distance-based, so unscaled features dominate (annual spend in thousands vs weekly visits 0 to 10); standardise first. Elbow and silhouette scores are hints for choosing K, not proof.
- PCA can project many features to two for plotting, but keeps only part of the variance; Isolation Forest flags points that are easy to isolate, and a high anomaly score is a reason to investigate, not a verdict.
- Before a project, write down the question and the evidence that would convince you the result is useful.

## Links

- [Decision tree video](https://www.youtube.com/watch?v=xJffv0bK0v4) — The author's video on decision trees, linked where the issue explains how a deep tree keeps adding rules until it memorises the training data. (not read: failed)
- [Supervised Learning and Overfitting](https://www.youtube.com/watch?v=Mwf9LBasyxQ) — Companion video that uses real datasets to show how model complexity changes performance, why overfitting happens and how cross-validation helps pick a model. (not read: failed)
- [Unsupervised Learning with Real Data](https://www.youtube.com/watch?v=cK_JutRR8M4) — Companion video on a wine dataset covering feature scaling, K-means clustering with labels held back, PCA from 13 features down to two, and Isolation Forest anomaly detection. (not read: failed)

## Worth learning next

- Time-based cross-validation and leakage pitfalls in production ML features
- Anomaly detection on service metrics (Isolation Forest vs simple statistical baselines)

## Source

- Issue on the web: https://mlpills.substack.com/p/issue-144-supervised-and-unsupervised
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1536bc512580b1)
