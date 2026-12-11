---
title: "The Pulse: new gig offers devs $150-$250/hour to train AI models"
source: "The Pragmatic Engineer"
date: 2026-12-10
topic: engineering-career
tags: [ai-training, evals, rlhf, contracting]
link: "https://newsletter.pragmaticengineer.com/p/the-pulse-new-gig-offers-devs-150-4ee"
---

## Summary

Reports that AI data vendors (Mercor, G2i, Turing, micro1, Surge AI and others) are recruiting experienced engineers, especially open-source maintainers, at $150-250 per hour to review coding-agent output and build evals for frontier labs. Engineers doing the work describe the task types, which range from interesting (writing evals and RL environments) to tedious (scoring agent transcripts). It also covers vendor economics and the short-term, unstable nature of these contracts.

## Key takeaways

- Typical tasks: turn a real PR from a codebase you know into an eval that grades agent solutions; score agent responses along a user journey; pick the better of two outputs with a written rationale; build RL environments and benchmarks.
- Writing a good eval means producing a "perfect" reference solution plus a grader that scores varied solutions fairly; reviewers check run logs to avoid tests that are unfair given the prompt.
- Recruiters screen for hands-on agent use (e.g. "describe your coding agent setup and the last time it got something wrong") and value pre-AI open-source contributions or high-bar employers.
- Demand has shifted toward staff-plus engineers; most labs outsource human RLHF to vendors, and datasets are often sold to several labs.
- Contracts last a few months with no stability; some contractors game per-task pay by using LLMs, which hurts data quality.

## Worth learning next

- How to design code evals and graders for AI agents (reference solutions, hidden tests, rubric scoring).
- RLHF and RL-environment basics, to understand how coding models are trained.
