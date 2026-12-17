---
title: "AI Agent Engineering Interview #70 - The Prompt Order Trap"
source: "AI Interview Prep"
date: 2026-12-13
topic: ai-engineering
tags: [interview-prep, prompt-engineering, few-shot, evals]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-70"
gmail_thread: "1a26d6732f4a956a"
---

## Summary

An interview question: reordering the same few-shot demos moves a classifier's accuracy by 8 points and there are no labels. The answer is to stop chasing accuracy and instead reject orderings that make the model ignore its input (label collapse), using the entropy of predicted labels on unlabeled data, as in Lu et al.

## Key takeaways

- With no labels, filter few-shot orderings by label collapse instead of accuracy: run each candidate ordering on an unlabeled probing set and drop the ones whose predicted labels have low entropy (GlobalE).
- Random shuffling and averaging just samples the variance; adding more demos doesn't reliably remove order sensitivity.
- Bad orderings break the model through recency bias: the last demos or the majority label decide the output for almost every input.
- 8 demos give 40,320 permutations; sample a few dozen. The paper reports about 13% relative gain over 11 classification tasks.
- GlobalE needs only predicted labels, so it works behind an API without logprobs. If the real class mix is skewed (say 90/10), compare against that prior instead of maximising entropy.
- Good orderings don't transfer between models: re-run the search on every model swap, and confirm with real labels once they exist.

## Links

- [AI Agent Engineering Interview #70 - The Prompt Order Trap](https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-70) — The post itself, read from the email: why few-shot order changes results, the label-free GlobalE filter, its limits with skewed classes, and a model answer. It has no outbound links.
- [Fantastically Ordered Prompts and Where to Find Them (Lu et al.)](https://arxiv.org/abs/2104.08786) — The paper the answer is based on: few-shot order sensitivity and entropy-based selection of orderings using a model-generated probing set. (not read: from issue text)

## Worth learning next

- Label-free smoke checks for LLM classifiers in production (predicted label distribution drift against the expected prior).

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-70
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a26d6732f4a956a)
