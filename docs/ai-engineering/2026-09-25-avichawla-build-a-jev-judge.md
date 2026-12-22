---
title: "Build a Jev Judge"
source: "Daily Dose of Data Science"
date: 2026-09-25
topic: ai-engineering
tags: [llm-as-judge, agent-evals, evals, structured-output, observability]
link: "https://blog.dailydoseofds.com/p/build-a-jev-judge"
gmail_thread: "1a0d52df2235c5d5"
---

## Summary

A tutorial on evaluating a refund-support agent with TypeSafe's Jev, a model that answers predefined typed questions (yes/no "Noul", ordered "Score", "Choice") about a given state instead of generating free text. The agent's request, policy, tool calls and final answer form the state; Jev answers rubric questions such as "are completed-action claims backed by successful tool results?" in one request, and the open-source Opik platform stores datasets, experiments and per-trace scores through a custom metric. The opening sponsor section also describes a free DeepLearning.AI course on making coding agents adapt from their own execution traces.

## Key takeaways

- Split responsibilities: plain code checks exact conditions (did `issue_refund` succeed?), a bounded semantic judge checks claims (does the answer say a refund happened?), humans review the uncertain middle, and an observability tool keeps the evidence.
- A judge is not an evaluation system: you still need datasets, traces, rubrics, versioned experiments and a way to inspect disagreements, whichever judge you use.
- Put the evidence in the state, never the expected verdict, and give every question full instructions; question IDs are not seen by the model.
- Read outputs correctly: a yes/no probability of 0.98 is confidence in the proposition, a mid value is uncertainty; a Score is a probability-weighted rating, with confidence reported separately.
- Fail closed: auth errors are not retried, invalid or missing evaluations must surface as failures, never as passing scores.
- Use frozen traces when comparing judges so only one variable changes; route clear passes, clear failures and uncertain cases three ways, with thresholds validated on your own labelled data.
- For adaptive agents, raw traces are noisy; extract reviewed reusable skills, build a code knowledge graph from imports, calls and co-edits, and fine-tune only for failures that persist with the right context.

## Links

- [Build a Jev Judge](https://blog.dailydoseofds.com/p/build-a-jev-judge) — The post itself; its links to the accompanying code, Jev's Noul/Score/confidence docs and Opik's custom metric and evaluate API docs were tracking redirects that could not be resolved.

## Packages and tools

- [Opik](https://github.com/comet-ml/opik) — Open-source LLM evaluation and tracing platform; used here for datasets, experiments and custom multi-score metrics. · area: ai-llm

## Worth learning next

- Designing deterministic checks plus LLM-judge checks for tool-calling agents, and wiring them into CI.
- Calibrating judge thresholds against a small human-labelled trace set.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/build-a-jev-judge
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0d52df2235c5d5)
