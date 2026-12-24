---
title: "[Hands-on] Rebuilding Claude Code's Harness"
source: "Daily Dose of Data Science"
date: 2026-07-20
topic: ai-engineering
tags: [agent-harness, claude-code, crewai, sub-agents, sandboxing, agent-memory]
link: "https://blog.dailydoseofds.com/p/hands-on-rebuilding-claude-codes"
gmail_thread: "19f7bb2556a37145"
---

## Summary

Argues that Claude Code's edge comes mostly from its harness, the ordinary code around the model that handles planning, tools, memory and safety, rather than the model. The issue rebuilds that harness layer by layer in CrewAI: the core tool-calling loop, file tools and custom tools, planning and per-agent reasoning, a hierarchical manager with specialist sub-agents, an E2B sandbox plus human approval, and persistent memory with checkpoints. It tests the result on a small BankAccount codebase with two bugs and three failing tests, and marks which parts a framework gives you and which stay your job.

## Key takeaways

- The agent loop is trivial (call model, run requested tools, append results, repeat until no tool calls); reliability on real codebases comes from the layers around it.
- Planning fights "context rot": keep a step-by-step plan in context so the goal isn't crowded out by tool output (Claude Code's to-do list does this job).
- Sub-agents protect the main context: delegate exploration or testing to a helper that works in its own context and returns only a summary.
- Safety comes from a sandbox and approvals, not from prompts: run shell and code in a fresh, throwaway VM (E2B) and gate sensitive actions behind human review.
- Use files as external memory: write large results to disk and keep only the filename in context; trim tool output (for example, keep the last 4,000 characters of test output).
- Separate checkpointing (resume a run after interruption) from persistent memory (facts and preferences across runs); JSON files are easy to inspect, SQLite holds up better under frequent checkpoints.
- Harness layers add API calls and cost, and some are workarounds for current model limits: Anthropic dropped context resets once Opus 4.5 stopped ending tasks early.
- Test agents against a suite of failing tests with an "implementation only" rule so they can't pass by editing the tests.

## Links

- [CrewAI docs](https://docs.crewai.com/) — Documentation for every CrewAI feature used: agents, tasks, crews, planning, hierarchical process, memory and checkpoints. (not read: fetch limit)
- [CrewAI on GitHub](https://github.com/crewAIInc/crewAI) — The open-source agent orchestration framework used for the rebuild. (not read: fetch limit)
- The project's own code repository and Anthropic's claude.ai-clone evaluation example are linked through redirects only. (not read: fetch limit)

## Packages and tools

- [CrewAI](https://github.com/crewAIInc/crewAI) — Python framework for orchestrating agents with planning, delegation, memory and checkpointing. · area: ai-llm
- [crewai-tools](https://github.com/crewAIInc/crewAI-tools) — Tool pack with FileReadTool, DirectoryReadTool, FileWriterTool and E2B execution tools. · area: ai-llm
- [E2B](https://e2b.dev/) — Sandboxed cloud VMs for running agent-generated code, created per session and destroyed afterwards. · area: devops-infra
- [Claude Code](https://www.anthropic.com/claude-code) — The production harness being reverse-engineered. · area: ai-llm
- [pytest](https://pytest.org/) — Test runner the agent calls as its verifiable goal. · area: testing

## Worth learning next

- Build the same layered harness in TypeScript (for example with the Claude Agent SDK) for a Node.js repo, with tests as the stop condition.
- Measure cost per task with and without planning and sub-agents to see when the extra calls pay off.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/hands-on-rebuilding-claude-codes
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f7bb2556a37145)
