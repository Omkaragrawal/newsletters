---
title: "213 AI engineering concepts you must know in 2027"
source: "AI Engineering Insider"
date: 2026-12-24
topic: ai-engineering
tags: [interview-prep, rag, ai-agents, llm-inference, kv-cache]
link: "https://aiengineeringinsider.substack.com/p/213-ai-engineering-concepts-you-must"
gmail_thread: "1a2a580823e6183d"
---

## Summary

A self-test glossary: 213 AI engineering concepts across 13 topics, each with a one-line explanation, meant to be read with the explanation covered so you can check whether you can explain each one out loud (what it is, when to use it, how it fails). The free part of the email covers the first four topics (Generative AI, LLMs, RAG and AI agents, 77 concepts); the remaining nine topics and a visual PDF guide are for paid subscribers. Partial note: only the free part was in the email.

## Key takeaways

- The test of knowing a concept is explaining it aloud, including when you'd use it and how it fails; any term you stall on is your next study topic. Recognising a word (for example "KV cache") is not the same as knowing it.
- The RAG pipeline splits into offline (load, chunk, index) and online (search, re-rank, answer) halves, and RAG should be evaluated with retrieval and answer scored separately.
- Hybrid search joins BM25 keyword search with vector search, and reciprocal rank fusion merges the result lists by rank position, not raw score, because scores from different searches aren't comparable.
- Contextual retrieval adds a short note about the source document to each chunk before indexing; re-ranking reads question and chunk together; late interaction (ColBERT) keeps one vector per token.
- Agent costs grow because every step resends the history; stop conditions (limits on steps, time, money and repeated calls), tool search (load tool definitions only when needed) and programmatic tool calling (one script calls many tools) are the main levers.
- Context window space is shared by input, reasoning and output, and models use facts at the start and end of long inputs better than the middle ("lost in the middle").
- KV cache stores keys and values so each new token computes only its own row; LoRA freezes the model and trains two small matrices per layer; constrained decoding blocks tokens that would break a grammar or schema.
- Benchmarks are for shortlisting models only, not final picks.

## Links

- [213 AI engineering concepts you must know in 2027](https://aiengineeringinsider.substack.com/p/213-ai-engineering-concepts-you-must) — The post itself; the email has no other content links, and the full 13-topic list and PDF guide are paywalled. (not read: from issue text)

## Packages and tools

- [LangGraph](https://github.com/langchain-ai/langgraph) — Agent framework named as one option for supplying agent loops and state. · area: ai-llm
- [CrewAI](https://github.com/crewAIInc/crewAI) — Multi-agent framework named alongside LangGraph. · area: ai-llm
- [ColBERT](https://github.com/stanford-futuredata/ColBERT) — Late-interaction retrieval model that keeps one vector per token. · area: ai-llm

## Worth learning next

- Go through the 77 free concepts with the explanation covered and list the ones you can't explain; turn those into a study list.
- Implement hybrid search with reciprocal rank fusion over Postgres full-text search and a vector index, and compare it with vector-only retrieval.
- Agent cost control: add step, time and spend limits plus repeated-call detection to an agent loop.

## Source

- Issue on the web: https://aiengineeringinsider.substack.com/p/213-ai-engineering-concepts-you-must
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2a580823e6183d)
