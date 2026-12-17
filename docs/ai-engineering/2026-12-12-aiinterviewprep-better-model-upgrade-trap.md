---
title: "AI Agent Engineering Interview #69 - The \"Better Model\" Upgrade Trap"
source: "AI Interview Prep"
date: 2026-12-12
topic: ai-engineering
tags: [ai-agents, evals, prompt-engineering, model-migration, interview-prep]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-69"
gmail_thread: "1a26a03d206de381"
---

## Summary

An interview-style issue (paywalled midway) on why moving an agent to a "strictly better" model breaks tasks that used to pass. Prompts hand-tuned for months fit one model's quirks and hide real requirements in unwritten wording. The senior answer treats prompts as compiled output of a source you keep, so a model upgrade is a re-run against evals rather than a re-tweak.

## Key takeaways

- Prompts are compiled artifacts, not source code: keep the real source (requirements, evals) and regenerate prompts per model, the way you recompile for a new CPU rather than rewriting assembly.
- The best prompt wording is model-specific: on PaLM 2-L, "Take a deep breath and work on this problem step-by-step" scored 80.2 vs 71.8 for "Let's think step by step" on GSM8K, a result found by search scored against an eval, not by intuition.
- Hand-tuning buries requirements in wording ("always ISO 8601 dates", "handle emails with several events", "never call tool X before Y"); write them down as explicit, testable checks so a model swap can't silently drop them.
- "Re-tweak prompts until smoke tests pass" is the wrong interview answer: it repeats the process that caused the problem.

## Links

- [AI Agent Engineering Interview #69 - The "Better Model" Upgrade Trap](https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-69) — The post itself; the free part covers the question, the model-specific prompt evidence and the first insider term, and the three parts of the "real source code" and the full workflow are behind the paywall. (not read: paywall)

## Worth learning next

- Automatic prompt optimisation against an eval set (DSPy, OPRO-style search) so model upgrades become a re-run.
- Turning implicit prompt rules into assertion-based evals in CI for an agent you own.

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-69
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a26a03d206de381)
