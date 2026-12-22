---
title: "How to Run Good Agents in Production"
source: "Refactoring"
date: 2026-09-30
topic: ai-engineering
tags: [agents, observability, orchestration, human-in-the-loop, governance]
link: "https://refactoring.fm/p/how-to-run-good-agents-in-production"
gmail_thread: "1a0f1d09978577cd"
---

## Summary

Third part of a series (with Kestra as partner) on moving AI from personal tools into reliable production workflows. The agenda covers observability for agent runs, boundaries for sensitive data and separating workers from orchestration, human-in-the-loop gates that resume without replaying work, and starting by exposing governed flows as tools for trusted agents. The email includes the observability section before the paywall (free preview only).

## Key takeaways

- Logging only token spend and the final answer breaks down once long, expensive runs fail halfway; you need step-level visibility.
- For each run capture: intermediate step outputs, tokens and cost per step/model/tool, every tool and MCP call with inputs and outputs, what triggered the run (human, schedule, webhook, another agent), and state at failure (what was committed, what is safe to retry).
- Ideally get all of that from one system rather than stitched-together in-house logging.

## Links

- [How to Run Good Agents in Production](https://refactoring.fm/p/how-to-run-good-agents-in-production) — the full essay; links to the earlier orchestration and AI governance pieces were tracking redirects that could not be resolved.

## Packages and tools

- [Kestra](https://kestra.io/) — Open-source workflow orchestration platform (the post's partner). · area: devops-infra

## Worth learning next

- OpenTelemetry tracing for LLM and tool calls.
- Checkpointing agent workflows so approval gates resume without re-running steps.

## Source

- Issue on the web: https://refactoring.fm/p/how-to-run-good-agents-in-production
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0f1d09978577cd)
