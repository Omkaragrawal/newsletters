---
title: "Issue #141 - SHAP Values: Useful, Misleading, or Both?"
source: "Machine Learning Pills"
date: 2026-09-23
topic: ml-fundamentals
tags: [explainability, shap, causal-inference, feature-importance]
link: "https://mlpills.substack.com/p/issue-141-shap-values-useful-misleading"
gmail_thread: "1a0cd617d9bb2406"
---

## Summary

The issue explains what SHAP values compute (how much a feature pushed this prediction away from this model's average, with contributions summing exactly to the prediction) and shows with runnable scikit-learn examples where SHAP shines and where it misleads. It covers a correct single-row explanation, then traps: redundant features splitting credit, seed-dependent splits, and confusing prediction with causation. The email is cut off at the fourth trap (classifier outputs not being probabilities).

## Key takeaways

- SHAP is good for auditing a single decision: on synthetic data a gradient boosting model's SHAP value for age (25.52) closely matched the true effect (about 25.7), and noise columns stayed near zero; it is also a good way to catch leakage when an irrelevant feature matters.
- Duplicated or near-duplicate features split the credit: adding an exact copy of "sessions" halved its mean |SHAP| (13.91 to 6.96) with identical R² (0.9521), dropping it below age in the ranking.
- The split between correlated features is arbitrary and moves with the random seed (30/70 to 60/40 across seeds at the same accuracy), so compute SHAP over several seeds or bootstraps and report the spread before reading a ranking change as real.
- SHAP is not causal: when an unmeasured "engagement" drives both email opens and deposits, the model leans hard on emails_opened (10x tenure) and predicts +18.69 deposits per extra open, while the true effect is zero.
- To answer "what if we change this?" use experiments or causal methods (uplift models, double machine learning, instrumental variables), not a beeswarm plot.

## Links

- [Issue #141 - SHAP Values: Useful, Misleading, or Both?](https://mlpills.substack.com/p/issue-141-shap-values-useful-misleading) — The issue itself with all code; the email stops at trap 4 (not read: from issue text).

## Packages and tools

- [shap](https://pypi.org/project/shap/) — Python library for SHAP values; TreeExplainer used in all examples · area: ai-llm
- [scikit-learn](https://scikit-learn.org/) — GradientBoostingRegressor and train_test_split used for the experiments · area: ai-llm
- [pandas](https://pandas.pydata.org/) — DataFrames for the synthetic datasets · area: utilities
- [NumPy](https://numpy.org/) — Random data generation · area: utilities

## Worth learning next

- Run an A/B test or uplift model before acting on any "feature X drives Y" claim from model explanations.
- Group or de-duplicate correlated features before reporting importance.

## Source

- Issue on the web: https://mlpills.substack.com/p/issue-141-shap-values-useful-misleading
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0cd617d9bb2406)
