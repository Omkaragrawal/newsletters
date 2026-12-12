---
title: "Advanced NLP Interview #3 - The Softmax Confidence Trick"
source: "AI Interview Prep"
date: 2026-10-17
topic: ml-fundamentals
tags: [softmax, classification, interview-prep, evaluation]
link: "https://aiinterviewprep.substack.com/p/advanced-nlp-interview-3-the-softmax"
gmail_thread: "1a14a27e0ecc4384"
---

## Summary

An interview scenario: a classifier auto-approves anything scoring above 0.9 after softmax, a fourth label is added, accuracy stays flat, but the auto-approve queue fills with junk. The point is that softmax output is a normalized comparison across the labels offered for one input, not a measured probability of being correct. Adding a label changes the denominator, so a threshold tuned on three classes now sits somewhere else, while accuracy (which only reads the argmax) hides the problem.

## Key takeaways

- Softmax values sum to 1 over the candidate labels for a single input; nothing in the operation checks correctness against held-out data.
- A 0.9 is a "vote share": with one candidate you always get 100%, and normalization always produces a winner even when every raw score is weak.
- Accuracy and threshold gates read different things: accuracy uses the argmax, a gate uses the magnitude, so one can stay stable while the other breaks.
- Set the gate from measured precision on a held-out split: of the inputs that would be auto-approved at this threshold, what share were actually correct.
- Re-measure the threshold whenever the label set changes, and give the model an explicit abstain path.

## Links

- [A Tutorial on Energy-Based Learning (LeCun et al., 2006)](http://yann.lecun.com/exdb/publis/pdf/lecun-06.pdf) — Cited by the post as the source for the idea that energy-based models need no proper normalisation and that probabilistic models are the special case whose energies can be normalised, so a normalised score is a convenience for comparison rather than proof of correctness. (not read: failed)

## Worth learning next

- Calibration methods (temperature scaling, reliability diagrams, expected calibration error)
- Precision-at-threshold analysis for LLM-based classification and routing

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/advanced-nlp-interview-3-the-softmax
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a14a27e0ecc4384)
