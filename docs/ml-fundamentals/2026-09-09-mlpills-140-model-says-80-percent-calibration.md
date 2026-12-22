---
title: "Issue #140 - Your Model Says 80%. Should You Believe It?"
source: "Machine Learning Pills"
date: 2026-09-09
topic: ml-fundamentals
tags: [calibration, classification, model-evaluation, python]
link: "https://mlpills.substack.com/p/issue-140-your-model-says-80-should"
gmail_thread: "1a0870362035d61e"
---

## Summary

A practical guide to probability calibration: why a classifier's 0.8 is not automatically an 80% chance, how to see miscalibration with reliability diagrams, how to measure it (Brier score, log loss, ECE), and how to fix it with sigmoid (Platt) scaling, isotonic regression or temperature scaling. The paid-only code section and the production-monitoring section are cut from the email.

## Key takeaways

- A model is calibrated when events predicted at probability p happen about p of the time across many similar predictions; ROC AUC and accuracy measure ranking and labels, not whether the probabilities are right.
- Calibration matters as soon as a probability feeds a calculation, e.g. expected value = churn probability x value saved - offer cost; an overconfident 0.8 that is really 0.5 sends expensive offers to customers who would have stayed.
- Common causes: training objectives that only separate classes, resampling or class weights (balancing 2% fraud to 50% skews raw probabilities), distribution shift over time, and groups whose errors cancel out in the aggregate curve. Check calibration per segment.
- On a reliability diagram, a curve below the diagonal means overconfidence and above means underconfidence; plot the prediction histogram too, since sparse bins near 0 and 1 are noisy.
- Try sigmoid first (stable on small data), isotonic only with enough data (scikit-learn warns against well under 1,000 calibration samples), and temperature scaling for neural nets and multiclass.
- Fit the calibrator on data the model never trained on (separate split or out-of-fold predictions), keep a final untouched test set, and for time-based problems train on the past, calibrate on a later period and test on a later one still.
- Calibration rescales scores but can't add discrimination or fix future drift, and it is a separate step from choosing the action threshold, which should come from costs and capacity rather than a default 0.5.

## Links

- [Issue #140 - Your Model Says 80%. Should You Believe It?](https://mlpills.substack.com/p/issue-140-your-model-says-80-should) — The issue itself; the code example and production section are for paid subscribers (not read: paywall).

## Packages and tools

- [scikit-learn](https://scikit-learn.org) — Python ML library providing sigmoid and isotonic calibration (`CalibratedClassifierCV`) used in the example · area: ai-llm

## Worth learning next

- Calibrating fraud or risk scores in a payments pipeline before using them in expected-value rules.
- Monitoring calibration drift in production alongside accuracy.

## Source

- Issue on the web: https://mlpills.substack.com/p/issue-140-your-model-says-80-should
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0870362035d61e)
