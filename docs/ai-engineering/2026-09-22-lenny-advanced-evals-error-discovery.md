---
title: "Advanced evals: How to find (and fix) hidden AI failures in your product"
source: "Lenny's Newsletter"
date: 2026-09-22
topic: ai-engineering
tags: [llm-evals, error-analysis, tracing, synthetic-data, coding-agents]
link: "https://www.lennysnewsletter.com/p/advanced-evals-how-to-find-and-fix"
gmail_thread: "1a0c9299d1a1c603"
---

## Summary

Hamel Husain and Shreya Shankar's sequel to their earlier evals guide argues that most teams skip error discovery and jump straight to writing metrics, so they measure the wrong things. Drawing on work with 50+ AI companies, they show a three-step process run with a coding agent and their open-source evals skills plugin: collect traces, review and annotate them in an agent-built review app, then cluster annotations into prioritised failure modes. Free preview only: the email is cut off at step 3. Course and subscription promos are left out.

## Key takeaways

- Error discovery is the eval version of product discovery: if you only have time for one part of evals, do this, because metrics written too early bake in wrong assumptions.
- Agents alone miss failures that depend on your product's definition of good: a leasing assistant that politely accepted "out of my budget" instead of offering cheaper units looked like a success to agents. Reviewing data changes your criteria ("criteria drift").
- On 100 production traces, agents caught failures visible inside a trace (answers contradicted by tool output) but missed ones needing product context (Markdown in SMS, missed human hand-offs) and flagged some good answers as failures.
- A trace should hold the user input, system prompt, every tool call and result, retrieved context, intermediate model calls and final output; log one JSON object per session (for example to traces/traces.jsonl) alongside any tracing vendor.
- For synthetic queries, define a few dimensions (task, persona, clear/ambiguous/out-of-scope), combine them into scenarios and make one model call per scenario with a structured output; one-shot generation gives less diverse data.
- Review at least 10 traces yourself before letting the agent suggest errors (to avoid automation bias), aim for about 100, write specific notes from the user's point of view, skip root-cause analysis and annotate only the first upstream error.
- The review UI should show output as the user sees it (an email as an email) and expose filterable metadata such as channel.

## Links

- [evals-skills plugin](https://github.com/ai-evals-course/evals-skills) — The authors' coding-agent skills (`evals-start`, `error-discovery`) that build a custom review app, sample diverse traces and propose annotations (not read: from issue text).
- Building eval systems that improve your AI product (prior post), the criteria drift paper, the 100-trace study and active learning references — background the post links to (not read: from issue text; only redirect links in the email).
- Eval case studies from Shopify, Cursor, Ramp, Harvey and others — e.g. Ramp raised receipt-collection accuracy from 35% to 83% and Cursor cut routing costs 41% using evals (not read: from issue text).

## Packages and tools

- [evals-skills](https://github.com/ai-evals-course/evals-skills) — Agent skills for error discovery and eval workflows, installed with `npx skills add` · area: ai-llm
- [LangSmith](https://www.langchain.com/langsmith) — Tracing vendor named as a place traces may already go · area: observability
- [Arize Phoenix](https://phoenix.arize.com/) — Open-source LLM tracing and eval tool named as a trace sink · area: observability
- [Langfuse](https://langfuse.com/) — Open-source LLM observability platform named as a trace sink · area: observability

## Worth learning next

- Instrument one LLM feature to write full per-session traces and review 100 of them before writing any metric.
- Build a dimension-based synthetic query generator for a pre-launch feature.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/advanced-evals-how-to-find-and-fix
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0c9299d1a1c603)
