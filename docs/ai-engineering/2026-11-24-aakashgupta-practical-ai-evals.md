---
title: "A FAANG PM's Guide to Practical AI Evals"
source: "Product Growth (Aakash Gupta)"
date: 2026-11-24
topic: ai-engineering
tags: [evals, llm-as-judge, ai-product, agents]
link: "https://www.news.aakashg.com/p/practical-ai-evals"
gmail_thread: "1a20afaa5cc059f5"
---

## Summary

A podcast companion piece on building evaluations for AI products in four steps: define what good means, set a target bar, scale grading with an LLM judge, and keep humans sampling the judge. It also splits eval ownership between PMs (what good means, launch bar, ship decisions) and engineers (judges, pipelines, cost). The second half is career and compensation material for AI PMs.

## Key takeaways

- Define good with the "3 H's" (helpful, honest/grounded, harmless) turned into specific yes/no checks per use case; use code-based pass/fail checks wherever code can decide.
- Prefer binary scores over 1-5 scales for judgement calls: faster to verify, and the real decision (fix or not) is binary.
- Set the bar between a floor (the competitor or a plain baseline) and a realistic ceiling (best model, often 70-80% on hard tasks); if below the bar, narrow the product to slices it gets right around 80% of the time.
- Seed the suite with paid human experts, then calibrate an LLM judge to agree with them about 70-80% of the time; keep sampling judged outputs weekly with humans.
- After launch, track eval cost as well as score and treat cost reduction as an engineering target.

## Links

- [Full podcast episode on YouTube](https://youtu.be/MnGPn36NgK8) — The video interview behind this post, in which a former big-tech AI PM builds practical evals step by step inside Microsoft Foundry. (not read: failed)
- [Humanity's Last Exam](https://lastexam.ai) — Benchmark of 2,500 hard closed-ended questions across more than a hundred subjects, written by about 1,000 experts with the Center for AI Safety and Scale AI, with a private set held back to catch overfitting; the post cites it to show that even top benchmarks cap out well below 100%.

## Packages and tools

- [Microsoft Foundry](https://ai.azure.com) — Microsoft's platform for building AI apps and agents; the episode uses it to build the eval suite and LLM judge. · area: ai-llm
- [Braintrust](https://www.braintrust.dev) — Eval and observability platform, covered in an earlier how-to the post points back to. · area: observability
- [Arize](https://arize.com) — LLM observability and evaluation platform, also covered in an earlier how-to. · area: observability
- [Amazon Bedrock](https://aws.amazon.com/bedrock/) — AWS managed model service, named as another place that ships LLM judges. · area: ai-llm
- [Google Cloud Vertex AI](https://cloud.google.com/vertex-ai) — Google Cloud's AI platform, the GCP option for LLM-judge evaluation. · area: ai-llm
- [Claude Code](https://code.claude.com/docs/en/quickstart) — Anthropic's coding agent, offered as a do-it-yourself way to build and run judges. · area: ai-llm
- [Claude Cowork](https://claude.com/product/cowork) — Anthropic's desktop agent, used unmodified as the 45% floor baseline for the contract agent example. · area: ai-llm

## Worth learning next

- Building a code-based plus LLM-judge eval harness for an LLM feature in a Node.js service, run in CI.
- Judge calibration: measuring agreement with human labels and avoiding judge bias.

## Source

- Issue on the web: https://www.news.aakashg.com/p/practical-ai-evals
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a20afaa5cc059f5)
