---
title: "Extra - The Model Calibration Companion Notebook"
source: "Machine Learning Pills"
date: 2026-09-15
topic: ml-fundamentals
tags: [calibration, classification, python, model-evaluation]
link: "https://mlpills.substack.com/p/extra-the-model-calibration-companion"
gmail_thread: "1a0a4d1e3a48b29c"
---

## Summary

A companion to the previous issue on whether a model's "80%" can be believed. It describes a runnable scikit-learn notebook that trains a random forest on synthetic data, compares sigmoid and isotonic calibration, and ties calibrated probabilities to a cost-based decision. The notebook itself is for paid subscribers (free preview only); the email lists what it covers.

## Key takeaways

- A classifier can rank cases well (good ROC AUC) yet output probabilities that are over- or under-confident; calibration fixes the probability scale while leaving ranking broadly the same.
- Use separate training, calibration and test sets, and check calibration curves, Brier score, log loss and expected calibration error, plus predictions near a specific value such as 80%.
- Calibration and threshold choice are separate steps: with a €20 contact cost and €120 saved per prevented churn, act when the calibrated probability exceeds the break-even point (20/120, about 17%).
- Check calibration per segment and simulate a shift in the event rate; a model calibrated overall can be wrong for one group and drift after launch. Save the classifier and calibrator together.

## Links

- [Extra - The Model Calibration Companion Notebook](https://mlpills.substack.com/p/extra-the-model-calibration-companion) — Post with the paid notebook download and a pointer back to the calibration explainer. (not read: from issue text)

## Packages and tools

- [scikit-learn](https://scikit-learn.org/) — Python ML library; the notebook uses its random forest and sigmoid and isotonic calibrators. · area: ai-llm

## Worth learning next

- Calibrating scores from LLM classifiers or risk models before using them in business rules
- Expected-value thresholds for alerting and fraud decisions

## Source

- Issue on the web: https://mlpills.substack.com/p/extra-the-model-calibration-companion
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0a4d1e3a48b29c)
