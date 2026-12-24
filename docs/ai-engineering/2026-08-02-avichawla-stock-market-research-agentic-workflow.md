---
title: "Build a Stock Market Research Agentic Workflow"
source: "Daily Dose of Data Science"
date: 2026-08-02
topic: ai-engineering
tags: [ai-agents, agent-workflows, mcp, double-descent, data-versioning]
link: "https://blog.dailydoseofds.com/p/build-a-stock-market-research-agentic-015"
gmail_thread: "19fbed63294028f3"
---

## Summary

Three short pieces. First, a walkthrough of building a stock market research
agent in Sim, an open-source drag-and-drop agent workflow builder, using the
Alpha Vantage MCP server for market data, Docker for local hosting, and a
Telegram hook for delivery. Second, an explainer of double descent: test loss
falls, rises as a model overfits, then falls again once complexity passes the
interpolation point, which the classic bias-variance picture does not predict.
Third, a pointer to a lesson on data version control (DVC) for reproducible
ML projects.

## Key takeaways

- A visual agent builder plus an MCP data server gets a working research agent in minutes: Sim for the workflow, Alpha Vantage MCP for stock data, Docker to host it, Telegram as the front end.
- Sim pitches itself as an AI-native alternative to n8n: real-time execution, local models through Ollama, a ReactFlow canvas, and NPM, Docker or Dev Container deployment.
- Double descent: past the point where a model can interpolate the training set, adding parameters can lower test loss again; reproduce it by fitting polynomials of degree 1 to above n on n points and plotting both losses.
- Git cannot version multi-GB datasets; DVC pairs a separate large-file store with Git so data and code versions stay linked for reproducible experiments.

## Links

- [Sim on GitHub](https://github.com/simstudioai/sim) — The open-source repo for Sim, a lightweight builder for AI agent workflows with a drag-and-drop canvas, tool integrations and local-model support. (not read: fetch limit)
- [You cannot build large data projects until you learn data version control](https://www.dailydoseofds.com/you-cannot-build-large-data-projects-until-you-learn-data-version-control/) — Explains why datasets need versioning alongside code and how data version control saves storage by deduplicating and reusing cached files; the hands-on DVC part is behind the paywall. (not read: paywall)

## Packages and tools

- [Sim](https://github.com/simstudioai/sim) — Open-source visual builder for AI agent workflows; runs with local models via Ollama. · area: ai-llm
- [Alpha Vantage MCP](https://www.alphavantage.co/) — MCP server exposing stock market data to agents. · area: ai-llm
- [n8n](https://github.com/n8n-io/n8n) — Workflow automation tool that Sim is compared against. · area: utilities
- [Ollama](https://github.com/ollama/ollama) — Runs open models locally. · area: ai-llm
- [ReactFlow](https://www.npmjs.com/package/reactflow) — React library for node-based editors, used for Sim's canvas. · area: frontend-ui
- [Docker](https://www.docker.com/) — Hosts the whole Sim stack locally. · area: devops-infra
- [DVC](https://github.com/iterative/dvc) — Data version control that works alongside Git for large files. · area: devops-infra

## Worth learning next

- Wiring an MCP server into an agent workflow and self-hosting it with Docker.
- When to use a visual workflow builder versus code-first agent frameworks in a Node.js backend.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/build-a-stock-market-research-agentic-015
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19fbed63294028f3)
