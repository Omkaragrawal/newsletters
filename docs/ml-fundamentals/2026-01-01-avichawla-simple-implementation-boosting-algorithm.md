---
title: "A Simple Implementation of Boosting Algorithm"
source: "Daily Dose of Data Science"
date: 2026-01-01
topic: ml-fundamentals
tags: [machine-learning, decision-trees, ml-basics, classical-ml]
link: "https://blog.dailydoseofds.com/p/a-simple-implementation-of-boosting-b33"
gmail_thread: "19b7b6ea3b84d59c"
---

## Summary

Builds gradient boosting by hand with scikit-learn's `DecisionTreeRegressor` to show how each new model uses what the previous ones got wrong: fit a tree, compute residuals (true minus predicted), fit the next tree on those residuals, add its predictions to the ensemble, and repeat. On a toy dataset the R² rises from 0.68 with one tree to 0.81 with two and about 0.88 with three, and plotting the fit after each tree shows the ensemble hugging the data more closely. It frames every boosting algorithm as three design choices. The issue opens with a lifetime-membership sale.

## Key takeaways

- Boosting is defined by three choices: how each tree is built (split features and criteria), how the next tree is steered (the loss function; for squared error that means fitting residuals) and how much each tree contributes to the final sum (its weight or learning rate).
- Fitting each new tree on the residuals of the current ensemble steadily improves the fit: 0.68 to 0.81 to about 0.88 R² in three rounds on the toy data.
- Changing those three choices gives different algorithms; XGBoost adds a regularised objective that penalises tree complexity.
- Keep adding trees with care: more rounds keep lowering training error, so use a validation set and a small learning rate to avoid overfitting.

## Links

- [A Simple Implementation of Boosting Algorithm](https://blog.dailydoseofds.com/p/a-simple-implementation-of-boosting-b33) — The issue on the web.
- [Formulating and Implementing XGBoost From Scratch](https://www.dailydoseofds.com/formulating-and-implementing-xgboost-from-scratch/) — Visual deep dive on why boosting often beats bagging and how trees fitted to residuals form an ensemble, then XGBoost's regularised objective and greedy stepwise tree addition; the full derivation and code are members-only (not read: paywall, beyond the introduction).

## Packages and tools

- [scikit-learn](https://scikit-learn.org/) — `DecisionTreeRegressor` used to build the boosting ensemble by hand · area: ai-llm
- [XGBoost](https://github.com/dmlc/xgboost) — Gradient boosting library with a regularised objective, referenced for the full formulation · area: ai-llm

## Worth learning next

- Gradient boosting with a learning rate and early stopping (XGBoost or LightGBM) on a tabular dataset.
- Why boosting reduces bias while bagging reduces variance.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/a-simple-implementation-of-boosting-b33
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19b7b6ea3b84d59c)
