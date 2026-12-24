---
title: "The Agent Loop: How AI Goes From Answering Questions to Doing Things"
source: "ByteByteGo"
date: 2026-07-08
topic: ai-engineering
tags: [agent-loop, agent-design, react, agent-guardrails, agent-harness, workflows]
link: "https://blog.bytebytego.com/p/the-agent-loop-how-ai-goes-from-answering"
gmail_thread: "19f425ebb9f9c1bb"
---

## Summary

ByteByteGo walks up the ladder from a single LLM call to a full agent: the augmented LLM (tools, retrieval, memory), developer-designed workflows (prompt chaining, routing, parallelisation, orchestrator-worker, evaluator-optimizer), and finally the agent, which is an LLM in a loop where the model itself decides when to stop. It breaks each loop turn into perceive, reason, act and observe, lists the four branches a model output can take, walks through a ReAct trace for an order-status support bot, and places guardrails at every point where the loop touches the outside world. It closes with the costs: compounding error, the harness the loop needs, and the many cases where a plain workflow is the better choice.

## Key takeaways

- The defining line between a workflow and an agent is who decides the number of steps: the developer at design time (workflow) or the model at runtime (agent); a max-turns cap is only a safety net, not the stop signal.
- Per-step reliability compounds badly: 95% success per step gives about 60% end-to-end over 10 steps and about 36% over 20, which is why coding agents with test feedback (higher per-step reliability) do better than open-ended agents.
- Every model output picks one branch: final answer (exit), tool call (run it and feed the result back), handoff (swap to a specialist agent with the same state), or a pure reasoning turn (ReAct style).
- Observation must be a first-class step: without feeding the tool result back before the next decision, the loop collapses into a chain running on expectations.
- Put guardrails at the interfaces: input guardrails before the main model (often a small, fast model to catch injection or off-scope asks), tool guardrails before and after each tool call (block, replace or rewrite), output guardrails before the user sees the answer.
- The harness matters as much as the model: Anthropic fixed a failing long-running app build with an initializer agent writing a feature list, a coding agent doing one feature per session, a progress file between sessions and git history for recovery.
- Most production LLM systems are, and should be, workflows: predictable, debuggable and cheaper; reach for an agent only when the path can't be designed up front.

## Links

- [Building effective agents (Anthropic)](https://www.anthropic.com/research/building-effective-agents) — Anthropic's guide that defines the augmented LLM, separates workflows from agents, catalogues the workflow patterns and argues for starting with the simplest design. (not read: fetch limit)
- [Effective harnesses for long-running agents (Anthropic)](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) — Anthropic's write-up of the initializer-plus-coding-agent scaffold, feature list, progress file and git history used to keep multi-session agent work on track. (not read: fetch limit)
- [Running agents (OpenAI Agents SDK)](https://openai.github.io/openai-agents-python/running_agents/) — SDK docs for the runner loop: final output ends the run, tool calls and handoffs continue it, with a max-turns limit. (not read: fetch limit)
- [Guardrails (OpenAI Agents SDK)](https://openai.github.io/openai-agents-python/guardrails/) — SDK docs for input, output and tool guardrails and where each runs in the loop. (not read: fetch limit)
- [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629) — The paper behind the thought / action / observation pattern used by most agent frameworks. (not read: fetch limit)

## Packages and tools

- [OpenAI Agents SDK](https://github.com/openai/openai-agents-python) — OpenAI's agent framework with a built-in loop, handoffs and three guardrail families. · area: ai-llm
- [Claude Agent SDK](https://www.npmjs.com/package/@anthropic-ai/claude-agent-sdk) — Anthropic's SDK for building agents on the Claude Code harness, used in the long-running agent experiment. · area: ai-llm

## Worth learning next

- Implement a minimal agent loop in Node.js (perceive, reason, act, observe) with a max-turns cap and tool input/output validation, then compare it to a fixed prompt chain for the same task.
- Measure per-step success rates in an agent's traces to estimate end-to-end reliability before adding more steps.

## Source

- Issue on the web: https://blog.bytebytego.com/p/the-agent-loop-how-ai-goes-from-answering
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f425ebb9f9c1bb)
