---
title: "How Stripe Detects Fraudulent Transactions Within 100 ms"
source: "ByteByteGo"
date: 2026-04-28
topic: system-design
tags: [fraud-detection, case-study, machine-learning, feature-store, precision-recall, payments]
link: "https://blog.bytebytego.com/p/how-stripe-detects-fraudulent-transactions"
gmail_thread: "19dd20e48a37c2b4"
---

## Summary

A case study of Stripe Radar, which scores every payment against 1,000+ signals in under 100 ms. Stripe replaced its Wide & Deep ensemble (XGBoost plus a deep network) with a multi-branch DNN called Shield NeXt, inspired by ResNeXt, cutting training time by over 85% without losing the recall XGBoost provided. The post explains the network-data advantage (90% of cards seen before, labels arriving automatically through disputes), learned embeddings that transfer fraud patterns across regions, and why choosing a blocking threshold is a per-merchant business decision. It closes with explainability features, real-time feature computation and safe per-merchant model rollout.

## Key takeaways

- Separate the data science problem (move the whole precision-recall curve up with better features, data and models) from the business problem (pick the operating point for each merchant's margins).
- Removing XGBoost would have cost 1.5% recall, so Stripe rebuilt its strengths inside a multi-branch DNN; training dropped to under two hours, enabling several experiments a day.
- Retraining the same model on fresh data improves recall by up to 0.5 percentage points per month; automated train-tune-evaluate tooling tripled release cadence.
- Before release, compare false-positive, block and authorisation rates per merchant, not just in aggregate, and keep score distributions stable around each merchant's threshold.
- Every training feature must be computable in production at low latency (for example the top IPs seen with a card), so features are declared once and served from up-to-date per-entity state.
- Manual review of borderline payments lets merchants reshape their own precision-recall trade-off; blocked payments have unknown outcomes, so production precision needs counterfactual estimation.

## Links

- [How we built it: Stripe Radar](https://stripe.com/blog/how-we-built-it-stripe-radar) — Stripe's engineering account of Radar's architecture changes, features, embeddings and deployment safeguards. (not read: fetch limit)
- [A primer on machine learning for fraud detection](https://stripe.com/in/blog/a-primer-on-machine-learning-for-fraud-detection) — Stripe's guide to precision, recall, thresholds, rules and manual review in fraud systems. (not read: fetch limit)

## Packages and tools

- [XGBoost](https://github.com/dmlc/xgboost) — Gradient-boosted trees; the "wide" half of Radar's old ensemble · area: ai-llm
- [Elasticsearch](https://github.com/elastic/elasticsearch) — Search engine Radar uses to surface related transactions for merchants · area: databases-orms
- [Stripe Radar](https://stripe.com/radar) — Stripe's fraud detection product with custom rules and review queues · area: security

## Worth learning next

- Feature stores and online/offline feature parity for real-time scoring in a Node.js payments service.
- Choosing thresholds from business economics (cost of a false decline vs a chargeback).
- Canary and per-segment rollout checks for ML models, not only for code.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-stripe-detects-fraudulent-transactions
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19dd20e48a37c2b4)
