---
title: "Advanced NLP Interview #1 - The Innocent Checkpoint"
source: "AI Interview Prep"
date: 2026-10-15
topic: ml-fundamentals
tags: [interview-prep, classification, mlops, debugging, tokenization]
link: "https://aiinterviewprep.substack.com/p/advanced-nlp-interview-1-the-innocent"
gmail_thread: "1a13ffd5cb775abb"
---

## Summary

This interview scenario asks why a classifier's accuracy collapses overnight when its weights file is byte-identical and no training ran. The answer splits any classifier, LLMs included, into three separately chosen parts: parameterisation (the features and scoring function), learning (how the weights are set) and inference (the rule that turns scores into a decision). An unchanged checkpoint rules out only learning, so the first suspects are the feature extractor and the decision rule, both of which live in application code and change with normal deploys. Only if those are clean, and the inputs themselves have changed, should you go back to the model and look at coverage of new vocabulary or traffic.

## Key takeaways

- Retraining is the wrong first move when the weights did not change; look at the layers that did.
- Inference bugs include a swapped label map, a changed tie-break when a score is exactly zero, and switching between argmax and sampling.
- Feature-extractor bugs include an added lowercasing step that orphans case-sensitive weights and a re-serialised vocabulary index that lines weights up with the wrong features.
- Tokenizers, vocabularies and label maps ship on the app's deploy cadence without a model version bump, so version and test them with the model.
- Reopen the model only on evidence that the input distribution changed (new language, surface or traffic), and then check coverage rather than corruption.

## Links

- [Advanced NLP Interview #1 - The Innocent Checkpoint](https://aiinterviewprep.substack.com/p/advanced-nlp-interview-1-the-innocent) — The post itself, which cites no outside sources. It argues that an unchanged weights file only clears the learning step, so the label map, tie-break rule and feature extractor in application code are the first places to look after an overnight accuracy drop.

## Worth learning next

- Add contract tests that pin the tokenizer, vocabulary hash and label map next to each model artifact in your LLM or ML service.
- Read about ML model monitoring and data drift detection to tell input shift apart from pipeline bugs.

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/advanced-nlp-interview-1-the-innocent
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a13ffd5cb775abb)
