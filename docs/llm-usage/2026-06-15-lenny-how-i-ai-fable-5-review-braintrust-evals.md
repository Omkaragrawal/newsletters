---
title: "How I AI: Claude Fable 5 review & How Braintrust uses AI agents, evals, and CI to ship better software"
source: "Lenny's Newsletter"
date: 2026-06-15
topic: llm-usage
tags: [claude, model-selection, ai-evals, ci, coding-agents, benchmarking]
link: "https://www.lennysnewsletter.com/p/how-i-ai-claude-fable-5-review-and"
gmail_thread: "19ecbd77e1604276"
---

## Summary

Two How I AI episodes. In the first, Claire Vo puts Claude Fable 5, Anthropic's first generally available Mythos-class model, through product specs, agent workflows, design, vision and multi-agent tests, and finds a strong but costly, over-thorough model that is excellent at hard technical and vision work and poor at specs and one-shot design. In the second, Braintrust CEO Ankur Goyal explains how top teams use agents for exhaustive benchmarking, treat evals as the modern PRD and invest in CI and eval pipelines as the platform agents work on.

## Key takeaways

- Match model to task: Fable 5 costs $10/$50 per million input/output tokens and burns tokens about twice as fast as other models, so keep it for hard technical problems, long-horizon work and vision, and use Sonnet or Opus for front-end, strategy, specs and design.
- Fable 5 behaves like an over-careful senior engineer: thorough and autonomous, but it reads "minimal" very literally and writes dense, hard-to-scan specs; its one-shot UI design was poor.
- Its safety design falls back to Opus 4.8 for cyber, bio, chem and distillation requests instead of refusing; Anthropic says about 95% of sessions never hit a fallback.
- Multi-agent runs worked sometimes but stalled often; subagents stopped after about three hours unattended.
- Agents make rigour cheap: no staff engineer runs as many benchmarks as an agent will, so you can test six database options on production-scale data before a platform change.
- Evals are the modern PRD: they define success with concrete cases and scoring functions, and the top priority for AI product teams is a pipeline that turns real-world data into evals automatically.
- When an agent fails, close the session and improve the evals or success criteria rather than arguing with it; encode a designer's taste as scoring functions so it scales.
- Four to six foreground agents is the human concurrency limit; give each its own isolated environment, ports and services.
- If velocity feels constrained, improve CI rather than shipping worse code faster; CI is the platform agents build on.

## Links

- [How I AI: My Honest Review of Claude Fable 5](https://www.chatprd.ai/how-i-ai/claude-fable-5-review) — Written companion to the Fable 5 episode with the test cases and results. (not read: fetch limit)
- [Ankur Goyal's Playbook for Agent-Driven Benchmarking and AI Evals](https://www.chatprd.ai/how-i-ai/ankur-goyals-playbook-for-agent-driven-benchmarking-and-ai-evals) — Blog version of the Braintrust episode. (not read: fetch limit)
- [How to Scale Expert Judgment in AI Systems with a Human Feedback Loop](https://www.chatprd.ai/how-i-ai/workflows/how-to-scale-expert-judgment-in-ai-systems-with-a-human-feedback-loop) — Workflow for turning an expert's reviews into eval scoring functions. (not read: fetch limit)
- [How to Use AI Coding Agents for Exhaustive Infrastructure Benchmarking](https://www.chatprd.ai/how-i-ai/workflows/how-to-use-ai-coding-agents-for-exhaustive-infrastructure-benchmarking) — Workflow for having agents run large benchmark matrices on infrastructure options. (not read: fetch limit)

## Packages and tools

- [Braintrust](https://www.braintrust.dev) — Eval and observability platform for AI products · area: ai-llm

## Worth learning next

- Set up a small eval suite (cases plus a scoring function) for one LLM feature and wire it into CI so regressions fail the build.
- Try having an agent benchmark two Postgres indexing or queue options on realistic data before your next design decision.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/how-i-ai-claude-fable-5-review-and
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ecbd77e1604276)
