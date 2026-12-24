---
title: "9 Agentic Patterns, Simply Explained"
source: "System Design One"
date: 2026-04-22
topic: ai-engineering
tags: [agent-design, workflows, llm-routing, agent-orchestration, design-patterns]
link: "https://newsletter.systemdesign.one/p/agentic-design-patterns"
gmail_thread: "19db5081ba9d28df"
---

## Summary

Neo Kim frames agentic patterns as the usual architecture questions (who controls the next step, what happens on failure, how data flows) applied to components that are LLMs. The post sets out an escalation ladder from a single LLM call, to workflows where your code owns the control flow, to agents where the model chooses its own steps. The free part covers the four workflow patterns (prompt chaining, routing, parallelization and orchestrator-workers) with real products and trade-offs; the agent patterns (reflection, tool use, ReAct, planning), the evaluator-optimizer loop and a code-review case study are behind the paywall.

## Key takeaways

- Use the simplest setup that works: a single LLM call already covers summarisation, classification, extraction, rewriting, translation and spec-driven code generation. Move to a workflow when steps benefit from focused prompts, and to an agent only when the number and kind of steps can't be known before it runs.
- Signal that a workflow should become an agent: you write more code for errors and special cases than for the work itself. If you can still write every step down in advance, stay with a workflow.
- At 70 to 80% of a prototype, the fix is usually better prompts or missing validation gates, not a more complex pattern.
- Prompt chaining is a CI pipeline for LLM calls: each step has a narrow prompt and a validation gate; latency grows linearly with steps and an early mistake flows downstream unless a gate catches it.
- Routing sends each input to the right prompt, model or sub-workflow (cheap models for easy queries), but the router is a single point of failure whose accuracy caps the whole system.
- Parallelization comes as sectioning (different jobs at once, merged) or voting (same job several times, flag only when two of three agree); cost multiplies per branch and you must decide up front how to handle a branch that fails.
- Orchestrator-workers lets a central LLM discover subtasks as it goes (like a general contractor); it can lose the goal, over-split simple tasks or become the bottleneck. It is still one controller, unlike a multi-agent system where agents hand control to each other.

## Links

- The examples (legal contract review, Thomson Reuters CoCounsel, Sierra AI routing across 15+ models, Intercom Fin, GitHub Advanced Security with CodeQL, Snyk and Semgrep, Cursor's agent mode) and the sponsor's AWS book link were tracking redirects only and could not be resolved. (not read: failed)
- [Multi-agent architectures explained](2026-04-30-systemdesignone-multi-agent-architectures-explained.md) — The follow-up post in this knowledge base on systems where agents coordinate without one central controller.

## Packages and tools

- [CodeQL](https://github.com/github/codeql) — GitHub's code analysis engine, an example of sectioned parallel security scanning. · area: security
- [Semgrep](https://github.com/semgrep/semgrep) — Pattern-based static analysis that runs alongside CodeQL on the same pull request. · area: security
- [Snyk](https://snyk.io/) — Dependency and code security scanner used as a parallel third-party check. · area: security
- [Cursor](https://cursor.com/) — AI editor whose agent mode is cited as an orchestrator-workers example. · area: ai-llm

## Worth learning next

- Implement a prompt chain with validation gates in Node.js (schema checks between steps) before reaching for an agent framework.
- Model routing by query difficulty and its cost and accuracy trade-offs.
- Evaluator-optimizer loops with iteration limits and budgets.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/agentic-design-patterns
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19db5081ba9d28df)
