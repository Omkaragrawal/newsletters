---
title: "Issue #145 - Regression and Classification in Machine Learning"
source: "Machine Learning Pills"
date: 2026-10-22
topic: ml-fundamentals
tags: [classification, evaluation, model-evaluation, statistics]
link: "https://mlpills.substack.com/p/issue-145-regression-and-classification"
gmail_thread: "1a162c010b7fcf3b"
---

## Summary

A fundamentals issue on the difference between regression (predicting a quantity) and classification (predicting a category), using house prices and customer churn as examples. The key point is that the target you define, not the dataset, decides the task, and the target should follow from the decision the prediction supports. It covers common confusions and how to evaluate each task, and previews a two-part model that combines "will they buy" with "how much".

## Key takeaways

- Same customer data can be regression ("how much will they spend?") or classification ("will they buy?" or "which spending band?"); bucketing a number into bands throws away detail.
- A classifier outputting 0.82 is still classification: it is a probability that becomes a decision through a threshold chosen by the cost of misses versus false alarms. Logistic regression is a classifier.
- Regression metrics: MAE (average absolute error, in the target's units) and RMSE (punishes large errors more); always compare against a simple baseline such as the historical mean.
- Accuracy misleads with imbalanced classes (1% fraud means "always genuine" scores 99%); use precision, recall, and check calibration if the probabilities themselves drive decisions.
- Zero-heavy targets (many customers spend nothing) can be modelled as a two-part model: a purchase classifier times a spend regressor for buyers.

## Links

- [Regression vs classification explainer video](https://www.youtube.com/watch?v=4vjsQ_PMuT8) — The video embedded at the top of the issue that explains the difference between predicting a quantity and predicting a category. (not read: failed)
- [Supervised Learning and Overfitting](https://www.youtube.com/watch?v=Mwf9LBasyxQ) — The author's broader introduction to how models learn from labelled examples and why strong training results may not carry over to new data. (not read: failed)

## Worth learning next

- Precision/recall trade-offs and threshold tuning for a fraud or anomaly flag in a payments backend.
- Probability calibration (reliability curves) before using model scores in business rules.

## Source

- Issue on the web: https://mlpills.substack.com/p/issue-145-regression-and-classification
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a162c010b7fcf3b)
