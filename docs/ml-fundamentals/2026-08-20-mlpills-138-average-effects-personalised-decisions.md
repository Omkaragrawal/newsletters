---
title: "Issue #138 - From Average Effects to Personalised Decisions"
source: "Machine Learning Pills"
date: 2026-08-20
topic: ml-fundamentals
tags: [causal-inference, uplift-modelling, meta-learners, double-machine-learning, causal-forests]
link: "https://mlpills.substack.com/p/issue-138-from-average-effects-to"
gmail_thread: "1a01f998aa17d3cb"
---

## Summary

Part 3 of a causal inference series, on estimating how a treatment's effect varies across people (the Conditional Average Treatment Effect, CATE) and turning that into targeting decisions. It compares the four meta-learners (S, T, X and R), explains Double Machine Learning's residualisation and cross-fitting, covers causal forests with honest splitting, and then uplift modelling with the persuadables/sure things/lost causes/sleeping dogs framing and Qini curves for evaluation. The sections on causal discovery, tooling and a workflow checklist are paid.

## Key takeaways

- Averages hide what matters: a zero-average drug can help one group and harm another, and a modest campaign lift can be great for 20% of customers and harmful for another 20%. CATE asks what the effect is for units that look like x.
- CATE is supervised learning without a label, since you only ever see one potential outcome; you fit models to observed outcomes and difference, residualise or split towards the effect.
- S-learner (one model, treatment as a feature) is simple but regularisation shrinks small effects to zero, so "no heterogeneity" from it proves nothing. T-learner (one model per arm) can turn uneven smoothing (5,000 vs 500,000 rows) into fake effects. X-learner imputes the missing counterfactual and weights by propensity, which helps with 5% treated / 95% control holdouts. R-learner / DML residualises outcome and treatment and gives valid confidence intervals.
- DML needs cross-fitting (fit nuisance models on one fold, residualise on another) and relies on Neyman orthogonality so small nuisance errors don't bias the effect; use it when someone asks for the error bar.
- Causal forests split to maximise effect differences, not prediction error, and use "honesty" (separate samples for splitting and estimating) to give per-unit confidence intervals; grf in R and EconML's CausalForestDML in Python are the standard implementations.
- A response model ranks by P(respond) and wastes budget on sure things; an uplift model ranks by incremental change. Avoid "sleeping dogs" whom treatment pushes the wrong way (a renewal reminder that triggers cancellation).
- Evaluate uplift with a randomised holdout and Qini curves; protect that permanent control group, and expect effect drift (pair with an exploration layer such as Thompson Sampling).

## Links

- [Issue #137 - From Randomized to Natural Experiments](https://mlpills.substack.com/p/issue-137-from-randomized-to-natural) — Part 2 of the series: RCTs, adjustment methods and quasi-experimental designs for estimating average effects. (not read: fetch limit)
- Part 1 of the series (foundations, potential outcomes and the fundamental problem of causal inference) — linked from the issue only through a tracking redirect. (not read: failed)

## Packages and tools

- [EconML](https://github.com/py-why/EconML) — Python library for heterogeneous treatment effects, including CausalForestDML and the meta-learners. · area: ai-llm
- [grf](https://github.com/grf-labs/grf) — R package for generalized random forests and causal forests. · area: ai-llm
- [XGBoost](https://github.com/dmlc/xgboost) — Gradient boosting library usable as the base model inside meta-learners. · area: ai-llm
- [LightGBM](https://github.com/microsoft/LightGBM) — Gradient boosting framework, another common meta-learner base model. · area: ai-llm

## Worth learning next

- Build a small uplift model on a public dataset with EconML or CausalML and compare its Qini curve to a plain response model.
- Apply the uplift framing to product decisions you'd log from a backend (for example which users a retention notification actually helps), and design the randomised holdout into the service.

## Source

- Issue on the web: https://mlpills.substack.com/p/issue-138-from-average-effects-to
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a01f998aa17d3cb)
