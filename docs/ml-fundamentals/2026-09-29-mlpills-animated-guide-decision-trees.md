---
title: "#2 - An Animated Guide to Decision Trees"
source: "Machine Learning Pills"
date: 2026-09-29
topic: ml-fundamentals
tags: [decision-trees, gini-impurity, overfitting, random-forests]
link: "https://mlpills.substack.com/p/2-an-animated-guide-to-decision-trees"
gmail_thread: "1a0ece8b38868150"
---

## Summary

A four-minute animated explainer that builds a decision tree from scratch on a ten-student dataset to predict who passes an exam. It covers tree anatomy, features and labels, Gini impurity, choosing the split with the lowest weighted impurity, recursive splitting, majority-class leaves, overfitting, regularisation (max depth, min samples per leaf, pruning on validation data) and why ensembles fix single-tree instability. The email is a short outline of the video.

## Key takeaways

- Gini impurity is 0 for a pure group and 0.5 for a 50/50 binary split; the algorithm tries every candidate question and keeps the one with the lowest weighted impurity (in the example, "slept 7h+?" at 0.29 beats "studied 5h+?" at 0.42).
- A tree that keeps splitting can hit 100% training accuracy on meaningless features and fail on the first new example.
- Control depth with `max_depth`, `min_samples_leaf` and pruning checked on validation data.
- Single trees are unstable; random forests (averaging many trees) and gradient boosting (sequential correction) fix this.

## Links

- [An Animated Guide to Decision Trees](https://mlpills.substack.com/p/2-an-animated-guide-to-decision-trees) — the video post; its link to Issue #138 "A Field Guide to Tree Models" was a tracking redirect that could not be resolved.

## Worth learning next

- Gradient-boosted trees (XGBoost, LightGBM) for tabular data.
- Feature importance and its pitfalls in tree models.

## Source

- Issue on the web: https://mlpills.substack.com/p/2-an-animated-guide-to-decision-trees
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0ece8b38868150)
