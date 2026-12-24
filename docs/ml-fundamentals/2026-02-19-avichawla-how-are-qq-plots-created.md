---
title: "How are QQ Plots Created?"
source: "Daily Dose of Data Science"
date: 2026-02-19
topic: ml-fundamentals
tags: [statistics, data-visualization, distributions, agent-identity, fine-tuning]
link: "https://blog.dailydoseofds.com/p/how-are-qq-plots-created-d31"
gmail_thread: "19c732f3508e5b70"
---

## Summary

The main piece builds a QQ (quantile-quantile) plot step by step to show how it compares two distributions: pair matching percentiles of each, plot the pairs, add a reference line, and read deviations from it. The issue also covers why AI agents need their own identities rather than shared service accounts (a sponsored segment) and an Unsloth guide for running fine-tuning notebooks from VS Code on a free Colab GPU.

## Key takeaways

- A QQ plot puts quantiles of distribution D1 on one axis against the same quantiles of D2 on the other; points on the reference line mean those percentiles match, deviations show where the distributions differ.
- Draw the reference line through the 25th and 75th percentile points rather than a regression fit, because a regression line is pulled by outliers.
- More plotted percentiles give a more accurate picture; the common use is checking normality by setting D2 to a normal distribution.
- Agents sharing one service account leave no way to tell which one changed production; give each agent its own short-lived cryptographic identity with real-time, task-scoped access and per-agent audit trails.
- Cited figures: IBM's 2025 breach report says 97% of organisations with AI-related breaches lacked proper AI access controls; Microsoft projects 1.3B enterprise agents by 2028.

## Links

- [Unsloth: fine-tune LLMs in VS Code with Colab GPUs](https://unsloth.ai/docs/get-started/install/vs-code) — Unsloth's guide to connecting a fine-tuning notebook in VS Code to a Google Colab runtime so you can train locally or on a free Colab GPU. (not read: fetch limit)

## Packages and tools

- [Unsloth](https://github.com/unslothai/unsloth) — Library for faster, lower-memory LLM fine-tuning with ready notebooks. · area: ai-llm
- [Teleport](https://github.com/gravitational/teleport) — Open-source identity and access platform; pitched here as a framework that gives each AI agent its own identity and scoped access. · area: security

## Worth learning next

- Use QQ plots to check whether latency or payload-size data is normal before applying mean-based alerts.
- Per-workload identity for services and agents (short-lived credentials, workload identity on AWS/Kubernetes) instead of shared API keys.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/how-are-qq-plots-created-d31
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c732f3508e5b70)
