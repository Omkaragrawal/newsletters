---
title: "Introduction to Quantile regression"
source: "Daily Dose of Data Science"
date: 2026-01-27
topic: ml-fundamentals
tags: [ml-basics, statistics, classical-ml, regression, loss-functions]
link: "https://blog.dailydoseofds.com/p/introduction-to-quantile-regression-7d2"
gmail_thread: "19bfc3eb872c068e"
---

## Summary

The issue explains why a single point prediction (the conditional mean from ordinary least squares) hides the spread of possible outcomes, and how quantile regression estimates conditional percentiles instead. It shows the trick behind it: an asymmetric "pinball" loss that weights errors above and below the line differently, so the fitted line moves up or down to a chosen quantile. It then walks through a from-scratch implementation that fits one linear model per quantile with SciPy's `minimize`, and notes that tree libraries such as LightGBM support a quantile objective natively.

## Key takeaways

- Quantile (pinball) loss with weight `w` charges `w` per unit of under-prediction and `1 - w` per unit of over-prediction; minimising it gives the `w`-th conditional quantile, so `w = 0.5` is the median and `w = 0.75` the 75th percentile.
- Train one model per quantile you need (for example 0.25, 0.5, 0.75) and run the input through each at inference to get a range, not a single number; a salary model that says "65k / 80k / 95k" is more useful than "80k".
- Raising `w` pulls the fitted line upward towards points with positive error (actual above predicted); lowering it pulls the line down.
- A minimal implementation is a few lines: define the loss on predictions `X @ theta`, then call `scipy.optimize.minimize` on it for each `w`.
- Gradient-boosted trees (LightGBM's `quantile` objective) handle this out of the box and usually fit non-linear data better than a linear quantile model.
- Open question posed by the author: a neural network can be trained with the same loss, either with one head per quantile or one network per quantile.

## Links

- [Generalized linear models (GLMs)](https://dailydoseofds.beehiiv.com/p/generalized-linear-models-glms-the) — Earlier issue on how linear regression predicts the mean of an assumed outcome distribution and how GLMs generalise that with link functions; referenced as background for why OLS gives a mean. (not read: fetch limit)

## Packages and tools

- [SciPy](https://github.com/scipy/scipy) — Scientific Python library; `scipy.optimize.minimize` is used to fit one model per quantile. · area: utilities
- [LightGBM](https://github.com/microsoft/LightGBM) — Gradient boosting framework with a native quantile regression objective. · area: ai-llm

## Worth learning next

- Prediction intervals from quantile models vs conformal prediction, and when each gives honest coverage.
- Using quantile forecasts for capacity planning (for example p90 request rate or latency for autoscaling thresholds).

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/introduction-to-quantile-regression-7d2
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bfc3eb872c068e)
