---
title: "The Missing Piece of Agent Self-Improvement"
source: "Daily Dose of Data Science"
date: 2026-08-07
topic: ai-engineering
tags: [agent-observability, self-improving-agents, regression-testing, llm-as-judge, agent-harness]
link: "https://blog.dailydoseofds.com/p/the-missing-piece-of-agent-self-improvement"
gmail_thread: "19fd861e38cadcc8"
---

## Summary

The issue looks at why most agents never get better on their own: a failure is noticed, a human patches the code, and the agent carries nothing forward. It walks through Nous Research's Hermes agent, which saves successful approaches as reusable SKILL.md files, prunes them with a background curator, and refines prompts, skills and tool descriptions offline with GEPA (an evolutionary prompt search, no fine-tuning). It then argues Hermes only learns from success, and pairs it with Opik (sponsored partner) to cover production failures: trace, diagnose with the Ollie coding agent, approve a diff, rerun in a sandbox and lock the case in as a plain-English regression test.

## Key takeaways

- A real self-improvement loop needs two halves: reuse what worked (saved skills) and turn production failures into fixes plus regression tests; most agents only have the manual patch-and-redeploy path.
- Agents fail steps before the wrong final answer, so learning needs the full trace of LLM calls and tool calls, not just the output.
- Skill-saving loops have pitfalls: self-bias (the agent rates weak solutions highly and saves them) and auto-generated skills overwriting better hand-written ones; keep a curator and review.
- GEPA-style optimisation runs offline on collected traces and keeps the best prompt or skill variants; it improves behaviour without retraining weights but only after someone reruns it.
- Plain-English assertions judged by an LLM can replace a labelled eval dataset for regression suites; rerun the exact failing input end to end to verify a fix.
- Hermes caps an agent at 90 turns; traces show where turns are wasted in loops.

## Links

- [Opik (comet-ml/opik)](https://github.com/comet-ml/opik) — Apache-2.0 LLM observability and evaluation platform from Comet: traces LLM calls and multi-step agents, runs datasets, experiments and LLM-as-judge metrics in CI, ships an agent optimizer SDK, and self-hosts with Docker or Kubernetes.
- [Hermes Agent (NousResearch/hermes-agent)](https://github.com/NousResearch/hermes-agent) — Self-improving agent that runs in a terminal or chat apps, with agent-curated memory, skills it creates after complex tasks and improves in use, and cross-session recall.
- [Hermes Agent Self-Evolution](https://github.com/NousResearch/hermes-agent-self-evolution) — The offline evolution repo the issue cites: genetic-Pareto prompt evolution (GEPA) over execution traces to improve prompts, skills and tool descriptions without GPU training. (not read: fetch limit)

## Packages and tools

- [Opik](https://github.com/comet-ml/opik) — Open-source agent tracing, test suites, agent sandbox and optimizer with 50+ framework integrations · area: observability
- [Hermes Agent](https://github.com/NousResearch/hermes-agent) — Open-source self-improving agent that saves SKILL.md skills and uses GEPA offline · area: ai-llm
- [opik-hermes](https://github.com/comet-ml/opik) — Plugin that traces every Hermes turn into Opik (`pip install opik-hermes`) · area: observability
- [pip-audit](https://github.com/pypa/pip-audit) — Scans a Python environment for known vulnerable packages (used as the demo task) · area: security
- [Tiger Cloud](https://www.tigerdata.com/) — Sponsor: managed TimescaleDB with Hypercore row-to-columnar storage for time-series · area: databases-orms

## Worth learning next

- Build a small trace-to-regression-test loop for your own agent (OpenTelemetry-style spans plus an LLM-judged test suite in CI).
- DSPy and GEPA prompt optimisation, and how it compares with fine-tuning.
- Skill libraries for coding agents (SKILL.md) and how to curate them.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/the-missing-piece-of-agent-self-improvement
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19fd861e38cadcc8)
