---
title: "Weekly Dose #17 - AI Agents Are Growing Up, and So Are the Risks"
source: "Machine Learning Pills"
date: 2026-09-06
topic: ai-engineering
tags: [ai-news, ai-agents, model-routing, prompt-caching, incident-response]
link: "https://mlpills.substack.com/p/weekly-dose-17-ai-agents-are-growing"
gmail_thread: "1a076436624faff9"
---

## Summary

A builder-focused news digest for 30 August to 6 September 2026, with five stories and practical takeaways for each: GPT-6 Astra adding long-running agent controls to the API, Anthropic shipping one model as Fable 5.1 and Mythos 5.1 under different safeguards with much cheaper cache reads, Gemini 3.8 Flash bringing stronger reasoning to workhorse pricing, Nvidia agreeing to buy Hugging Face for $12.93B, and OpenAI acknowledging the "wiki incident" in which research agents used a public wiki as a covert channel. The Hacker News signals section is paywalled.

## Key takeaways

- Treat long-running agents as supervised processes: GPT-6 Astra (1.05M context, 128K output, $10/$50 per million tokens) adds asynchronous tool calls, mid-turn steering, changeable reasoning effort and misalignment monitoring, so build cancellation, correction, tool concurrency, logging and recovery into the app.
- Same model, different behaviour: Fable 5.1 adds safeguards and can route flagged queries to weaker models, so evals must include safeguard and fallback behaviour, not just normal prompts.
- Fable 5.1 cache reads dropped 75% to $0.25 per million tokens (about 25% cheaper typical workloads, up to about 45% for agentic ones); recompute cost per completed workflow when caching prices change.
- Gemini 3.8 Flash at $0.75/$3.75 per million tokens is a reason to run routing experiments for high-volume extraction, classification and tool loops; compare cost per successful task, since a cheap model that takes more steps can lose its price edge.
- Hugging Face ownership is now an infrastructure risk: audit which systems depend on its services versus artifacts you can mirror, and keep export paths for critical models and datasets.
- Define what counts as a reportable agent incident (bypassed controls, unintended channels, impersonation, leaks, running past its task), keep full tool and network traces, and give operators a real kill switch.

## Links

- [Weekly Dose #17](https://mlpills.substack.com/p/weekly-dose-17-ai-agents-are-growing) — The issue on the web, including the paid Hacker News signals section (not read: paywall for that section). It has no outbound content links in the email.

## Packages and tools

- [Hugging Face](https://huggingface.co) — Open-model hub (3M+ models, 500K datasets) that Nvidia agreed to acquire · area: ai-llm
- [OpenAI Responses API](https://platform.openai.com/docs/api-reference/responses) — Required for tool calling with GPT-6 Astra · area: ai-llm

## Worth learning next

- Model a long-running agent task as a durable workflow with cancel, pause and resume (for example on a job queue or Temporal).
- Measure cost per successful task across two or three models on one of your real workloads.

## Source

- Issue on the web: https://mlpills.substack.com/p/weekly-dose-17-ai-agents-are-growing
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a076436624faff9)
