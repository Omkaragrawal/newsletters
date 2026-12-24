---
title: "Autoresearch and the experimental society"
source: "Exponential View"
date: 2026-04-02
topic: llm-usage
tags: [autoresearch, agent-loops, llm-as-judge, experimentation]
link: "https://www.exponentialview.co/p/autoresearch-and-the-experimental-society"
gmail_thread: "19d4f25762f63401"
---

## Summary

Azeem Azhar on Andrej Karpathy's autoresearch, a roughly 600-line Python loop in which a human sets the direction and success criteria and an agent keeps running experiments inside those guardrails. Karpathy's first run trained a GPT-2-level model 11% faster over two days and found 20 real improvements; Shopify's CEO ran 37 overnight experiments on an internal model and got a 0.8B-parameter version beating his earlier 1.6B one by 19%. Azhar tried the same hypothesise-test-score-iterate loop on ordinary knowledge work and hit the missing piece: unlike ML training, a pricing decision or a draft has no built-in score. His version, AutoBeta, adds an "oracle", a panel of synthetic judges that scores each output against fixed criteria and collapses it to one number the loop can optimise. The full playbook is for paying members, so the mail stops there.

## Key takeaways

- An agent loop is only as good as its score: autoresearch works on ML because each training run returns a metric; for knowledge work you must construct one.
- Autoresearch also solves agent drift by design: the human fixes the objective and constraints, and the agent only iterates inside them.
- One way to build a score for fuzzy work: a panel of LLM judges scoring against pre-written criteria, averaged into a single number (with the usual risk of optimising the judge rather than the outcome).
- Cheap overnight experiment loops let non-specialists improve models (Shopify's 37 runs halved model size while scoring 19% better).

## Links

The mail's links are tracking redirects; the link below was found by search and not opened. The members-only AutoBeta playbook is not included.

- [karpathy/autoresearch (GitHub)](https://github.com/karpathy/autoresearch) — Karpathy's autonomous experiment loop for training small language models on one GPU. (not read: fetch limit)

## Packages and tools

- [autoresearch](https://github.com/karpathy/autoresearch) — Small Python harness where an agent edits training code, runs short experiments and keeps changes that improve a fixed metric · area: ai-llm

## Worth learning next

- LLM-as-judge evaluation design: rubrics, judge bias and calibration against human labels.
- Applying the same loop to backend work, for example an agent tuning a query or a Node.js hot path against a benchmark score.

## Source

- Issue on the web: https://www.exponentialview.co/p/autoresearch-and-the-experimental-society
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d4f25762f63401)
