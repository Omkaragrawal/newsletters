---
title: "Test Agents Using Agents"
source: "Daily Dose of Data Science"
date: 2026-11-28
topic: ai-engineering
tags: [agent-evals, llm-as-judge, testing, crewai]
link: "https://blog.dailydoseofds.com/p/test-agents-using-agents-528"
gmail_thread: "1a21f0ce3d6446e8"
---

## Summary

Shows how to test a conversational agent with simulation instead of fixed input/output assertions: a user-simulator agent talks to the agent under test and a judge agent scores the exchange against natural-language criteria. The demo uses CrewAI for a travel-planner agent, LangWatch Scenario to orchestrate the run and PyTest as the runner. A second section explains activation checkpointing for memory-efficient training of large models.

## Key takeaways

- Agents produce open-ended language, so exact-match tests don't work; simulate users and use an LLM judge with explicit criteria.
- Three roles: the agent under test (wrapped in an adapter with a call() method), a user simulator, and a judge.
- Running the test as a normal PyTest case lets agent scenarios live in CI alongside other tests.
- The demo judge failed a run because the agent never asked for the user's location, which a criterion required; the fix was a prompt change to ask for missing info.
- Activation checkpointing stores activations only at segment boundaries and recomputes the rest during backprop, cutting memory roughly to sqrt(M) for about 15-25% more compute, often offset by larger batches.

## Links

- [Scenario documentation](https://langwatch.ai/scenario) — LangWatch's agent testing framework built on simulation: LLM-powered user simulators drive multi-turn conversations, tool calls can be validated and a judge can score at any point, and it works with frameworks such as LangGraph, CrewAI and Pydantic AI.

## Packages and tools

- [LangWatch Scenario](https://github.com/langwatch/scenario) — Framework-agnostic agent testing library; agents implement an AgentAdapter with call(), and scenario.run pits them against a user simulator and a judge · area: testing
- [CrewAI](https://github.com/crewAIInc/crewAI) — Multi-agent orchestration framework used for the travel-planner agent under test · area: ai-llm
- [pytest](https://pytest.org) — Python test runner that executes the agent scenarios · area: testing
- [uv](https://github.com/astral-sh/uv) — Fast Python package and project manager, used to run the tests (`uv run pytest`) · area: build-tooling
- [PyTorch](https://pytorch.org) — Deep learning framework; its checkpoint_sequential implements activation checkpointing in the second section · area: ai-llm

## Worth learning next

- Writing scenario tests for an LLM feature in a Node.js service (simulated user plus judge) and running them in CI.
- Calibrating LLM-as-judge criteria against human labels.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/test-agents-using-agents-528
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a21f0ce3d6446e8)
