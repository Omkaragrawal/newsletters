---
title: "Issue #139 - Bayesian Models: How Sure Are You?"
source: "Machine Learning Pills"
date: 2026-08-12
topic: ml-fundamentals
tags: [bayesian-inference, ab-testing, uncertainty, statistics, python]
link: "https://mlpills.substack.com/p/issue-139-bayesian-models-how-sure"
gmail_thread: "19ff6856a53a2246"
---

## Summary

A practical introduction to Bayesian modelling for people who usually ship single point estimates. It explains priors, likelihoods and posteriors as a full curve of plausible values, shows conjugate shortcuts that need only a line of SciPy, turns an A/B test into decision-ready statements with expected loss, and makes the case for hierarchical models that shrink noisy small groups towards the group average. Paid sections on model checks and stopping rules are not included in the free text.

## Key takeaways

- Decide A/B tests with expected loss, not just p-values: in the example, B had a 91% chance of beating A, and the expected loss of wrongly shipping B (0.0004 conversions per impression) was 34 times smaller than wrongly keeping A (0.0143), so ship B even though p never fell below 0.05.
- The same 30% rate can mean very different things: 3/10 gives a plausible range of roughly 11% to 61%, 300/1000 gives 27% to 33%. Report the interval, not just the number.
- Four conjugate pairs cover a lot of real work with no sampler: Beta for success/trial rates, Gamma for event counts per period, Normal for averaged continuous measures (like latency), Dirichlet for splitting a total into categories. For conversions, `stats.beta(1 + k, 1 + n - k)` is the whole model.
- A Bayesian credible interval means what people think a confidence interval means ("95% chance the true value is in here"), and you can peek at results at any time because today's posterior is tomorrow's prior.
- Priors are not cheating: L2 regularisation is already a prior that weights are near zero. Avoid flat priors (they give weight to absurd values), simulate fake data from the prior before fitting, write priors in natural units and check that the conclusion survives a tighter and looser prior.
- Hierarchical models "borrow strength": a variant with 14 conversions out of 95 (raw 14.7%) gets pulled to about 10.9% with a wide range, while variants with thousands of impressions barely move; the model learns how much to shrink from how different the groups really are.

## Packages and tools

- [SciPy](https://scipy.org/) — `scipy.stats.beta` gives closed-form posteriors for conversion-style data. · area: utilities
- [PyMC](https://www.pymc.io/) — Friendliest probabilistic programming library; a hierarchical model is about ten lines; `pm.fit` gives variational inference (fast but intervals too narrow). · area: utilities
- [NumPyro](https://github.com/pyro-ppl/numpyro) — JAX-based probabilistic programming, faster when PyMC gets slow. · area: utilities
- [Stan](https://mc-stan.org/) — Reference implementation with strong diagnostics, its own modelling language. · area: utilities

## Worth learning next

- Bayesian A/B testing with expected-loss stopping rules for product experiments.
- Hierarchical (partial pooling) models for many small groups such as tenants, stores or API clients.

## Source

- Issue on the web: https://mlpills.substack.com/p/issue-139-bayesian-models-how-sure
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ff6856a53a2246)
