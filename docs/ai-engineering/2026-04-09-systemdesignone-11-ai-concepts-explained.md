---
title: "11 AI Concepts Explained, Simply"
source: "The System Design Newsletter"
date: 2026-04-09
topic: ai-engineering
tags: [llm-basics, context-window, embeddings, evals, agent-loop, latency]
link: "https://newsletter.systemdesign.one/p/ai-concepts"
gmail_thread: "19d71e1e369086d9"
---

## Summary

Guest post by Logan Thorneloe (Google, AI for Software Engineers) that frames AI engineering as ordinary software engineering plus a few AI principles. It walks through Karpathy's Software 1.0/2.0/3.0, LLMs as a non-deterministic database or CPU, context windows, embeddings and vector databases, time to first token, evals with LLM-as-a-judge, ReAct agent loops and tool calling, using backend analogies throughout. The free part stops partway through tool calling; the last concepts are paywalled.

## Key takeaways

- Treat the LLM as your app's CPU: picking a model is like picking a CPU, a trade-off of latency, cost and capability, and you may need several.
- The context window is like RAM: finite, wiped between sessions, and quality drops before the hard limit because models favour the start and end of the window.
- Manage context three ways: subagents (their own window, return a summary), summarise-and-reset, and keep data in external stores until it is needed.
- Tokens are about 3-4 characters; frontier models handle 1M+ tokens, many open models about 256k.
- RAG in four steps: index (embed docs into a vector DB), retrieve (embed the query, find nearest), augment (put hits in context), generate.
- Track LLM latency as TTFT (perceived responsiveness) plus tokens per second (throughput), and stream output to hide latency.
- Evals replace asserts for non-deterministic output: a curated set of inputs and good outputs, scored by an LLM judge on relevance, accuracy and hallucination; rerun them on every model or prompt change.
- ReAct (thought, action, observation, repeat) is the default agent loop; tool calling is what lets the model actually do work.

## Links

- [Karpathy: "The hottest new programming language is English"](https://x.com/karpathy/status/1617979122625712128) — The tweet the post opens with. (not read: failed)
- [Software 2.0](https://karpathy.medium.com/software-2-0-a64152b37c35) — Karpathy's essay on logic learned from data replacing hand-written code, with Tesla Autopilot as the example. (not read: fetch limit)
- [Software 3.0 talk](https://www.youtube.com/watch?v=LCEmiRjPEtQ) — Karpathy's talk on natural language as the new programming interface. (not read: failed)
- [Vibe coding](https://x.com/karpathy/status/1886192184808149383) — The tweet that coined the term for coding by describing what you want. (not read: failed)
- [Why software engineers need to understand ML](https://www.aiforswes.com/p/why-software-engineers-need-to-understand-ml) — The guest author's case that ML basics are now part of a SWE's job. (not read: fetch limit)
- [Temperature in LLMs](https://www.aiforswes.com/p/temperature-in-llms) — How sampling temperature makes the same input give different outputs. (not read: fetch limit)
- [ML engineering metrics](https://www.aiforswes.com/p/mle-metrics) — Why latency and related metrics decide whether an AI system is usable. (not read: fetch limit)
- [Evals (Pragmatic Engineer)](https://newsletter.pragmaticengineer.com/p/evals) — Deep dive on evals as a systematic way to improve AI quality, quoted in the evals section. (not read: fetch limit)
- [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629) — The paper behind the reason-act-observe loop. (not read: fetch limit)

## Packages and tools

- [Cline](https://www.npmjs.com/package/cline) — Coding agent CLI; its Kanban view orchestrates several Claude Code or Codex agents with task dependencies (sponsor) · area: ai-llm

## Worth learning next

- Build a minimal ReAct loop in Node.js with two tools, then add an eval set with an LLM judge.
- Measure TTFT and tokens/sec for your API's LLM calls and stream responses to the client.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/ai-concepts
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d71e1e369086d9)
