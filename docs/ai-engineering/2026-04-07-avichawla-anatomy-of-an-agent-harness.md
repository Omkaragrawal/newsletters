---
title: "The Anatomy of an Agent Harness"
source: "Daily Dose of Data Science"
date: 2026-04-07
topic: ai-engineering
tags: [agent-harness, ai-agents, context-engineering, agent-architecture, claude-code]
link: "https://blog.dailydoseofds.com/p/the-anatomy-of-an-agent-harness"
gmail_thread: "19d64a18ee3fc9a7"
---

## Summary

Avi Chawla's deep dive argues that agent quality now depends more on the harness (everything wrapping the model) than on the model itself. It defines the harness as the orchestration loop, tools, memory, context management, state, error handling and guardrails, places harness engineering above prompt and context engineering, and lists eleven production components with how Claude Code, OpenAI's Agents SDK and Codex, LangGraph and CrewAI implement each. It closes with a single-cycle walkthrough, the "scaffolding" view that harnesses should thin out as models improve, and seven design decisions every harness architect makes.

## Key takeaways

- Harness beats model: LangChain moved from outside the top 30 to rank 5 on TerminalBench 2.0 by changing only the code around the same model; "if you're not the model, you're the harness."
- Errors compound: ten steps at 99% success each give only about 90.4% end to end, so classify failures (transient: retry with backoff; LLM-recoverable: return the error as a tool result; user-fixable: interrupt; unexpected: surface) and cap retries (Stripe's harness allows two).
- Fewer tools, better agents: Vercel removed 80% of v0's tools and got better results, and Claude Code cuts context by about 95% by lazy-loading tools; split into multiple agents only past roughly 10 overlapping tools or clearly separate domains.
- Verification loops are what make agents production-grade: tests, linters and type checkers, screenshots for UI, or an LLM judge; giving the model a way to check its work reportedly improves quality 2 to 3x.
- Context tactics that work: compaction that keeps decisions and open bugs, masking old tool outputs while keeping the calls, just-in-time retrieval with grep/glob instead of whole files, and sub-agents that return 1,000 to 2,000-token summaries; ACON-style pruning cut tokens 26 to 54% with 95%+ accuracy kept.
- Keep permission enforcement outside model reasoning: the model decides what to try, the tool layer decides what is allowed (Claude Code gates about 40 capabilities at project load, per call, and with explicit confirmation for risky actions).
- Run read-only tool calls concurrently and mutating ones serially; for long tasks across many context windows, persist progress in files and git commits so a fresh session can reorient.
- A sound harness gets better with stronger models without adding complexity; Manus was rebuilt five times in six months, each time removing scaffolding.

## Links

- [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629) — The paper behind the thought-action-observation loop that most harnesses run. (not read: fetch limit)

## Packages and tools

- [Claude Agent SDK](https://www.npmjs.com/package/@anthropic-ai/claude-agent-sdk) — Anthropic's SDK exposing the Claude Code harness through a single streaming `query()` loop. · area: ai-llm
- [OpenAI Agents SDK](https://github.com/openai/openai-agents-python) — Code-first agent runtime with a Runner, function and hosted tools, guardrails with tripwires and handoffs. · area: ai-llm
- [LangGraph](https://github.com/langchain-ai/langgraph) — Models the agent as a typed state graph with checkpointing at super-step boundaries. · area: ai-llm
- [Deep Agents](https://github.com/langchain-ai/deepagents) — LangChain's harness with planning todos, a file system for context, sub-agents and memory. · area: ai-llm
- [CrewAI](https://github.com/crewAIInc/crewAI) — Role-based multi-agent framework (agents, tasks, crews) with a deterministic Flows layer. · area: ai-llm
- [Junie](https://www.jetbrains.com/junie/) — JetBrains' coding agent, cited for masking old tool outputs. · area: ai-llm
- [Playwright](https://www.npmjs.com/package/playwright) — Browser automation used for visual verification of UI tasks. · area: testing

## Worth learning next

- Implement the four-way error classification and a two-retry cap in a Node.js tool-calling loop, returning tool errors to the model as results.
- Plan-and-execute versus ReAct (LLMCompiler's reported 3.6x speedup) for multi-step backend automation.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/the-anatomy-of-an-agent-harness
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d64a18ee3fc9a7)
