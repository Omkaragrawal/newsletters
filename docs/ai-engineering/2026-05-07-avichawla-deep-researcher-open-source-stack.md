---
title: "Build a Deep Researcher That Beats OpenAI, Gemini, and Perplexity"
source: "Daily Dose of Data Science"
date: 2026-05-07
topic: ai-engineering
tags: [deep-research, rag, multi-agent, hybrid-search, self-hosting]
link: "https://blog.dailydoseofds.com/p/build-a-deep-researcher-that-beats"
gmail_thread: "19dff25da04cf429"
---

## Summary

A walkthrough of a fully self-hosted deep-research stack: Onyx for retrieval and deep research, CrewAI for orchestrating separate research, analysis and writing crews, and Mistral's Voxtral for voice input and narrated reports. It explains why one-pass "search then write" tools fail on multi-hop questions, how Onyx's clarify, plan and iterate loop and six-stage retrieval pipeline work, and why each stage should get only the clean output of the previous one.

## Key takeaways

- Keep stages isolated: one crew with three sequential tasks sharing a growing context "deep fries" facts (reinterpreted twice, contradictions smoothed over); a CrewAI Flow with three separate crews passes only clean output forward.
- Onyx's loop: up to 5 clarifying questions for vague queries, a planner with no tool access that emits up to 6 directions, then up to 8 orchestrator cycles each dispatching up to 3 parallel agents, with a mandatory reflection step (covered, gaps, new directions, worth continuing?) between dispatches.
- The orchestrator never searches and research agents never see the full plan, which forces self-contained task briefs and stops context leaking across stages.
- Retrieval pipeline: parallel query variants, hybrid vector plus BM25 search merged by Reciprocal Rank Fusion, an LLM selection step that drops irrelevant chunks (where hallucinations usually enter), per-document context expansion, prompt building with citations, then grounded synthesis.
- Self-hosting matters for regulated or IP-sensitive work: queries reveal what you're working on, and indexing on your own infrastructure keeps per-document permissions synced from the source.

## Links

- [Onyx](https://github.com/onyx-dot-app/onyx) — Open-source, self-hostable AI platform with RAG, web search, deep research and 40+ connectors; the retrieval layer of the stack (not read: fetch limit).
- [Onyx takes first place in DeepResearch Bench](https://onyx.app/blog/building-the-best-deep-research) — Onyx's own write-up on its deep research design and benchmark result; found by search (not read: fetch limit).
- [CrewAI](https://github.com/crewAIInc/crewAI) — Multi-agent framework whose Flows, Skills (SKILL.md) and `mcps` field wire the crews and the Onyx MCP server (not read: fetch limit).
- [Voxtral](https://mistral.ai/news/voxtral) — Mistral's audio model family for transcription and speech generation, used for voice queries and report narration (not read: fetch limit).
- [exe.dev](https://exe.dev) — Sponsor: persistent VMs reachable over HTTPS for long-running agents (not read: fetch limit).

## Packages and tools

- [Onyx](https://github.com/onyx-dot-app/onyx) — Self-hostable AI chat and deep research platform with hybrid search and permission-aware connectors · area: ai-llm
- [CrewAI](https://github.com/crewAIInc/crewAI) — Python multi-agent orchestration with Flows, Skills and native MCP attachment · area: ai-llm
- [Voxtral](https://mistral.ai/news/voxtral) — Mistral speech understanding and generation models · area: ai-llm
- [exe.dev](https://exe.dev) — Persistent SSH-launched VMs with instant HTTPS endpoints and shareable services · area: devops-infra

## Worth learning next

- Reciprocal Rank Fusion and hybrid BM25 plus vector search, and how to add it to a Postgres-based RAG backend.
- Permission-aware retrieval: syncing source ACLs into the index so each user only retrieves what they may see.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/build-a-deep-researcher-that-beats
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19dff25da04cf429)
