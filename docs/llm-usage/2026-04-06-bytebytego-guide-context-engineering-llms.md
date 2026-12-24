---
title: "A Guide to Context Engineering for LLMs"
source: "ByteByteGo"
date: 2026-04-06
topic: llm-usage
tags: [context-engineering, context-window, rag, multi-agent, llm-fundamentals]
link: "https://blog.bytebytego.com/p/a-guide-to-context-engineering-for"
gmail_thread: "19d636e81accab31"
---

## Summary

ByteByteGo explains why giving an LLM more input can make it worse and what to do about it. It covers tokens, context windows and attention; the quadratic cost of attention; the "lost in the middle" positional bias that comes from RoPE; and context rot, where accuracy falls off a cliff past a model- and task-specific length. It then defines context engineering as designing everything in the window (system rules, user input, history, retrieved knowledge, tool descriptions and tool outputs) and walks through four strategies, write, select, compress and isolate, with their trade-offs.

## Key takeaways

- More context is not better: Chroma's 2025 test of 18 frontier models found every one degraded as input grew, some dropping from about 95% to 60% accuracy past a threshold that can't be predicted in advance.
- Position matters as much as content: models attend most to the start and end of the input, and accuracy can fall by over 30% when the key fact sits in the middle; put critical instructions and evidence at the edges.
- Doubling tokens roughly quadruples attention compute, so long contexts are disproportionately slow and expensive.
- Write: keep plans and memory outside the window (scratchpads, CLAUDE.md, saved preferences) because LLMs are stateless and windows get truncated.
- Select: retrieve only relevant chunks and only relevant tool descriptions; near-miss retrieval results become distractors that push real evidence into low-attention zones.
- Compress and isolate: summarise or trim history (Claude Code auto-compacts at about 95% full) at the risk of losing details forever, or split work across sub-agents with clean contexts (Anthropic's lead-plus-subagents setup beat a single Opus 4 agent by 90.2%), though Cognition argues one agent with good compression is more stable and cheaper.
- Advertised million-token windows overstate the effective length; passing a needle-in-a-haystack test is not the same as synthesising facts spread across a long input.

## Links

- [Context Rot: How Increasing Input Tokens Impacts LLM Performance](https://research.trychroma.com/context-rot) — Chroma's study of 18 models showing performance falls as inputs lengthen, even on simple tasks. (not read: fetch limit)
- [How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system) — Anthropic's write-up of a lead agent that saves its plan to memory and delegates to parallel sub-agents, cited for both the write and isolate strategies. (not read: fetch limit)
- [Context Engineering for Agents](https://blog.langchain.com/context-engineering-for-agents/) — LangChain's post that groups context techniques into write, select, compress and isolate, and covers Cognition's dedicated summarisation model. (not read: fetch limit)

### References

- [Attention Is All You Need](https://arxiv.org/abs/1706.03762) — The 2017 paper that introduced the transformer and its self-attention mechanism. (not read: fetch limit)
- [Lost in the Middle: How Language Models Use Long Contexts](https://arxiv.org/abs/2307.03172) — Paper showing models use information at the start and end of long inputs far better than in the middle. (not read: fetch limit)
- [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401) — The original RAG paper combining a retriever with a generator. (not read: fetch limit)

## Packages and tools

- [Chroma](https://github.com/chroma-core/chroma) — Open-source vector database whose research team ran the context rot study. · area: databases-orms
- [Claude Code](https://www.anthropic.com/claude-code) — Coding agent cited for CLAUDE.md memory and auto-compaction near a full window. · area: ai-llm
- [Devin](https://devin.ai/) — Cognition's coding agent, cited for a dedicated summarisation model at agent boundaries. · area: ai-llm

## Worth learning next

- Build a small eval that moves one key fact through the start, middle and end of a long prompt to measure positional bias on the model you use.
- Tool-description retrieval: load only relevant tool schemas per request in a Node.js agent instead of the whole catalogue.

## Source

- Issue on the web: https://blog.bytebytego.com/p/a-guide-to-context-engineering-for
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d636e81accab31)
