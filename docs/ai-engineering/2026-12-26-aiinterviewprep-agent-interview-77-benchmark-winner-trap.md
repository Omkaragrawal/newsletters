---
title: "AI Agent Engineering Interview #77 - The Benchmark Winner Trap"
source: "AI Interview Prep"
date: 2026-12-26
topic: ai-engineering
tags: [agent-evals, training-data, fine-tuning, benchmarks, interview-prep]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-77"
gmail_thread: "1a2b21fc76c89e9d"
---

## Summary

An interview question about choosing training data for an agent: with 1M trajectories and compute for only 100K, should you train only on the subset of GitHub issue fixes that wins SWE-bench by a wide margin? The post argues a benchmark win shows the data resembles the test, not that it is the best data for the product. It lays out how a senior engineer would spend the 100K budget, by product scope and marginal gain across a full eval suite.

## Key takeaways

- A benchmark win tells you what a dataset is good at, not how much of it you need: training only on the SWE-bench-like subset risks capability regression, where coding improves while browsing, terminal work and tool use quietly get worse.
- Start from what ships: a GitHub-issue bot can lean on that subset; a general agent needs an eval suite covering every shipped skill plus a regression set for skills you cannot lose.
- Clean before mixing: drop failed runs, near-duplicates and anything overlapping the evals, because part of a "wide margin" may be leakage.
- Run small pilots (a few thousand trajectories per source) at two or three sizes, since source rankings can flip with scale, then allocate by marginal gain: add a source until its curve flattens, then give the next slot to whichever source still moves the suite.
- Vary the tool-call harness in training, or the model learns the format along with the skill, and budget in tokens rather than trajectories, since one long trace can cost as much as dozens of short ones.

## Links

- [AI Agent Engineering Interview #77 - The Benchmark Winner Trap](https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-77) — The post itself; the email has no other content links. (not read: from issue text)

## Packages and tools

- [SWE-bench](https://www.swebench.com/) — Benchmark of real GitHub issue fixes used to score coding agents; the benchmark the subset wins. · area: ai-llm

## Worth learning next

- Data-mixture ablations and scaling-law pilots: how labs pick mixtures before a full training run.
- Building a regression eval set for an LLM feature you ship, so a model or prompt change cannot silently drop a skill.

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-77
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2b21fc76c89e9d)
