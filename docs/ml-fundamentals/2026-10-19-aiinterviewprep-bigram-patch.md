---
title: "Advanced NLP Interview #5 - The Bigram Patch"
source: "AI Interview Prep"
date: 2026-10-19
topic: ml-fundamentals
tags: [classification, interview-prep, model-routing, evaluation]
link: "https://aiinterviewprep.substack.com/p/advanced-nlp-interview-5-the-bigram"
gmail_thread: "1a1548a5a2cd3ca2"
---

## Summary

A cheap bag-of-words sentiment filter sits in front of an expensive LLM and flags "not bad at all" as negative; a teammate proposes adding bigrams. The issue explains why that is only a partial fix: summing one-hot vectors throws away word order entirely, so "good not bad" and "bad not good" are the same input and no weights can separate them. Bigrams make adjacent negation reachable but miss distant negators, add no notion of similarity, and multiply the feature space.

## Key takeaways

- The failure is in the parameterisation, not the tuning: a bag of words never represented order.
- Bigrams only help when the negator is adjacent ("not bad"), not in "not the worst thing I have seen this year".
- Each n-gram order multiplies the feature dimension, which shows up as a larger train-dev gap and a bigger artifact for a component that exists to be cheap. They do still improve sentiment accuracy in published baselines, so measure rather than assume.
- Track the negation slice as its own metric: aggregate accuracy can move for unrelated reasons, which is why support caught the bug before the dashboard did.
- If the slice is narrow, route low-margin inputs to the expensive model; if it is most of the traffic, use an order-aware model (RNN or transformer) rather than a wider bag.

## Links

- [Baselines and Bigrams: Simple, Good Sentiment and Topic Classification](https://aclanthology.org/P12-2018/) — ACL 2012 short paper by Sida Wang and Christopher Manning on simple baselines and bigram features for sentiment and topic classification; the anthology page holds only the metadata. The post cites it for the finding that adding bigrams improved accuracy on every sentiment dataset tested.

## Worth learning next

- Cascades and confidence-based routing between cheap classifiers and LLMs
- Slice-based evaluation for ML and LLM features

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/advanced-nlp-interview-5-the-bigram
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1548a5a2cd3ca2)
