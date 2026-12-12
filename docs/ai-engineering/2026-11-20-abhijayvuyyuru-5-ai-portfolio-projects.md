---
title: "5 AI Projects That Will Get You Hired [Complete Guide With Resources]"
source: "Abhijay's AI Action Letter"
date: 2026-11-20
topic: ai-engineering
tags: [rag, agents, evals, agent-memory, portfolio]
link: "https://abhijayvuyyuru.substack.com/p/5-ai-projects-that-will-get-you-hired"
gmail_thread: "1a1f6d522084c1c3"
---

## Summary

Five portfolio project ideas for showing AI engineering skill without professional AI experience, each with a stack, a build order and a concrete "finish line" that proves the decisions behind the project rather than a polished chat UI. The emphasis throughout is on inspectable evidence: permission tests, retrieval checks, traces, memory lifecycle and regression evals.

## Key takeaways

- Enterprise agent with real permissions: enforce access in the tools and data layer under the identity the tool runs as, not via a "don't reveal" prompt; demo the same question under two identities with the tool trace. MCP connects tools but does not make them safe.
- Document assistant (RAG): get retrieval right before generation, show sources beside answers, handle "not enough information"; write 30 questions up front (10 unanswerable), evaluate retrieval separately from answers, compare two chunking strategies.
- Multi-agent workflow: structured handoffs carrying sources and open questions, a reviewer with at most two revision rounds, and an honest comparison against a single-agent baseline on errors, time and cost.
- Memory assistant: decide what becomes a durable preference, support correction and deletion, and test that users cannot read each other's memories.
- Eval pipeline: a fixed test set (e.g. 40 cases including missing info and tool failures), deterministic checks first, an LLM judge only where needed and spot-checked; introduce a deliberate regression and show it caught against a saved baseline.
- A good README states the user problem, architecture, setup, real results, limitations and one design trade-off; never invent metrics.

## Links

- [CS50's Introduction to Programming with Python](https://cs50.harvard.edu/python/) — Harvard's free beginner course covering functions, conditionals, loops, exceptions, unit tests, libraries, regular expressions, classes and file I/O; graded feedback needs an edX account.
- [GitHub Hello World](https://docs.github.com/en/get-started/using-github/hello-world) — GitHub's beginner exercise: create a repository, open a branch, commit a README change, then open and merge a pull request, with no coding needed.
- [Python venv](https://docs.python.org/3/library/venv.html) — Standard-library docs for creating isolated environments with their own packages on top of a base Python install, including the folder layout and pip bootstrapping.
- [Gemini API quickstart](https://ai.google.dev/gemini-api/docs/quickstart) — Google's guide to getting an API key, installing the SDK and making text, streaming and chat calls, then trying multimodal input, structured output, built-in tools and function calling.
- [Databricks MCP servers](https://github.com/databrickslabs/mcp) — Experimental Databricks Labs servers that expose Unity Catalog functions, vector search indexes and Genie spaces as MCP tools; the README now points users to the managed servers instead.
- [Databricks app templates](https://github.com/databricks/app-templates) — Starter templates for Databricks Apps, including the agent-langgraph template the post recommends, a conversational agent built on LangGraph and MLflow AgentServer.
- [MCP reference servers](https://github.com/modelcontextprotocol/servers) — The MCP steering group's reference implementations, such as Fetch, Filesystem, Git, Memory and Time, that show how servers use the protocol and SDKs.
- [Databricks managed MCP servers](https://docs.databricks.com/aws/en/agents/mcp/managed-mcp) — Databricks docs on its hosted MCP servers for data, SQL, search and external services, governed by grants and policies, where users sign in to outside providers with their own accounts.
- [RAG From Scratch](https://github.com/langchain-ai/rag-from-scratch) — Notebooks that go with a video series, building retrieval-augmented generation step by step from indexing and retrieval to generation and more advanced techniques.
- [Build a semantic search engine](https://docs.langchain.com/oss/python/langchain/knowledge-base) — LangChain tutorial that loads a PDF into documents, splits and embeds it into a vector store, runs similarity queries and wraps the store as a retriever for RAG.
- [Agentic RAG](https://docs.langchain.com/oss/python/langgraph/agentic-rag) — LangGraph tutorial for an agent that chooses between retrieving and answering directly, grades retrieved documents, rewrites weak questions and answers from the context.
- [LangGraph](https://github.com/langchain-ai/langgraph) — Low-level framework for long-running, stateful agents with resumable execution, human-in-the-loop state edits, memory and LangSmith tracing.
- [CrewAI](https://github.com/crewAIInc/crewAI) — The GitHub repo for CrewAI, an open-source Python framework for multi-agent systems built from role-based agent teams (Crews) and event-driven workflows (Flows), with setup steps and examples.
- [Microsoft Agent Framework documentation](https://learn.microsoft.com/en-us/agent-framework/overview/) — Microsoft Learn's overview of Agent Framework, the SDK for agents and multi-agent workflows in .NET, Python and Go that succeeds Semantic Kernel and AutoGen, with quickstarts and advice on when to use agents versus workflows.
- [LangGraph quickstart](https://docs.langchain.com/oss/python/langgraph/quickstart) — LangGraph's quickstart that builds a small calculator agent with the Graph API, covering state, nodes, edges, the tool-calling loop and optional LangSmith tracing.
- [CrewAI quickstart](https://docs.crewai.com/en/quickstart) — CrewAI's quickstart for building a first Flow and a one-agent research crew with web search, configured in JSONC and wired together in Python, which writes a markdown report and can then be deployed.
- [Mem0](https://github.com/mem0ai/mem0) — The GitHub repo for Mem0, an open-source memory layer that gives assistants and agents persistent user, session and agent memory, usable as a library, a self-hosted server or a managed service.
- [Mem0 Python quickstart](https://docs.mem0.ai/open-source/python-quickstart) — Mem0's Python quickstart: install mem0ai, add a conversation as a memory for one user and search it back, with defaults of OpenAI models, Qdrant for vectors and SQLite for history.
- [DeepEval](https://github.com/confident-ai/deepeval) — The GitHub repo for DeepEval, an open-source framework for testing LLM apps in a Pytest-like style, with ready-made metrics for agents, chatbots, RAG pipelines and general quality checks.
- [Ragas](https://github.com/explodinggradients/ragas) — The GitHub repo for Ragas, an open-source toolkit for evaluating LLM applications with LLM-based and traditional metrics, automatic test-set generation and framework integrations.
- [MLflow](https://mlflow.org) — The homepage of MLflow, an open-source platform for tracing, evaluating and monitoring agents and LLM apps that also covers classic ML experiment tracking, a model registry and deployment.
- [TruLens](https://www.trulens.org) — TruLens' homepage: an open-source, OpenTelemetry-based tool that traces each step of an AI agent's run and scores steps with LLM judges, now maintained by Snowflake.
- [DeepEval quickstart](https://deepeval.com/docs/getting-started) — DeepEval's five-minute quickstart for installing the library, writing a single- or multi-turn test case with a metric and running it with deepeval test run, plus tracing agent runs end to end.
- [Python tutorial](https://docs.python.org/3/tutorial/) — The index of the official Python tutorial for programmers new to Python, outlining chapters from using the interpreter and control flow through data structures, modules, classes, the standard library and virtual environments.

## Packages and tools

- [Databricks](https://www.databricks.com) — Data platform whose Unity Catalog, Vector Search and Genie make up the enterprise permissions project. · area: databases-orms
- [Model Context Protocol](https://modelcontextprotocol.io) — Protocol for connecting AI apps to tools and context; the post stresses that it does not make tools safe by itself. · area: ai-llm
- [LangGraph](https://github.com/langchain-ai/langgraph) — Stateful agent orchestration, the author's pick for visible multi-agent handoffs. · area: ai-llm
- [LangChain](https://github.com/langchain-ai/langchain) — LLM application framework behind the RAG tutorials. · area: ai-llm
- [FAISS](https://github.com/facebookresearch/faiss) — Vector similarity search library suggested for the document assistant's index. · area: databases-orms
- [Chroma](https://github.com/chroma-core/chroma) — Embedding database offered as the alternative index. · area: databases-orms
- [CrewAI](https://github.com/crewAIInc/crewAI) — Multi-agent framework built around agents, tasks and flows. · area: ai-llm
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/) — Microsoft's framework for building agents and connecting them through workflows. · area: ai-llm
- [Mem0](https://github.com/mem0ai/mem0) — Memory layer that stores, updates and deletes user preferences across sessions. · area: ai-llm
- [DeepEval](https://github.com/confident-ai/deepeval) — Pytest-style LLM evaluation and metrics. · area: testing
- [Ragas](https://github.com/explodinggradients/ragas) — Evaluation metrics for RAG pipelines. · area: testing
- [MLflow](https://mlflow.org) — Experiment tracking for comparing eval runs. · area: observability
- [TruLens](https://www.trulens.org) — Tracing and evaluation for LLM apps. · area: observability
- [Gemini API](https://ai.google.dev/gemini-api/docs/quickstart) — Google's model API, suggested for the first model call. · area: ai-llm

## Worth learning next

- Building the RAG and eval projects in Node.js/TypeScript to fit a backend portfolio.
- Per-user authorization for MCP tools in an agent backend.

## Source

- Issue on the web: https://abhijayvuyyuru.substack.com/p/5-ai-projects-that-will-get-you-hired
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1f6d522084c1c3)
