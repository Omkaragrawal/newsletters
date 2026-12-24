---
title: "How Production LLMs Reason Better At Inference Time"
source: "Daily Dose of Data Science"
date: 2026-08-15
topic: ai-engineering
tags: [test-time-compute, reasoning, chain-of-thought, reward-models, llm-inference]
link: "https://blog.dailydoseofds.com/p/how-production-llms-reason-better"
gmail_thread: "1a002035b1b6ea8d"
---

## Summary

A visual tour of eight ways to make an LLM "think harder" at inference time without touching its weights. They fall into parallel scaling (sample several answers and pick one), sequential scaling (extend one trajectory) and tree methods that combine both: chain of thought, majority voting, best-of-N with a reward model, extended thinking budgets, self-refinement, Tree of Thought, beam search with a process reward model, and MCTS. For each it gives the failure mode and evidence. The opening segment, promoting an agent-oriented open-source backend (InsForge) over Supabase for coding agents, adds one useful point about backend context and token cost.

## Key takeaways

- Inference-time compute is a recurring per-request cost while training cost is paid once, so it is the cheapest thing to try first and the most expensive to keep; under FLOPs-matched comparisons it beat a 14x larger model on problems the small model could already sometimes solve.
- Majority voting needs no reward model and fixes random mistakes, but it amplifies a consistent misreading (all samples agree on the wrong answer) and only works when answers can be compared for equality.
- Best-of-N has a peak: as optimisation pressure on a proxy reward model rises, true reward rises then falls, so a large N starts finding answers the reward model likes rather than correct ones.
- More thinking is not always better: inverse-scaling tasks lose accuracy as traces lengthen, and self-refinement was net negative on GSM8K for GPT-3.5 (fixed 7.6% of wrong answers, broke 8.8% of right ones). Prompting reasoning models for chain of thought mostly adds tokens.
- Beam search with a process reward model beats best-of-N at small budgets but falls behind as budgets grow, and works best on medium-difficulty problems; DeepSeek dropped MCTS and PRMs for R1 and moved the search into the weights with rule-based RL rewards (R1-Zero: 15.6% to 71.0% on AIME 2024).
- From the opening segment: coding agents burn tokens discovering backend state (tables, RLS policies, auth providers) through many partial MCP calls and ambiguous error codes; a single structured topology dump, narrowly scoped skills and semantic exit codes cut a full-stack RAG build from 10.4M to 3.7M tokens in the authors' test.

## Packages and tools

- [InsForge](https://github.com/InsForge/InsForge) — Open-source, Docker-self-hostable backend with Supabase-like primitives designed for agents: one CLI call returns backend topology in about 500 tokens, four scoped skills, structured JSON with semantic exit codes. · area: ai-llm
- [Supabase](https://github.com/supabase/supabase) — Postgres backend platform used as the comparison; its MCP returns broad docs and ambiguous errors to agents. · area: databases-orms

## Worth learning next

- Self-consistency (majority voting) on a classification or extraction endpoint, measuring accuracy gain against token cost.
- Reward hacking and Goodhart effects when using LLM-as-judge to pick among candidates.
- Designing backend APIs and CLIs for agents: compact state summaries and unambiguous error codes.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/how-production-llms-reason-better
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a002035b1b6ea8d)
