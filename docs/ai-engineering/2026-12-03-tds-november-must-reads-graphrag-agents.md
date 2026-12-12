---
title: "November Must-Reads: GraphRAG, Codebases, and Agents"
source: "Towards Data Science (The Variable)"
date: 2026-12-03
topic: ai-engineering
tags: [ai-agents, graphrag, observability, multi-agent]
link: ""
gmail_thread: "1a23c355d8136d10"
---

## Summary

The Variable's monthly recap of Towards Data Science's most-read November articles, dominated by agents and agentic workflows. Highlights cover agentic GraphRAG patterns, keeping up with code written by coding agents, a first multi-tool agent in Python, agent memory, monitoring agents in production and multi-agent architectures.

## Key takeaways

- Static GraphRAG can flood a model with thousands of irrelevant nodes; agentic GraphRAG has the agent navigate the knowledge graph step by step instead of dumping it into the prompt at the end.
- With agents writing much of the code, understanding becomes the scarce resource; feature memos and agent-assisted PR reviews help teams keep up.
- A simple multi-tool agent should pick its next tool itself but have a hard turn limit (an eight-turn circuit breaker) as a safeguard.
- Data from 100+ production agents: quality and token alerts were early signals for 38% of agents, errors for about 1%, so agent monitoring should start with quality, cost and latency rather than error rates.
- Multi-agent systems built with the OpenAI Agents SDK reuse the same building blocks across fan-out, pipeline, hierarchy and swarm patterns.
- Keep a test agent separate from the coding agent so a green test suite still means something.

## Links

- [Your Knowledge Graph Has No Memory of Past Decisions. Agentic GraphRAG Adds It](https://towardsdatascience.com/a-practitioners-guide-to-6-agentic-graphrag-patterns/) — Six patterns for letting agents work with knowledge graphs: an operational memory graph, execution memory of tool calls, a per-user context graph, a self-enriching topology for incidents, hierarchical multi-scale queries and adaptive multi-hop retrieval.
- [Three Techniques to Understand Your Codebase When Coding Agents Write the Code](https://towardsdatascience.com/three-techniques-to-understand-your-codebase-when-coding-agents-write-the-code/) — Suggests writing feature memos, reviewing pull requests together with a coding agent and generating HTML memos for individual features so the team still understands agent-written code.
- [Cap Your Agent Loop at Eight Steps Before One Bad Call Becomes Hundreds](https://towardsdatascience.com/build-your-first-multi-tool-ai-agent-with-ollama-and-python/) — Extends a simple local agent into one that chains several SQLite queries per question through a tool-calling loop, with a hard step limit, context-size care and error handling; the author calls it a demo, not production code.
- [An AI Agent That Remembers Your Name Across Restarts, Built with One JSON File](https://towardsdatascience.com/give-your-python-ai-agent-persistent-memory-with-one-json-file/) — Builds a Python agent that saves its conversation to a JSON file, reloads it on start and uses calculator and web-search tools with an OpenAI model.
- [AI Will Write the Model Code. Data Scientists Own the Problem, Approach, and Outcome](https://towardsdatascience.com/how-ai-changes-the-four-types-of-analytics-for-data-scientists/) — Revisits descriptive, diagnostic, predictive and prescriptive analytics and argues data scientists shift toward framing problems, judging results and partnering with the business.
- [Hours Saved Aren't Dollars Saved. A 12-KPI Framework for Measuring Real AI ROI](https://towardsdatascience.com/how-to-measure-ai-adoption-performance-and-roi-with-12-kpis/) — Proposes twelve KPIs across adoption, operational performance and financial impact, such as end-to-end completion time and decision quality, with advice on baselines and targets.
- [Difference-in-Differences vs Lagged-Outcome Regression](https://towardsdatascience.com/difference-in-differences-vs-lagged-outcome-regression/) — Compares the two estimators for self-selected product treatments with simulations, recommends a pre-trend check to choose, and suggests reporting both to bound the effect when assumptions are shaky.
- [92% of Token Spikes in Production AI Agents Came With Other Warning Signs](https://towardsdatascience.com/data-from-100-ai-agents-shows-they-fail-by-silent-drift-not-errors/) — Alert data from more than 100 production agents shows quality, cost and latency problems appear before errors and recur, and runaway tool-call loops are common, so monitoring should cover all of these.
- [How to Build Multi-Agent Systems with the OpenAI Agents SDK](https://towardsdatascience.com/how-to-build-multi-agent-systems-with-the-openai-agents-sdk/) — Shows the agent-as-a-tool and handoff patterns through two examples, an electric-car purchase adviser and a support agent.
- [qikly](https://towardsdatascience.com/qikly/) — A ShipAI project: an open-source tool that keeps the test-writing agent and the coding agent apart, plants bugs to find gaps in tests and answers spec questions only from the docs, so a green suite means the code does what was intended.

## Packages and tools

- [Ollama](https://ollama.com/) — Runs open models locally; the multi-tool agent tutorial is built on it. · area: ai-llm
- [SQLite](https://www.sqlite.org/) — Embedded database holding the tutorial's customer orders. · area: databases-orms
- [OpenAI Python SDK](https://github.com/openai/openai-python) — Client used by the JSON-memory agent. · area: ai-llm
- [OpenAI Agents SDK](https://github.com/openai/openai-agents-python) — Framework for multi-agent apps with tools and handoffs. · area: ai-llm
- [qikly](https://github.com/gal-a/qikly) — Python and MCP tool that separates test and coding agents and works inside Claude Code, Gemini CLI, Codex or Cursor. · area: testing
- [Claude Code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — Anthropic's terminal coding agent, one of the hosts for qikly. · area: ai-llm

## Worth learning next

- Add quality, token-cost and latency metrics to any LLM agent you run, alongside error rates.
- Try a graph-navigating retrieval agent over a small knowledge graph to compare against plain vector RAG.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a23c355d8136d10)
