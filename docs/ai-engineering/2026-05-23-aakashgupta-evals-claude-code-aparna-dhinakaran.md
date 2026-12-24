---
title: "How to Run Evals in Claude Code with Aparna Dhinakaran, Founder and CPO of Arize"
source: "Product Growth (Aakash Gupta)"
date: 2026-05-23
topic: ai-engineering
tags: [evals, claude-code, agent-evals, observability, self-improving-agents, ai-pm]
link: "https://www.news.aakashg.com/p/aparna-dhinakaran-podcast"
gmail_thread: "19e51976cdeb9390"
---

## Summary

Aakash Gupta's podcast write-up with Arize co-founder and CPO Aparna Dhinakaran shows how to bootstrap evals for an agent from inside Claude Code. The argument is that the classic method (read every trace yourself, categorise errors by hand) is still the most calibrated, but it makes many teams skip evals entirely; letting Claude propose a first eval from your traces gets a working v0 in minutes. The guide covers installing Arize's skills, instrumenting the code for tracing, asking for candidate evals, narrowing them to the behaviour you care about, and running a scheduled loop that groups failures and proposes fixes for human approval.

## Key takeaways

- Install the skills with `npx skills add Arize-ai/arize-skills`; the instrumentation skill finds every LLM and tool call in the codebase and wires them to Arize tracing.
- Start broad ("suggest a good eval for my agent"), which yields output-level checks such as groundedness, priority alignment and actionability, then go one level deeper with a targeted eval (for example "is each issue's priority scored correctly?") that returns named failure categories tied to specific spans.
- The improvement loop is three moves on a schedule: fetch everything the eval flagged, group failures by pattern, propose a concrete prompt or scoring change.
- Keep a human approval gate on both eval changes and agent changes; the loop proposes, you approve.
- A model-suggested eval is an acceptable first pass, not the end state; refine it with human error analysis as data accumulates.
- Each disagreement you have with the agent's overnight output is a candidate for the next eval.

## Links

- [Arize skills](https://github.com/Arize-ai/arize-skills) — The skill pack for Claude Code that adds tracing instrumentation, eval suggestion and improvement workflows. (not read: fetch limit)
- [Evals are the new PRD with Ankur Goyal](https://www.news.aakashg.com/p/ankur-goyal-podcast) — Earlier episode with Braintrust's founder on treating evals as the product spec. (not read: fetch limit)

## Packages and tools

- [Arize](https://arize.com/) — LLM observability and evals platform used for tracing and running the evals. · area: observability
- [arize-skills](https://github.com/Arize-ai/arize-skills) — Claude Code skills for instrumenting agents and suggesting and improving evals. · area: ai-llm
- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's coding agent, used here to suggest evals and run the improvement loop on a schedule. · area: ai-llm
- [Braintrust](https://www.braintrust.dev/) — The other major evals platform the episode compares against. · area: observability

## Worth learning next

- Instrumenting a Node.js agent with OpenTelemetry-style traces for LLM and tool calls
- LLM-as-judge design and how to validate a judge against human labels
- Turning eval failure categories into regression test sets in CI

## Source

- Issue on the web: https://www.news.aakashg.com/p/aparna-dhinakaran-podcast
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e51976cdeb9390)
