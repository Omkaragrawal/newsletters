---
title: "A Memory-efficient Technique to Train Large Models"
source: "Daily Dose of Data Science"
date: 2026-04-04
topic: ml-fundamentals
tags: [checkpointing, gpu-memory, llm-training, pytorch, agent-memory]
link: "https://blog.dailydoseofds.com/p/a-memory-efficient-technique-to-train-242"
gmail_thread: "19d551e4d1da028d"
---

## Summary

The main piece explains activation checkpointing (gradient checkpointing), the memory-saving trick used when training almost every large model. Instead of keeping every layer's activations for backpropagation, the network is split into segments, only the first activation of each segment is stored during the forward pass, and the rest are recomputed when the backward pass needs them. A second piece walks through the types of memory an AI agent needs (short-term vs long-term, and semantic, episodic and procedural long-term memory) and points to Cognee as an open-source graph-based memory engine. The issue opens with MindsDB's open-source Anton agent.

## Key takeaways

- Activation checkpointing trades compute for memory: activation memory drops to roughly sqrt(M) of the original, at the cost of about 15-25% more run time because some activations are computed twice.
- It works because a layer's activations depend only on the previous layer's, and a weight update needs only that layer's activations plus the running gradient from the next layer.
- The freed memory allows a larger batch size, which can win back part of the extra run time.
- In PyTorch, `torch.utils.checkpoint.checkpoint_sequential` splits a sequential model into N segments inside `forward`; training then proceeds as usual.
- LLMs are stateless, so agent memory must be built: short-term memory holds the current session, long-term memory spans sessions and splits into semantic (facts), episodic (past experiences) and procedural (how to do things).
- Long-term memory lets agents adapt to new tasks without retraining model weights.

## Links

- [Anton by MindsDB](https://github.com/mindsdb/anton) — Open-source, self-improving agent that works out the steps for tasks such as reports and data analysis, with a credential vault that keeps secrets away from the model, isolated code execution and multi-layer memory.
- [15 Ways to Optimize Neural Network Training (With Implementation)](https://www.dailydoseofds.com/15-ways-to-optimize-neural-network-training-with-implementation/) — Avi Chawla's article with code for 15 training optimizations; the free part covers DataLoader workers and pinned memory and Bayesian hyperparameter search. (not read: paywall)
- [AI Agents Crash Course, Part 8](https://www.dailydoseofds.com/ai-agents-crash-course-part-8-with-implementation/) — How memory lets CrewAI agents keep context, learn across sessions, track entities and personalise replies (short-term, long-term, entity and user memory). (not read: paywall)
- [AI Agents Crash Course, Part 9](https://www.dailydoseofds.com/ai-agents-crash-course-part-9-with-implementation/) — Formalises CrewAI's five memory types, how to configure them, how vector storage and similarity matching work underneath, and how to reset memory. (not read: paywall)
- [Cognee](https://github.com/topoteretes/cognee) — Open-source memory SDK that turns documents, code and conversations into a self-hosted knowledge graph, with store, recall, forget and improve operations and integrations for MCP clients and coding agents.
- [AI Agents Crash Course, Part 15](https://www.dailydoseofds.com/ai-agents-crash-course-part-15-with-implementation/) — Treats agent memory as a system design problem of cost, latency and context placement, and starts a LangGraph tutorial on state, nodes and edges. (not read: paywall)
- [AI Agents Crash Course, Part 16](https://www.dailydoseofds.com/ai-agents-crash-course-part-16-with-implementation/) — Memory optimisation for LangGraph agents using a SaaS support chatbot, starting from a full-history baseline. (not read: paywall)
- [AI Agents Crash Course, Part 17](https://www.dailydoseofds.com/ai-agents-crash-course-part-17-with-implementation/) — The issue cites it as continuing the practical ways to optimise agent memory in production. (not read: fetch limit)

## Packages and tools

- [Anton](https://github.com/mindsdb/anton) — MindsDB's open-source autonomous BI/data agent with a sandboxed Python scratchpad and cross-session memory · area: ai-llm
- [Cognee](https://github.com/topoteretes/cognee) — Graph-based, self-improving memory engine for AI agents (Extract, Cognify, Load pipeline) · area: ai-llm
- [PyTorch](https://github.com/pytorch/pytorch) — Deep learning framework; `torch.utils.checkpoint` provides activation checkpointing · area: ai-llm

## Worth learning next

- How fine-tuning frameworks expose gradient checkpointing and how it combines with mixed precision and gradient accumulation.
- Designing agent memory stores (vector vs knowledge graph) for an LLM feature in a Node.js backend.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/a-memory-efficient-technique-to-train-242
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d551e4d1da028d)
