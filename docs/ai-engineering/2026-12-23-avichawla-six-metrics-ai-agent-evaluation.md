---
title: "Six Key Metrics for AI Agent Evaluation"
source: "Daily Dose of Data Science"
date: 2026-12-23
topic: ai-engineering
tags: [agent-evaluation, deepeval, tool-calling, llm-routing, mixture-of-agents]
link: "https://blog.dailydoseofds.com/p/six-key-metrics-for-ai-agent-evaluation-8ae"
gmail_thread: "1a2a044e73731072"
---

## Summary

The main piece shows how to evaluate an agent beyond its final answer with DeepEval's six agent metrics: four that read the whole execution trace (plan quality, plan adherence, task completion, step efficiency) and two that zoom into a single tool-calling span (tool correctness, argument correctness). It walks through tracing a toy travel-booking agent with `@observe`, scoring it against a set of goldens, and generating multi-turn test cases with a conversation simulator. The issue opens with NeuTTS Mini 1, a small open-source on-device text-to-speech model, and closes with a comparison of LLM routing against Mixture of Agents.

## Key takeaways

- Task completion alone hides waste: an agent that needs 9 tool calls and one that needs 3 both score 1.0, so pair it with a step-efficiency metric that penalises redundant or repeated calls (your token bill and latency notice even if pass/fail does not).
- Split evaluation into two layers: full-trace metrics (did it plan well, follow the plan, finish, without waste) and component metrics on the tool-calling span (right tools, right arguments).
- Tool correctness is reference-based (compare called tools to expected tools); argument correctness is referenceless and uses an LLM judge to check whether arguments fit the input.
- Tracing needs only a decorator that tags each function's role (`agent`, `llm`, `tool`); full-trace metrics start from the agent span, component metrics from a named span.
- Keep 20 to 50+ goldens covering edge cases (bad dates, ambiguous destinations, cancellations) and re-run them on every prompt, model or tool change to see exactly which metric degrades.
- A conversation simulator plays the user from a scenario, an expected outcome and a persona, then conversational metrics check that every user intention was met (completeness) and that each turn stayed on topic (relevancy); a run can score high on one and low on the other.
- LLM routing sends each prompt to one model chosen by an intent classifier and a cost ranker; Mixture of Agents asks several models independently and lets one aggregator combine them. Routing optimises cost per task, MoA trades cost for quality beyond any single model.
- On-device TTS: an 80 MB, 47M-parameter model on a ggml C++ engine runs on CPU with first speech in about 50 ms on Android, removing per-sentence cloud API cost and sending no personal data off the device.

## Links

- Everyone is sleeping on this new text-to-speech model — NeuTTS Mini 1 by Neuphonic: open source, 47M parameters, runs on CPU with word timestamps, 9 languages, streaming output and voice cloning; the authors built an offline screen reader with it (not read: from issue text; redirect-only link)
- [neuphonic/neutts](https://github.com/neuphonic/neutts) — The model's GitHub repository with the C++ ggml-based engine for embedding it in mobile and desktop apps (not read: from issue text)
- DeepEval GitHub repo — The open-source evaluation framework (14k+ stars) whose agent metrics and simulator the piece uses (not read: from issue text; redirect-only link)
- Agent evaluation guide in the docs — DeepEval's documentation on full-trace and component-level agent metrics (not read: from issue text; redirect-only link)
- Conversation Simulator docs — DeepEval's documentation on generating multi-turn test cases from scenario definitions (not read: from issue text; redirect-only link)
- LLM Routing vs Mixture of Agents — The authors' earlier deep dive on LLM routing with the open-source Plano router, including a working demo; it cites Nous Research's HermesBench result where a MoA preset beat each model alone by about six points (not read: from issue text; redirect-only link)

## Packages and tools

- [DeepEval](https://github.com/confident-ai/deepeval) — Open-source LLM and agent evaluation framework with plan quality, plan adherence, task completion, step efficiency, tool correctness and argument correctness metrics plus a ConversationSimulator · area: ai-llm
- [NeuTTS](https://github.com/neuphonic/neutts) — Small open-source on-device text-to-speech model (NeuTTS Mini 1) that runs on CPU, streams output and clones voices · area: ai-llm
- [ggml](https://github.com/ggml-org/ggml) — Tensor library behind llama.cpp that NeuTTS's C++ engine builds on · area: ai-llm
- [LangGraph](https://github.com/langchain-ai/langgraph) — Agent framework named as one the traced example could stand in for · area: ai-llm
- [CrewAI](https://github.com/crewAIInc/crewAI) — Multi-agent framework also named as a target for the same evaluation approach · area: ai-llm

## Worth learning next

- Add trace-level agent evals to a Node.js agent service: tag spans with OpenTelemetry and score step efficiency in CI.
- LLM-as-judge reliability: when a referenceless metric like argument correctness can be trusted.
- Cost-aware LLM routing in an API gateway for a backend that calls several model providers.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/six-key-metrics-for-ai-agent-evaluation-8ae
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2a044e73731072)
