---
title: "How Microsoft Ships AI Agents at Enterprise Scale"
source: "ByteByteGo"
date: 2026-07-13
topic: ai-engineering
tags: [agents-in-production, agent-harness, agentic-rag, agent-identity, agent-evals, prompt-injection]
link: "https://blog.bytebytego.com/p/how-microsoft-ships-ai-agents-at"
gmail_thread: "19f5c07cf5ce5b34"
---

## Summary

ByteByteGo interviews Marco Casalaina, VP of Products for Microsoft Core AI, about running agents on Microsoft Foundry (over 80,000 enterprises, plus Microsoft 365 Copilot with more than 20 million users). The main lesson is that the harness matters as much as the model: prototypes fail in production because of stale documents, unexpected user requests, silent model updates, shared service identities, missing guardrails and no observability. The article walks the harness layers (inference, agent runtime, observability and governance, identity, context), then two design ideas: retrieval as an iterative subagent that can say "I don't know", and giving agents their own directory identity plus a surface to act on. It closes with continuous and rubric-based evaluation feeding an optimiser that proposes and promotes improved agent versions.

## Key takeaways

- Treat model upgrades like risky dependency changes, not database minor versions: each model behaves differently, so the harness must be re-tuned and evals re-run before switching (Microsoft's Copilot CLI team did this for a new Claude release).
- Replace one-shot RAG with retrieval as a subagent: plan the query, try a source, judge the result, retry or switch sources, combine results, and return a structured "I don't know" when it fails instead of letting the model guess.
- Apply the same idea to tools: with dozens of tools, let the agent search for the right tool at call time rather than listing all of them in every prompt.
- Give agents their own identity in the existing enterprise directory, with role assignments and audit trails, so "the AI did it" becomes a traceable principal bound by the same access controls as an employee.
- Put guardrails at the tool boundary (screen tool inputs and outputs) to catch indirect prompt injection hidden in retrieved documents, and configure them once on a shared tool layer.
- Send only reasoning steps to the LLM; database lookups and extraction belong in ordinary code or small purpose-built models, which are faster, cheaper and more reliable.
- Generic metrics (groundedness, task completion) say whether an agent works; use-case rubrics (did it ask for missing info, verify availability, confirm details) say whether it works right, and they should run continuously on sampled live traffic and alert through the normal on-call pipeline.

## Packages and tools

- [Microsoft Foundry](https://ai.azure.com/) — Microsoft's platform for building, deploying and governing AI agents, with access to over 11,000 models. · area: ai-llm
- [LangGraph](https://github.com/langchain-ai/langgraph) — Agent orchestration framework named as one of the runtimes Foundry can host. · area: ai-llm
- [CrewAI](https://github.com/crewAIInc/crewAI) — Multi-agent framework named as another supported runtime. · area: ai-llm

## Worth learning next

- Build an agentic retrieval loop (plan, query, grade, retry, abstain) in a Node.js service and compare it with single-shot RAG on hard questions.
- Rubric-based evals: write five yes/no behaviour checks for one of your agents and run them on sampled production traces.
- Service identities for agents on AWS (IAM roles per agent, CloudTrail audit) as the equivalent of Entra agent identities.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-microsoft-ships-ai-agents-at
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f5c07cf5ce5b34)
