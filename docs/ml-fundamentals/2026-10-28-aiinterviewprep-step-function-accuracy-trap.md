---
title: "Advanced NLP Interview #13 - The Step-Function Accuracy Trap"
source: "AI Interview Prep"
date: 2026-10-28
topic: ml-fundamentals
tags: [llm-evaluation, scaling-laws, interview-prep, metrics]
link: "https://aiinterviewprep.substack.com/p/advanced-nlp-interview-13-the-step"
---

## Summary

An interview question asks whether a 65B model is better than a 33B one when its validation loss is clearly lower but few-shot benchmarks barely moved and one task regressed. The issue explains that loss and benchmarks measure at different resolutions: loss is a smooth average of log-probability, while accuracy only changes once the correct answer becomes the top choice. A strong answer explains the gap with error bars, per-domain loss and serving cost before choosing which signal to trust.

## Key takeaways

- Accuracy is a step function: the correct answer's probability can rise from 20% to 35% with no accuracy change if a wrong option still sits at 40%.
- Benchmarks have error bars: on 500 questions at about 60% accuracy the standard error is about 2.2 points, so a 1-2 point "regression" can be noise.
- Few-shot scores shift with prompt format, example choice and seed; one run is one sample, not a conclusion.
- Validation loss averages over the whole data mix, so a gain may come from code or other languages rather than the reasoning a benchmark tests; break loss down per domain.
- Use loss for training health and within-family comparisons (same data, same tokenizer), and track a continuous proxy such as the log-prob of the correct answer.
- Report benchmarks with confidence intervals across prompts and seeds, prefer high signal-to-noise tasks, and weigh small gains against roughly 2x serving cost.

## Worth learning next

- Building an LLM eval harness that logs answer log-probs and confidence intervals, not just accuracy.
- Statistics for comparing models: standard error, bootstrap intervals and multi-seed runs.
