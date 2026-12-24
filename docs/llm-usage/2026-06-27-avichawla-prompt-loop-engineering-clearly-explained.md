---
title: "Prompt Engineering & Loop Engineering, Clearly Explained!"
source: "Daily Dose of Data Science"
date: 2026-06-27
topic: llm-usage
tags: [agent-loop, agentic-engineering, context-engineering, coding-agents, agentic-rag, rag]
link: "https://blog.dailydoseofds.com/p/prompt-engineering-and-loop-engineering"
gmail_thread: "19f06ac6b1ed2e33"
---

## Summary

The issue separates the two loops in agentic work. The inner loop (model runs, asks for tools, results go back into context, repeat until no more tool calls) is the old ReAct pattern and is solved; the outer loop, where a person writes a prompt, reads the turns, and writes the next prompt, is what teams now try to automate so the agent starts on a schedule or event, runs many turns alone, decides when it is done and only comes back when it needs a human. It walks through a CI example (a failing test fixed on a branch, re-tested, then checked by a separate reviewer before a PR) and lists what you lose by stepping out. A second section is a hands-on Corrective RAG workflow that grades retrieved chunks with an LLM and falls back to web search when they are irrelevant. It opens with a promo for the open-source pentesting agent Strix.

## Key takeaways

- When you take yourself out of the outer loop, everything you used to provide has to exist in the system: a real stop check, project memory, and a reviewer; the stop must be an objective test (tests pass), not the agent saying it is done, plus a turn or token cap against infinite loops.
- Never let the agent grade its own work: use a separate model or a deterministic/binary check, because the maker will pass whatever it wrote.
- Treat context as a budget in long loops: keep summaries instead of full history, write large outputs to files, and split subtasks into separate runs, because quality drops as the window fills.
- Long loops are expensive since every turn resends the whole context; a loop can cost many times one prompt.
- The hidden cost of autonomy is understanding: you keep ownership of what ships but lose the feel for the system you got from reading each turn.
- Corrective RAG adds one step to plain RAG: score each retrieved chunk for relevance with an LLM, keep only relevant ones, and do a web search when nothing relevant is left, which lets it answer questions the documents don't cover.

## Links

- [Loop engineering, clearly explained](https://www.dailydoseofds.com/p/loop-engineering-clearly-explained/) — The full write-up: every agent is the same short while loop, so the engineering lives in the outer loop that picks the work and decides when it's done. Stop conditions are an iteration cap, token/money/time budgets, no-progress detection for repeated identical calls, and an objective completion check; context is managed with compaction, file offloading and sub-agents to avoid "context rot"; tools should be few, idempotent and give clear errors; a separate verifier checks the result. Mentions Claude Code's `/goal` and Karpathy's AutoResearch as examples.
- [AI Agents crash course Part 10: ReAct from scratch](https://www.dailydoseofds.com/ai-agents-crash-course-part-10-with-implementation/) — Their pure-Python implementation of the ReAct reason-act-observe loop that most agent frameworks reuse. (not read: fetch limit)
- [Corrective RAG agentic workflow code](https://github.com/patchy631/ai-engineering-hub/tree/main/firecrawl-agent) — Code for the CRAG demo: Milvus for the document index, Firecrawl for web fallback, LlamaIndex workflows for orchestration, Opik for tracing and gpt-oss served locally with Ollama. (not read: fetch limit)
- [A practical guide to integrate evaluation and observability into LLM apps](https://www.dailydoseofds.com/a-practical-guide-to-integrate-evaluation-and-observability-into-llm-apps/) — Their guide to tracing and evaluating LLM calls with Opik, linked from the Opik mention. (not read: fetch limit)

### RAG crash course

- [RAG fundamentals](https://www.dailydoseofds.com/a-crash-course-on-building-rag-systems-part-1-with-implementations/) — Part 1: the core retrieve-then-generate pipeline with implementation. (not read: fetch limit)
- [RAG evaluation](https://www.dailydoseofds.com/a-crash-course-on-building-rag-systems-part-2-with-implementations/) — Part 2: how to measure retrieval and answer quality. (not read: fetch limit)
- [RAG optimization](https://www.dailydoseofds.com/a-crash-course-on-building-rag-systems-part-3-with-implementation/) — Part 3: techniques to improve a working RAG pipeline. (not read: fetch limit)
- [Multimodal RAG](https://www.dailydoseofds.com/a-crash-course-on-building-rag-systems-part-5-with-implementation/) — Part 5: retrieval over images and mixed content. (not read: fetch limit)
- [Graph RAG](https://www.dailydoseofds.com/a-crash-course-on-building-rag-systems-part-7-with-implementation/) — Part 7: retrieval over a knowledge graph. (not read: fetch limit)
- [Multivector retrieval using ColBERT](https://www.dailydoseofds.com/a-crash-course-on-building-rag-systems-part-8-with-implementation/) — Part 8: late-interaction, token-level retrieval with ColBERT. (not read: fetch limit)
- [RAG over complex real-world docs ft. ColPali](https://www.dailydoseofds.com/a-crash-course-on-building-rag-systems-part-9-with-implementation/) — Part 9: retrieving from document page images with ColPali. (not read: fetch limit)

## Packages and tools

- [Strix](https://github.com/usestrix/strix) — Open-source AI pentesting agent that crawls a running app, probes abuse paths and returns findings with proofs of concept and fixes (promoted in the issue). · area: security
- [Milvus](https://github.com/milvus-io/milvus) — Self-hostable vector database used for the document index. · area: databases-orms
- [Firecrawl](https://github.com/firecrawl/firecrawl) — Web search and scraping API used as the CRAG fallback. · area: ai-llm
- [Opik](https://github.com/comet-ml/opik) — Comet's open-source LLM tracing and evaluation tool. · area: observability
- [LlamaIndex](https://github.com/run-llama/llama_index) — Framework whose event-driven workflows orchestrate the CRAG pipeline. · area: ai-llm
- [Ollama](https://github.com/ollama/ollama) — Runs gpt-oss locally for the demo. · area: ai-llm
- [gpt-oss](https://github.com/openai/gpt-oss) — OpenAI's open-weight model used as the LLM. · area: ai-llm

## Worth learning next

- Build a small outer loop for a Node.js repo: a scheduled job that runs an agent on failing CI, caps turns and tokens, and gates the PR on a separate reviewer plus the test suite.
- Corrective RAG with a relevance grader and web fallback, compared with plain and agentic RAG.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/prompt-engineering-and-loop-engineering
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f06ac6b1ed2e33)
