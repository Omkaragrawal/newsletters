---
title: "Issue #142 - Overfitting and How to Detect It"
source: "Machine Learning Pills"
date: 2026-10-06
topic: ml-fundamentals
tags: [overfitting, model-evaluation, cross-validation, early-stopping]
link: "https://mlpills.substack.com/p/issue-142-overfitting-and-how-to"
gmail_thread: "1a110e07a240160e"
---

## Summary

A practical guide to recognising overfitting: what it is, a house-price example with shallow and deep decision trees, why it happens, and how to detect it by comparing training and validation results, watching loss curves, varying complexity and using cross-validation. The email stops at the fifth method (learning curves against training-set size); the rest is in the web version.

## Key takeaways

- Example: a shallow tree has $25,000 training and $28,000 validation mean absolute error; a deep tree has $1,000 training but $42,000 validation error. Better fit on seen data with worse predictions on unseen data is the signature.
- Keep three splits: training to fit, validation to choose depth, regularisation or stopping point, and a test set untouched until those choices are final.
- There is no universal gap that proves overfitting; the stronger evidence is extra fitting that keeps improving training scores while consistently hurting validation scores. Poor scores on both sets point to underfitting or weak features instead.
- For iterative training, log both losses each epoch; when validation loss turns up while training loss keeps falling, keep the earlier checkpoint (early stopping). React to sustained trends, not one noisy point.
- Vary one complexity knob (tree depth, minimum leaf size, regularisation) with the same split and metric, and choose using validation results only.
- In cross-validation, fit every learned preprocessing step (imputation, scaling, feature selection) inside each training fold, or validation data leaks into the evaluation. Fold-to-fold variance signals instability, not necessarily overfitting.

## Packages and tools

- [scikit-learn](https://scikit-learn.org/) — Python ML library with decision trees, cross-validation and pipelines for leak-free preprocessing · area: ai-llm

## Worth learning next

- scikit-learn `Pipeline` with `cross_val_score` to avoid preprocessing leakage
- Bias–variance trade-off and learning curves

## Source

- Issue on the web: https://mlpills.substack.com/p/issue-142-overfitting-and-how-to
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a110e07a240160e)
