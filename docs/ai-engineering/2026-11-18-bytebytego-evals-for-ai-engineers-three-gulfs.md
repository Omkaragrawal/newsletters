---
title: "Evals for AI Engineers"
source: "ByteByteGo"
date: 2026-11-18
topic: ai-engineering
tags: [evals, llm-testing, prompt-engineering, llm-as-judge]
link: "https://blog.bytebytego.com/p/evals-for-ai-engineers"
gmail_thread: "1a1ef81f4ad85aa6"
---

## Summary

An excerpt from Hamel Husain and Shreya Shankar's book Evals for AI Engineers introducing the "Three Gulfs" of LLM application development (comprehension, specification, generalization) and the Analyze-Measure-Improve evaluation loop. It uses an email-processing agent as the running example to show how to diagnose which kind of failure you have before choosing a fix.

## Key takeaways

- Gulf of comprehension: you don't yet know what real inputs (forwards, quoted threads, signatures, PDF junk) and outputs look like; read more traces before changing anything.
- Gulf of specification: the prompt leaves choices unstated (format, which name, explicit vs implicit requests); fix by making requirements explicit.
- Gulf of generalization: the spec is clear but the model still fails on some inputs; measure the rate and use stronger fixes (examples, better retrieval, fine-tuning, or moving the task out of the LLM, e.g. read sender from metadata).
- Analyze = read traces and list failure modes; Measure = build code-based or LLM-as-judge evaluators to quantify each failure (e.g. boilerplate in 8% of summaries); Improve = apply the fix that matches the gulf.
- Evaluation is iterative, not a one-time check; requirements only become clear after looking at real outputs.
- Required rigour depends on stakes and on whether users can spot errors themselves.

## Links

- [Evals for AI Engineers: Systematically Measuring and Improving AI Applications](https://www.amazon.com/dp/B0GTYQTYDP) — The book by Hamel Husain and Shreya Shankar that this post is excerpted from; per the excerpt it teaches a repeatable analyze, measure, improve process for finding and fixing LLM application failures. (not read: failed)

## Packages and tools

- [React](https://react.dev) — UI library, named only in the excerpt's code-generation example about producing a working React app. · area: frontend-ui

## Worth learning next

- Build a trace-review and failure-mode taxonomy for one LLM feature, then automate checks for the top failures.
- LLM-as-judge design and how to validate judges against human labels.

## Source

- Issue on the web: https://blog.bytebytego.com/p/evals-for-ai-engineers
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1ef81f4ad85aa6)
