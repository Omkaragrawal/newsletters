---
title: "RAG vs. MeMo RAG, clearly explained!"
source: "Daily Dose of Data Science"
date: 2026-11-30
topic: ai-engineering
tags: [rag, llm-routing, prompt-caching, cost-optimization]
link: "https://blog.dailydoseofds.com/p/rag-vs-memo-rag-clearly-explained"
gmail_thread: "1a22965534209efb"
---

## Summary

Two pieces. First, MeMo (Memory as a Model) addresses RAG's weakness on multi-hop questions by training a small memory model on LLM-generated question-answer pairs (including cross-document ones), which a frozen main LLM then queries with sub-questions. Second, an explanation of why naive LLM routing to a cheaper model often fails to cut costs: switching models mid-task throws away the provider's prompt cache.

## Key takeaways

- Plain RAG retrieves chunks by similarity, so the "bridging" fact that links two documents is often never retrieved.
- MeMo learns cross-document links at training time; the main LLM only sees short answers, so irrelevant documents hurt less, and it works with closed models because the models exchange only text.
- MeMo costs real compute and needs retraining for new data: use it for stable, densely linked knowledge and keep fresh data in retrieval.
- Cached input tokens cost roughly 90% less, and the cache is per model; a cache-hot expensive model can be cheaper than a cache-cold cheap one.
- Route once per task, then pin the chosen model to the session ID ("model affinity"); reset when the task changes.
- A production router stack: guardrail filter, tiny router model, cost-based selection policy with fallback, then model affinity.

## Links

- [MeMo: Memory as a Model](https://arxiv.org/abs/2605.15156) — Paper describing a modular framework that stores new knowledge in a separate memory model while the main LLM's weights stay unchanged; the authors report strong results on BrowseComp-Plus, NarrativeQA and MuSiQue.
- [Plano](https://github.com/katanemo/plano) — Apache-2.0 AI-native proxy and data plane for agentic apps, built on Envoy, that handles LLM routing, agent orchestration, tracing and safety filters between agent code and model providers; the repo describes a compact routing model of around 4B parameters, while the newsletter names the 1.5B Arch-Router.

## Packages and tools

- [Plano](https://github.com/katanemo/plano) — Open-source proxy between agents and model providers with guardrails, a small router model, cost-based selection with fallback and session-pinned model affinity, all set in one YAML file · area: ai-llm
- [Arch-Router](https://huggingface.co/katanemo/Arch-Router-1.5B) — 1.5B routing model trained on human preference data, used by Plano to match prompts to models · area: ai-llm
- [Hermes Agent](https://github.com/NousResearch/hermes-agent) — Open-source agent from Nous Research that the authors put behind Plano, reporting about 2x lower usage · area: ai-llm

## Worth learning next

- Prompt caching mechanics and pricing for the LLM APIs you use, and how to structure prompts so prefixes stay stable.
- Building an LLM gateway/proxy in Node.js with per-request cost logging and session-pinned routing.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/rag-vs-memo-rag-clearly-explained
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a22965534209efb)
