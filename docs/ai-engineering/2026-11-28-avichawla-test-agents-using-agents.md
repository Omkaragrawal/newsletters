---
title: "Test Agents Using Agents"
source: "Daily Dose of Data Science"
date: 2026-11-28
topic: ai-engineering
tags: [agent-evals, llm-as-judge, testing, crewai]
link: "https://blog.dailydoseofds.com/p/test-agents-using-agents-528"
---

## Summary

Shows how to test a conversational agent with simulation instead of fixed input/output assertions: a user-simulator agent talks to the agent under test and a judge agent scores the exchange against natural-language criteria. The demo uses CrewAI for a travel-planner agent, LangWatch Scenario to orchestrate the run and PyTest as the runner. A second section explains activation checkpointing for memory-efficient training of large models.

## Key takeaways

- Agents produce open-ended language, so exact-match tests don't work; simulate users and use an LLM judge with explicit criteria.
- Three roles: the agent under test (wrapped in an adapter with a call() method), a user simulator, and a judge.
- Running the test as a normal PyTest case lets agent scenarios live in CI alongside other tests.
- The demo judge failed a run because the agent never asked for the user's location, which a criterion required; the fix was a prompt change to ask for missing info.
- Activation checkpointing stores activations only at segment boundaries and recomputes the rest during backprop, cutting memory roughly to sqrt(M) for about 15-25% more compute, often offset by larger batches.

## Worth learning next

- Writing scenario tests for an LLM feature in a Node.js service (simulated user plus judge) and running them in CI.
- Calibrating LLM-as-judge criteria against human labels.
