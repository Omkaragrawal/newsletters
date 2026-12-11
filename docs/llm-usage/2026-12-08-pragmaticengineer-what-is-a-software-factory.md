---
title: "What's a 'software factory' anyway?"
source: "The Pragmatic Engineer"
date: 2026-12-08
topic: llm-usage
tags: [software-factory, coding-agents, ci-cd, engineering-practices]
link: "https://newsletter.pragmaticengineer.com/p/what-is-a-software-factory"
---

## Summary

Traces the "software factory" idea from Bob Bemer's 1968 paper through Hitachi's and SDC's 1970s factories to today's agentic pipelines at OpenAI, Ramp, Stripe, Uber and others. Historically, factories succeeded when they standardised practices and training, and failed when unfamiliar requirements arrived. The 2026 versions are mostly much better developer tooling: cloud coding harnesses, AI code review, agentic deploys and monitoring. The article questions whether "factory" is the right frame at all versus plain engineering rigor.

## Key takeaways

- Hitachi cut late projects from 74% (1970) to 7% (1974) mainly through standard practices and training, not automation.
- SDC's factory worked for nine of ten projects, then broke on an unfamiliar domain (LAPD) where requirements analysis took two years.
- The Ralph loop (run the agent repeatedly with a fresh context, one plan item per iteration) became a built-in feature of harnesses, so "loop engineering" faded fast.
- Modern "factories" combine cloud coding harnesses, AI code review, automated rollouts, agentic log monitoring and AI on-call helpers.
- Prefer small "dark loops" (e.g. reviewer agent feeds fixes back to builder agent) over a fully autonomous "dark factory"; slop in, slop out still applies.
- More AI-written code shifts the bottleneck to review and verification, reviving interest in static analysis and formal methods.

## Worth learning next

- Building an agent-assisted review/fix loop in CI for a Node.js repo (lint, tests, AI reviewer, human gate).
- Context engineering for long-running coding agents.
