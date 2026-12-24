---
title: "Six Key Metrics for AI Agent Evaluation"
source: "Daily Dose of Data Science"
date: 2026-04-08
topic: ai-engineering
tags: [agent-evals, ai-evals, deepeval, agent-metrics, tool-calling]
link: "https://blog.dailydoseofds.com/p/six-key-metrics-for-ai-agent-evaluation"
gmail_thread: "19d698bf49af242e"
---

## Summary

Shows how to evaluate an agent beyond its final answer using DeepEval's six agentic metrics, on a toy travel-booking agent traced with the `@observe` decorator. Four full-trace metrics score the plan, plan adherence, task completion and step efficiency; two component-level metrics score tool choice and tool arguments. It then uses DeepEval's conversation simulator to generate multi-turn test cases from scenarios and scores them for completeness and per-turn relevancy.

## Key takeaways

- Task completion alone hides waste: an agent that takes 9 tool calls (retries, duplicate API calls) and one that takes 3 can both score 1.0, while cost and latency differ; pair it with a step-efficiency metric.
- Two layers: full-trace metrics (PlanQuality, PlanAdherence, TaskCompletion, StepEfficiency) read the whole run from the `agent` span; component metrics (ToolCorrectness, ArgumentCorrectness) attach to a specific `llm`/`tool` span.
- ToolCorrectness is reference-based (compares tools called with expected tools); ArgumentCorrectness is referenceless (an LLM judge checks arguments fit the input).
- Scale test cases with a simulator: each scenario has a goal, an expected outcome and an optional user persona; the simulator plays the user until the outcome is reached or turns run out.
- A conversation can score high on completeness and low on turn relevancy if the agent wandered off-topic before getting there; keep 20-50+ goldens with edge cases and re-run them on every prompt, model or tool change.

## Links

- [DeepEval on GitHub](https://github.com/confident-ai/deepeval) — The open-source LLM evaluation framework used in the post, with the agentic metrics, tracing and conversation simulator. (not read: fetch limit)
- The agent evaluation guide and Conversation Simulator docs were linked only through tracking redirects and could not be resolved. (not read: fetch limit)

## Packages and tools

- [DeepEval](https://github.com/confident-ai/deepeval) — Open-source LLM and agent evaluation framework with plan, tool and conversation metrics · area: ai-llm

## Worth learning next

- Add trace-level evals (step count, tool correctness) to an agent built on your Node.js backend, not just output checks.
- LLM-as-judge reliability: when referenceless metrics like argument correctness can be trusted.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/six-key-metrics-for-ai-agent-evaluation
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d698bf49af242e)
