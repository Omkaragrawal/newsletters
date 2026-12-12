---
title: "Agent Framework vs. Agent Harness, clearly explained!"
source: "Daily Dose of Data Science"
date: 2026-11-04
topic: ai-engineering
tags: [agent-harness, langgraph, llm-routing, prompt-caching, kv-cache]
link: "https://blog.dailydoseofds.com/p/agent-framework-vs-agent-harness"
gmail_thread: "1a1a357c45852918"
---

## Summary

Distinguishes an agent framework (components for models, tools, state and orchestration that you assemble, e.g. LangGraph) from an agent harness (a packaged agent loop with an environment and conventions such as file access, command execution, context management and subagents, e.g. Deep Agents). The choice depends on how much control the task needs: deterministic, rule-bound flows suit explicit orchestration, while open-ended investigation suits a harness. The issue also covers why naive LLM routing can cost more than it saves and a new sparse attention method for very long contexts.

## Key takeaways

- Let a model suggest actions while application code enforces deterministic checks wherever money moves or records change.
- Many apps need both layers: an outer workflow enforces authorization and records outcomes, while a harness-run agent investigates inside one step and returns evidence.
- For long tasks, keep progress inspectable outside the conversation: commits, test results and task files, not one narrative summary.
- Evaluate harnesses by interrupting a task and resuming it: does the agent repeat work, miss a failure, or claim success without verification?
- LLM routing pitfalls: classification latency, stale rules, and switching models mid-session, which destroys prefix-cache savings; pin sessions to a model.
- Latent Sparse Attention clusters keys by meaning (FAISS-like) so selecting keys is cheaper: about 23x faster per-layer prefill at 10M tokens, but roughly break-even below ~512k tokens and no KV cache savings.

## Links

- [Latent Sparse Attention: Towards Subquadratic Ultra-Long Context Attention](https://arxiv.org/abs/2610.42147) — The LSA paper. It clusters keys hierarchically in a learned latent space so each query scores cluster centroids instead of every key; at 10M tokens on GLM-5.3-Flash its distilled variant runs one attention layer 22.7x faster in prefill and 4.6x faster in decode than the model's own sparse attention at similar accuracy.
- [KV cache engineering for LLM serving](https://www.dailydoseofds.com/p/kv-cache-engineering-for-llm-serving/) — Linked for the storage side that LSA leaves unchanged. It sorts twelve KV-cache techniques by what they reduce, from GQA, MLA and hybrid architectures to quantization, eviction, paging, prefix reuse and offloading.

## Packages and tools

- [Plano](https://github.com/katanemo/plano) — Proxy for agentic apps covered in the sponsored routing video for intent resolution. · area: ai-llm
- [Arch-Router](https://huggingface.co/katanemo/Arch-Router-1.5B) — Small routing model that maps requests to models by intent, also covered in the video. · area: ai-llm
- [DigitalOcean Inference Router](https://www.digitalocean.com) — DigitalOcean's managed LLM router with session pinning (sponsored). · area: ai-llm
- [LangGraph](https://github.com/langchain-ai/langgraph) — Agent framework with deterministic steps, model-driven decisions, persistence and human intervention. · area: ai-llm
- [LangChain](https://github.com/langchain-ai/langchain) — Framework of model, tool and middleware components that Deep Agents builds on. · area: ai-llm
- [Deep Agents](https://github.com/langchain-ai/deepagents) — Harness on LangChain and LangGraph that adds filesystem tools, context offloading and subagents around the tool loop. · area: ai-llm
- [LangSmith](https://smith.langchain.com) — LangChain's tracing and evaluation platform, named in the durable-agents course part. · area: observability
- [FlashAttention](https://github.com/Dao-AILab/flash-attention) — Exact attention kernel LSA runs unchanged over the selected keys. · area: ai-llm
- [FAISS](https://github.com/facebookresearch/faiss) — Vector search library whose cluster-based design LSA's kernel draws on. · area: ai-llm

## Worth learning next

- Build a small LangGraph workflow in which one node delegates to a tool-using agent and validates its output.
- Prompt/prefix caching economics with the Claude or OpenAI APIs when routing between models.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/agent-framework-vs-agent-harness
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1a357c45852918)
