---
title: "A FAANG PM's Guide to Practical AI Evals"
source: "Product Growth (Aakash Gupta)"
date: 2026-11-24
topic: ai-engineering
tags: [evals, llm-as-judge, ai-product, agents]
link: "https://www.news.aakashg.com/p/practical-ai-evals"
---

## Summary

A podcast companion piece on building evaluations for AI products in four steps: define what good means, set a target bar, scale grading with an LLM judge, and keep humans sampling the judge. It also splits eval ownership between PMs (what good means, launch bar, ship decisions) and engineers (judges, pipelines, cost). The second half is career and compensation material for AI PMs.

## Key takeaways

- Define good with the "3 H's" (helpful, honest/grounded, harmless) turned into specific yes/no checks per use case; use code-based pass/fail checks wherever code can decide.
- Prefer binary scores over 1-5 scales for judgement calls: faster to verify, and the real decision (fix or not) is binary.
- Set the bar between a floor (the competitor or a plain baseline) and a realistic ceiling (best model, often 70-80% on hard tasks); if below the bar, narrow the product to slices it gets right around 80% of the time.
- Seed the suite with paid human experts, then calibrate an LLM judge to agree with them about 70-80% of the time; keep sampling judged outputs weekly with humans.
- After launch, track eval cost as well as score and treat cost reduction as an engineering target.

## Worth learning next

- Building a code-based plus LLM-judge eval harness for an LLM feature in a Node.js service, run in CI.
- Judge calibration: measuring agreement with human labels and avoiding judge bias.
