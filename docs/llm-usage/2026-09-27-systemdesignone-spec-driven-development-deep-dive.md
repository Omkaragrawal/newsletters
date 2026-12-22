---
title: "Spec Driven Development - A Deep Dive"
source: "System Design One"
date: 2026-09-27
topic: llm-usage
tags: [spec-driven-development, coding-agents, graphrag, human-in-the-loop, agent-security]
link: "https://newsletter.systemdesign.one/p/spec-driven-development-ai-agents"
gmail_thread: "1a0e274ec47eae72"
---

## Summary

Issue #181 explains spec-driven development (SDD) for AI agents working on large enterprise codebases, using the sponsor Blitzy as the case study. Its running example: an agent migrates task notifications, every test passes, but a user who turned off email still gets emails. It argues a longer prompt cannot fix three problems (understanding the existing system, building the right change, trusting autonomous work) and walks through specs, rules vs generation prompts, requirement clarification, code knowledge graphs and GraphRAG, change-impact analysis, reviewed action plans, scope limits, verification vs validation, drift checks, permissions and human oversight. Product claims are the sponsor's.

## Key takeaways

- A spec fixes objective, scope (what must not change, for example billing notifications), requirements, expected behaviour, edge cases and acceptance criteria before the agent runs. Specs can be spec-first, spec-anchored (kept to guide later changes) or spec-as-source (regenerate plans and tests from it).
- Separate project-wide rules (style, "every new business logic needs tests", security) from per-change generation prompts.
- Clarify early and tell unknowns (missing information) apart from assumptions (guesses); a bad assumption gets more expensive the further it travels into plan and code.
- Retrieval finds relevant files; a code knowledge graph (calls, dependencies, inheritance, control flow) shows how they connect. Traverse forward (what does this call) and backward (what depends on it) to judge blast radius.
- Review the plan before code generation, set explicit scope and exclusion boundaries, run independent tasks in parallel and dependent ones in order.
- Verification (meets the spec) is not validation (meets the real need); tests only catch what they check, so review output against the original requirements and watch for drift during execution.
- Treat retrieved code, comments and docs as data, not instructions (prompt-injection risk); apply least privilege for repos, tools and network; put human-in-the-loop checkpoints on integrations, migrations, regulated logic and auth/session code.

## Links

- [Spec Driven Development - A Deep Dive](https://newsletter.systemdesign.one/p/spec-driven-development-ai-agents) — The post itself; its references (GitHub Spec Kit docs, Microsoft GraphRAG, the original RAG paper, OWASP Top 10 for LLM and agentic applications, a Copilot security study and Blitzy docs) were tracking redirects that could not be resolved.

## Packages and tools

- [GitHub Spec Kit](https://github.com/github/spec-kit) — Open-source toolkit for spec-driven development with coding agents. · area: ai-llm
- [Blitzy](https://blitzy.com/) — Sponsor's autonomous enterprise development platform used as the case study. · area: ai-llm

## Worth learning next

- Writing a short spec (scope, invariants, acceptance tests) before handing a backend change to Claude Code.
- OWASP Top 10 for LLM and agentic applications, applied to agents with repo and tool access.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/spec-driven-development-ai-agents
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0e274ec47eae72)
