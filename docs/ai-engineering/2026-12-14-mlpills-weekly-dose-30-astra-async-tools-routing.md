---
title: "Weekly Dose #30 - GPT-6.3 Astra, smarter coding agents and the future of AI workflows"
source: "Machine Learning Pills"
date: 2026-12-14
topic: ai-engineering
tags: [ai-news, model-routing, async-tools, open-weight-models, agent-costs]
link: "https://mlpills.substack.com/p/weekly-dose-30-gpt-63-astra-smarter"
gmail_thread: "1a270d58cdb50013"
---

## Summary

A five-minute news roundup for builders: GPT-6.3 Astra's persistent reasoning, Google's Nano Banana 3 image editing, asynchronous tool execution in Claude's Messages API, GitHub Copilot Fusion routing models per step, and Vercel data showing open-weight models now carry most gateway tokens. The editorial argues that architecture around the model (routing, non-blocking tools, not reprocessing context) often beats upgrading the model.

## Key takeaways

- Before upgrading the model, fix the architecture: route each agent step by complexity, stop blocking on slow tools, and avoid reprocessing the same context.
- Claude's Messages API now supports asynchronous tools: tell the model a tool is still running and deliver the result later, so an agent can keep working while a test suite or slow query runs (GA in the Messages API, beta in Managed Agents).
- Per-step model routing works: GitHub Copilot Fusion picks model, reasoning effort and strategy per step and reportedly tops a coding-agent index at about a third of the cost per task of a max-effort frontier setup.
- Open-weight models went from 7% to 62% of Vercel AI Gateway tokens in about 11 months; the heaviest teams use a median of 21 models, the smallest teams two. Benchmark cheaper models on your most frequent tasks first.
- Persistent reasoning (up to 24h per request) may replace some custom agent orchestration; compare it against your workflows on accuracy, time and cost.

## Links

### HN builder signals

- [Microsoft FreeHand](https://news.ycombinator.com/item?id=50770612) — Discussion of a minimalist coding agent that gives models one Bash tool and control of their own context. (not read: from issue text)
- [Search smuggling: AI rigs its research to prove its point](https://hn.algolia.com/?q=Search+smuggling) — How model-written search queries bias research before sources are even evaluated. (not read: from issue text)
- [What's new in TensorFlow 2.22](https://hn.algolia.com/?q=TensorFlow+2.22) — TensorFlow moving into a maintenance-focused phase. (not read: from issue text)
- [Detecting unreported random number generation in scientific papers](https://hn.algolia.com/?q=Detecting+unreported+random+number+generation) — Statistical reproducibility and spotting questionable research practices. (not read: from issue text)
- [I found re-used images in Alzheimer's papers](https://hn.algolia.com/?q=I+found+re-used+images+in+Alzheimer%27s+papers) — Computational image analysis surfacing problems in published research. (not read: from issue text)

### News

- [OpenAI on GPT-6.3 Astra](https://x.com/OpenAI/status/2131466959531442389) — Flagship model with direct audio input, selective video inspection and beta persistent reasoning. (not read: from issue text)
- [Google DeepMind on Nano Banana 3](https://x.com/GoogleDeepMind/status/2130347348953845824) — Object-level edits, exact colours, editable SVG layers and better font control. (not read: from issue text)
- [Claude async tools announcement](https://x.com/ClaudeDevs/status/2130763926438822031) — Asynchronous tool results in the Messages API. (not read: from issue text)
- [GitHub on Copilot Fusion](https://x.com/github/status/2130447357162541490) — Dynamic per-step model and effort selection, now on all Copilot plans. (not read: from issue text)
- [GitHub Copilot Day event](https://github.com/events/github-copilot-day/2026-12) — Event page linked from the Copilot announcement. (not read: from issue text)
- [Vercel on production AI](https://x.com/vercel/status/2130724192014459174) — Announcement of the report below. (not read: from issue text)
- [The state of production AI in 2026](https://vercel.com/blog/the-state-of-production-ai-in-2026) — Open-weight models rose from 7% of AI Gateway tokens in December 2025 to 62% in November 2026; top-volume teams use a median of 21 models across six labs; the three big US labs' share of spend fell from nine in ten to three in five.

### Earlier MLPills posts

- [DIY #25 - Graph RAG in Python: what's on the menu?](https://mlpills.substack.com/p/diy-25-graph-rag-in-python-whats) — The newsletter's GraphRAG explainer. (not read: from issue text)
- [Extra DIY #25: The Graph RAG companion notebook](https://mlpills.substack.com/p/extra-diy-25-the-graph-rag-companion) — Companion notebook for the GraphRAG post. (not read: from issue text)

## Packages and tools

- [GitHub Copilot](https://github.com/features/copilot) — Coding assistant; Fusion now routes models and effort per step. · area: ai-llm
- [Vercel AI Gateway](https://vercel.com/docs/ai-gateway) — Gateway to many model providers; source of the open-weight usage data. · area: ai-llm
- [TensorFlow](https://www.tensorflow.org/) — ML framework entering a maintenance-focused phase with 2.22. · area: ai-llm

## Worth learning next

- Async tool patterns for agents in Node.js: job IDs, status polling or callbacks, and resuming the model turn when results land.
- A simple per-step router (cheap model for reads and edits, frontier model for planning and hard debugging) with cost tracking.

## Source

- Issue on the web: https://mlpills.substack.com/p/weekly-dose-30-gpt-63-astra-smarter
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a270d58cdb50013)
