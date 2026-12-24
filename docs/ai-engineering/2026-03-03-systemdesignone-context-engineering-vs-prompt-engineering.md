---
title: "Context Engineering vs Prompt Engineering"
source: "System Design Newsletter"
date: 2026-03-03
topic: ai-engineering
tags: [context-engineering, prompt-engineering, ai-agents, rag, agent-memory]
link: "https://newsletter.systemdesign.one/p/context-engineering-vs-prompt-engineering"
gmail_thread: "19cb30c4beaa6490"
---

## Summary

Guest post by Priyanka Vergadia ("Cloud Girl") on moving from prompt engineering, which tunes a static script (roles, few-shot examples, chain of thought, constraints), to context engineering, which programmatically assembles everything the model sees at inference time. A travel-agent example that books a hotel in Paris, Kentucky instead of Paris, France shows that missing information is an architecture problem no prompt wording can fix. The fix is an orchestrator loop built on four pillars (memory, retrieval, workflow state and tools), a priority order for what to drop when the context budget is exceeded, and an honest look at the cost, latency and complexity trade-offs.

## Key takeaways

- Change the flow from `User input -> LLM` to `User input -> [memory + RAG + state + tools] -> assembled context -> LLM`; the "runtime prompt" is generated per request with labelled sections for instructions, state, user profile, retrieved policy, tool outputs and the user's message.
- Memory: keep a short rolling window of recent turns, and store long-term facts ("user is London-based", "prefers aisle seats") as extracted, semantically retrievable items instead of replaying whole conversation histories, which inflates cost and time to first token.
- Retrieval: combine BM25 keyword search (exact IDs like "policy 998") with vector search (concepts like "hotel spending rules") and pass only the top relevant chunks.
- Inject explicit workflow state (phase, status, constraints met and pending) so the agent can't jump ahead, for example booking before the user approves the price.
- Treat tools as the model's hands with JSON function schemas, and handle failures: retry timeouts with exponential backoff, adjust parameters or ask the user on errors, and verify or flag ambiguous results.
- When the context exceeds the budget, drop in reverse priority: system instructions always stay, then current state, latest tool outputs, retrieved policies, user memory, older conversation history (summarise it) and finally few-shot examples. Losing an example changes formatting; losing a policy or the state causes wrong actions.
- Context costs money and latency: a 10K-token package sent 100,000 times at $10 per million tokens is $10,000, and bad retrieval is worse than none; start with the minimum viable context and add what failures show is missing.

## Worth learning next

- Build a small orchestrator in Node.js that assembles memory, retrieved documents, a state object and tool results into one prompt, with a token budget and priority-based trimming.
- Hybrid search (BM25 plus embeddings) with Postgres full-text search and pgvector, and how to measure retrieval quality.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/context-engineering-vs-prompt-engineering
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cb30c4beaa6490)
