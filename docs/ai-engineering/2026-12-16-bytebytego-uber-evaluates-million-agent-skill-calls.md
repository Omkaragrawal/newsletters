---
title: "How Uber Evaluates A Million Agentic Skill Calls Every Month"
source: "ByteByteGo"
date: 2026-12-16
topic: ai-engineering
tags: [agent-skills, agent-evals, llm-as-judge, ai-cost, mcp]
link: "https://blog.bytebytego.com/p/how-uber-evaluates-a-million-agentic"
gmail_thread: "1a27fb3cb2302c3e"
---

## Summary

How Uber grew an internal marketplace of agent skills (SKILL.md workflows) from one to more than 5,000 in a year, with over a million skill calls a month, and how it keeps them good. It covers tiered ownership, a spec-first authoring tool, evals on both outcome and trajectory, ablation to prove a skill helps, per-invocation cost measurement, a "code mode" that moves fixed steps into scripts, and a papercut loop that turns agent friction into tests.

## Key takeaways

- Prove a skill earns its place with ablation: replay real prompts with and without it and let a blind judge compare. Uber's warehouse-query skill cut tool calls 13%, tool errors 6x and time 31%, and won 87% of comparisons.
- Judge both the outcome (is the answer right?) and the trajectory (right skills, tools, sources and recovery steps?); either alone misses failures.
- Suggested eval mix: about 5% golden cases with mocked tools, 80% real prompts graded on trajectory, 15% author-judged cases; run them in clean sandboxes to expose laptop-only dependencies.
- Tests that pass 70 to 90% of the time are often more informative than ones that always pass; show noise bands from repeated identical runs before calling a change an improvement.
- Load progressively: about 100 tokens of name and description first, the body (under 500 lines) on use, scripts and references only when a step needs them.
- Cost per invocation comes from diffing cumulative session cost around the call; moving bulky lookups to a worker agent on a smaller model cut one skill's cost 46%.
- Code mode: with 100+ MCP tools, definitions alone took 50K to 70K tokens; scripts that call tools through a gateway and write results to files let the agent read only what it needs.

## Links

- [How Uber Evals 1 Million Agent Skill Invocations a Month](https://www.uber.com/in/en/blog/optimizing-ubers-agent-skills/) — Uber's own post: the skill marketplace grew from 1 skill in October 2025 to over 5,000, with Skill Workshop, a skill linter, the papercut bug-report loop, an 87% win rate for the warehouse-query skill, and a code-mode example that cut a 50-row query from about 1.4M tokens to about 900.

### References in Uber's post

- [Agent Skills specification](https://agentskills.io) — The open format for SKILL.md-based skills that Uber's marketplace follows. (not read: from issue text)
- [Code Mode (Cloudflare)](https://blog.cloudflare.com/code-mode/) — Cloudflare's idea of having agents write code against tool APIs instead of loading every tool definition, which inspired Uber's code mode. (not read: from issue text)
- [Uber's efficient software factory](https://www.uber.com/us/en/blog/efficient-software-factory/) — Uber's earlier post on its AI-assisted software delivery setup. (not read: from issue text)

## Packages and tools

- [OpenTelemetry](https://opentelemetry.io/) — Telemetry standard Uber uses to emit skill usage events from agent hooks. · area: observability
- [Model Context Protocol](https://modelcontextprotocol.io/) — Protocol for giving agents external tools; its full tool definitions were the context cost that code mode avoids. · area: ai-llm
- [Claude Code](https://www.anthropic.com/claude-code) — Coding agent that Uber's aifx CLI installs skills into. · area: ai-llm
- [aifx](https://www.uber.com/in/en/blog/optimizing-ubers-agent-skills/) — Uber's internal CLI that installs skills and plugins across Claude Code, Codex and OpenCode (not public). · area: cli-terminal
- [OpenCode](https://opencode.ai/) — Open-source coding agent also supported by aifx. · area: ai-llm

## Worth learning next

- Write a SKILL.md for a recurring Node.js backend task and measure it with a with/without ablation on a handful of real prompts.
- Trajectory-level evals (tool choice and order) for an agent, alongside outcome checks.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-uber-evaluates-a-million-agentic
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a27fb3cb2302c3e)
