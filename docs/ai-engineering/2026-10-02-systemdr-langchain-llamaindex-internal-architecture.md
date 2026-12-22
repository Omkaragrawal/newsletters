---
title: "LangChain & LlamaIndex Internal Architecture: How Orchestration Frameworks Work"
source: "System Design Roadmap"
date: 2026-10-02
topic: ai-engineering
tags: [langchain, llamaindex, ai-agents, rag, guardrails]
link: "https://systemdr.systemdrd.com/p/langchain-and-llamaindex-internal"
gmail_thread: "1a0faabf48a66f58"
---

## Summary

A look under the hood of LangChain and LlamaIndex, opened by an incident where a support agent called the same balance tool 41 times before a 60-second timeout. It contrasts static LCEL chains with runtime agent loops, describes LlamaIndex's swappable query pipeline, and shows that the output parser between model text and tool call is the fragile part. Free preview only.

## Key takeaways

- A chain is a fixed DAG built at definition time (LCEL's `|` operator); an agent decides the next node at runtime, one step at a time, via the ReAct loop with a scratchpad. Both AgentExecutor and LlamaIndex's ReActAgent implement nearly the same loop.
- LlamaIndex's QueryEngine splits RAG into a retriever, a chain of node postprocessors (rerank, similarity cut-off, dedupe) and a response synthesizer (`compact` stuffs one prompt, `tree_summarize` recursively summarises), so each stage can be A/B tested.
- The output parser that turns model text into a function call (regex or JSON mode) breaks on trailing commas, stray prose or a misremembered tool name.
- The default on a parse error is often to append "invalid format, try again" and loop silently; without a max-iterations cap and repeated-call detection this produces runaway tool calls.

## Packages and tools

- [LangChain](https://github.com/langchain-ai/langchain) — LLM orchestration framework; LCEL chains and the AgentExecutor loop. · area: ai-llm
- [LlamaIndex](https://github.com/run-llama/llama_index) — Data and RAG framework with QueryEngine pipelines and a ReActAgent. · area: ai-llm

## Worth learning next

- Native tool calling with schema validation instead of text parsing
- Iteration caps and loop detection in agent runtimes

## Source

- Issue on the web: https://systemdr.systemdrd.com/p/langchain-and-llamaindex-internal
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0faabf48a66f58)
