---
title: "The Sequence Radar - Issue 927: Last Week in AI: Model Madness: The Frontier Has a Refresh Button"
source: "TheSequence"
date: 2026-09-06
topic: ai-engineering
tags: [ai-news, agent-harness, agent-evals, llm-as-judge, distillation]
link: "https://thesequence.substack.com/p/the-sequence-radar-issue-927-last"
gmail_thread: "1a076702aa4414e5"
---

## Summary

TheSequence's weekly roundup. The editorial covers a week of frontier releases (OpenAI's GPT-6 Astra, Anthropic's Claude Fable 5.1 and Mythos 5.1, Meta's Muse Spark 1.3 and Google's Gemini 3.8 Flash plus Flash Cyber) and argues that sustained, affordable execution is the new frontier, while the fast release pace taxes builders with constant re-evaluation. The research section summarises six papers on self-built agent harnesses, terminal environments from agent trajectories, long-horizon business agents, LLM judges for tool calling, generative retrieval trained with RL, and distillation during mid-training. A funding list closes the issue.

## Key takeaways

- Every model upgrade needs fresh evals, cost comparisons and regression checks; measure completed workflows and fewer human rescues, and keep upgrades reversible.
- Performance increasingly depends on the harness: OpenAI tuned the Codex harness for Astra's computer use, and Meta trained Muse Spark 1.3 across multiple harnesses so it generalises between environments.
- Agents' weak spot is holding the original requirements across long tasks, handling interruptions and asking for help; Muse Spark 1.3 targets exactly that.
- LLM judges for tool-calling degrade as tasks get harder and can get worse when shown the ground-truth sequence, due to over-anchoring (Agent JudgeBench), so don't over-trust LLM-as-judge on complex agent traces.
- Models can build their own agent harnesses that match human baselines in some domains, but evolving them stably and transferring across runtimes remains hard (HarnessDev).
- Logit distillation in mid-training helps reasoning but slows factual recall; applying reverse-KL only where the teacher is confident keeps both (Switch Distillation).
- High profit in a simulated year-long e-commerce run did not mean good negotiation, fraud avoidance or efficiency, so single-metric agent evals hide failures (E-Commerce Bench).

## Links

- [The Sequence Radar #927](https://thesequence.substack.com/p/the-sequence-radar-issue-927-last) — The issue on the web. Links to the four model announcements, the papers (HarnessDev from ByteDance Seed, Terminal-Universe and E-Commerce Bench from Qwen, Agent JudgeBench from ServiceNow, CoGR from Apple, Switch Distillation from Meta) and the funding news are tracking redirects that could not be resolved (not read: from issue text).

## Worth learning next

- Build a regression eval suite for your agent workflows that runs on every model change.
- Read up on LLM-as-judge reliability and when to prefer deterministic checks on tool-call traces.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-radar-issue-927-last
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a076702aa4414e5)
