---
title: "What Makes an AI Agent Different From ChatGPT?"
source: "The System Design Newsletter"
date: 2026-01-05
topic: ai-engineering
tags: [ai-agents, react-pattern, tool-calling, context-engineering, guardrails, rag]
link: "https://newsletter.systemdesign.one/p/ai-agents-explained"
gmail_thread: "19b8dc3e04efecaa"
---

## Summary

Guest author Sairam Sundaresan walks one example, a flight-booking agent, through every part of an agent: what makes it an agent (autonomy, initiative, and action through tools), how to specify one with the classic PEAS checklist (performance, environment, actuators, sensors), the LLM as a reasoning engine rather than a knowledge store, the context window as working memory, the ReAct loop versus plan-and-execute, tool calling with schema validation, RAG-backed long-term memory, and manager/worker multi-agent setups. It closes with when not to use agents and the three production problems that dominate: latency, cost and reliability.

## Key takeaways

- Treat the LLM as a probabilistic processor, not a database: facts (prices, policies, availability) come from tools and retrieval, and the model decides what to look up and what to do next.
- Enforce agent limits in code (rate limits, allow lists, verification gates before irreversible actions such as charging a card); a rule stated only in the prompt is not a boundary.
- ReAct (reason, act, observe, repeat) adapts to surprises but compounds early mistakes; plan-and-execute is faster and reviewable but rigid; the usual answer is a phased plan with checkpoints and ReAct inside each phase.
- Context collapse is the common failure in long tasks: compress results (47 flights down to the top 3), store full details outside the context, and restate key constraints before the final action.
- Validate every tool call against its schema and return errors the agent can act on, so an invented parameter fails fast instead of looping.
- Split overloaded agents into a manager plus narrow workers with only the tools they need (search can't buy; booking can't search) and explicit hand-off schemas.
- Don't use an agent for stable deterministic workflows, sub-100 ms paths, zero-error-tolerance actions or trivial functions; a script is cheaper and more reliable.
- Production mitigations: stream progress to hide latency, semantic caching with expiry to cut token cost, full reasoning traces, forced source citations for factual claims, and timeouts, budgets and circuit breakers.

## Links

- [Gradient Ascent](https://newsletter.artofsaience.com/) — The guest author's newsletter, which turns AI research into practical, illustrated explanations for practitioners.
- [AI for the Rest of Us](https://www.amazon.com/AI-Rest-Us-Illustrated-Introduction/dp/B0F29THNLT) — The author's illustrated introduction to AI, published by Bloomsbury, teaching AI through stories and drawings. (not read: failed)

## Packages and tools

- [CodeRabbit](https://www.coderabbit.ai/) — AI pull-request reviewer that adds review comments, one-click fixes and custom rules written as AST Grep patterns · area: ai-llm

## Worth learning next

- Build a small ReAct loop in Node.js with two tools and JSON-schema validation (for example with zod), then add a confirmation gate before the side-effecting tool.
- Read up on semantic caching for LLM calls (embedding the query, a similarity threshold, a TTL per data type) and where it fits next to Redis.
- Compare the manager/worker pattern here with workflow engines you already know (Step Functions, Temporal) for multi-step jobs.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/ai-agents-explained
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19b8dc3e04efecaa)
