---
title: "AI Agent Engineering Interview #26 - The Benchmark Autonomy Trap"
source: "AI Interview Prep"
date: 2026-09-25
topic: ai-engineering
tags: [interview-prep, agent-design, workflows, benchmarks]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-26"
gmail_thread: "1a0d7efbd05a6197"
---

## Summary

An interview question: a newer model running a task as a free-form agent beats your year-old fixed LLM workflow (hard-coded vendor list, fixed steps, pick the cheapest) on your benchmark, so do you delete the workflow? The post argues both "yes, scaffolding is dead weight" and "no, agents are unpredictable" are wrong because they skip the real question. Free preview only: the email stops after framing the problem; its teaser says swapping workflows for agents trades code-enforced guarantees (including security) for prompt-injectable variance.

## Key takeaways

- A benchmark score is an average, but a deterministic workflow was shipped for its guarantees; before replacing it, list what it guaranteed and check whether the benchmark measures any of that.
- Hard-coded steps enforce constraints in code (allowed vendors, ordering, cost rules); a free-form agent enforces them only through prompts, which can be injected or ignored.
- Migrate by keeping the guarantees as code-level checks around the agent rather than deleting them with the workflow.

## Links

- [AI Agent Engineering Interview #26](https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-26) — The post itself (paywalled after the framing).

## Worth learning next

- Workflow vs agent trade-offs: where to keep deterministic orchestration around LLM steps.
- Writing evals for invariants (never pick an unapproved vendor) rather than only average task score.

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-26
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0d7efbd05a6197)
