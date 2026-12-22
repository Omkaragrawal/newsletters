---
title: "2026 Must-Reads: Agents and Context Engineering Still Dominate"
source: "Towards Data Science"
date: 2026-12-17
topic: llm-usage
tags: [claude-code, context-engineering, agents, year-in-review, digest]
link: ""
gmail_thread: "1a2844fa4c9614d6"
---

## Summary

The Variable's annual recap of Towards Data Science's most-read articles of 2026, grouped around Claude Code, context and memory management, and agent architecture plus career topics. The top article showed how to run Claude Code for free with Ollama models; other favourites covered making Claude Code verify its own work, spec-driven development, token saving, Claude Skills and subagents, and when to go multi-agent. The newsletter pauses for a week and returns on December 31.

## Key takeaways

- Let the coding agent check its own work (tests, type checks, screenshots) and you get stronger first attempts and longer unattended runs; this is the most repeated practical lesson of the year's top reads.
- Write specs first: a spec file keeps context across sessions and keeps the architecture in your hands while agents write the code.
- Context bloat is the cost driver: lazy-loaded skills and subagents, caching, routing and compaction keep what the model sees small and cheap.
- Agents don't search like people: they fire bursts of parallel reworded queries, so measure cost per successful retrieval rather than per-query speed, and hybrid keyword plus vector search keeps that cost down.
- Contextual retrieval (adding chunk context before embedding) fixes much of plain RAG's lost-context problem; production systems need a context layer for memory, compression, re-ranking and token budgets.

## Links

### Claude Code

- [How to Run Claude Code for Free with Local and Cloud Models from Ollama](https://towardsdatascience.com/run-claude-code-for-free-with-local-and-cloud-models-from-ollama/) — 2026's most-read TDS article: step-by-step setup pairing Claude Code with Ollama models, then using it on a Python script and a kanban app. (not read: from issue text)
- [How to Make Claude Code Validate Its Own Work](https://towardsdatascience.com/how-to-make-claude-code-validate-its-own-work/) — Argues for giving the agent ways to verify its output, for better first attempts and longer autonomous runs. (not read: from issue text)
- [From Vibe Coding to Spec-Driven Development](https://towardsdatascience.com/from-vibe-coding-to-spec-driven-development/) — Idea to working fitness app in 4.5 hours with agents, using specs to preserve context and control architecture. (not read: from issue text)
- [One Question, Many Searches: The Economics of Agentic Retrieval](https://thenewstack.io/ai-agent-search-economics/) — The New Stack on why agent retrieval costs differ: parallel query bursts, cost per successful retrieval, three cost drivers and hybrid search. (not read: from issue text)

### Context and memory

- [The Infrastructure Behind Making Local LLM Agents Actually Useful](https://towardsdatascience.com/the-infrastructure-behind-making-local-llm-agents-actually-useful/) — Lessons from a scientific agent on local open-weight models with vLLM and long-context infrastructure. (not read: from issue text)
- [RAG Isn't Enough — I Built the Missing Context Layer That Makes LLM Systems Work](https://towardsdatascience.com/rag-isnt-enough-i-built-the-missing-context-layer-that-makes-llm-systems-work/) — A layer between retrieval and prompting that manages memory, compression, re-ranking and token budgets. (not read: from issue text)
- [Agentic AI: How to Save on Tokens](https://towardsdatascience.com/agentic-ai-how-to-save-on-tokens/) — Caching, lazy-loading, routing, compaction and other token-cost tactics. (not read: from issue text)
- [Claude Skills and Subagents: Escaping the Prompt Engineering Hamster Wheel](https://towardsdatascience.com/claude-skills-and-subagents-escaping-the-prompt-engineering-hamster-wheel/) — Reusable, lazy-loaded instructions as a fix for context bloat in AI-assisted development. (not read: from issue text)
- [Understanding Context and Contextual Retrieval in RAG](https://towardsdatascience.com/understanding-context-and-contextual-retrieval-in-rag/) — Why traditional RAG loses context and how contextual retrieval improves accuracy. (not read: from issue text)

### More 2026 highlights

- [How to Build a Production-Ready Claude Code Skill](https://towardsdatascience.com/how-to-build-a-production-ready-claude-code-skill/) — Lessons from building and distributing a first Skill. (not read: from issue text)
- [The Ultimate Beginners' Guide to Building an AI Agent in Python](https://towardsdatascience.com/the-ultimate-beginners-guide-to-building-an-ai-agent-in-python/) — A step-by-step beginner agent tutorial. (not read: from issue text)
- [The Must-Know Topics for an LLM Engineer](https://towardsdatascience.com/the-must-know-topics-for-an-llm-engineer/) — From tokenisation to evaluation: how modern LLMs work in practice. (not read: from issue text)
- [Why AI Engineers Are Moving Beyond LangChain to Native Agent Architectures](https://towardsdatascience.com/why-ai-engineers-are-moving-beyond-langchain-to-native-agent-architectures/) — Frameworks sped up the first wave of LLM apps; production calls for leaner native architectures. (not read: from issue text)
- [Single Agent vs Multi-Agent: When to Build a Multi-Agent System](https://towardsdatascience.com/single-agent-vs-multi-agent-when-to-build-a-multi-agent-system/) — ReAct workflows and when to scale from one agent to many. (not read: from issue text)
- [Building an AI Agent to Detect and Handle Anomalies in Time-Series Data](https://towardsdatascience.com/building-an-ai-agent-to-detect-and-handle-anomalies-in-time-series-data/) — Statistical detection combined with agentic decision-making. (not read: from issue text)
- [2025 Must-Reads: Agents, Python, LLMs and More](https://towardsdatascience.com/2025-must-reads-agents-python-llms-and-more/) — Last year's recap, which called 2025 the year of the agent. (not read: from issue text)

## Packages and tools

- [Claude Code](https://www.anthropic.com/claude-code) — Anthropic's terminal coding agent, the most-covered tool in TDS's 2026 top articles. · area: ai-llm
- [Ollama](https://ollama.com/) — Runs local (and cloud) models; can back Claude Code for free use. · area: ai-llm
- [vLLM](https://github.com/vllm-project/vllm) — High-throughput LLM inference server used for local agent infrastructure. · area: ai-llm
- [LangChain](https://www.langchain.com/) — LLM app framework that some teams are moving away from in favour of native agent code. · area: ai-llm

## Worth learning next

- Spec-driven development with a coding agent on a Node.js service: spec file, pass/fail checks in the prompt, and self-verification.
- Contextual retrieval and hybrid (BM25 plus vector) search for a RAG feature, measured by cost per successful retrieval.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2844fa4c9614d6)
