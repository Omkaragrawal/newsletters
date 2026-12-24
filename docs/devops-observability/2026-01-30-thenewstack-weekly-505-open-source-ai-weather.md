---
title: "Week in Review: Open Source AI Takes on Weather"
source: "The New Stack"
date: 2026-01-30
topic: devops-observability
tags: [open-models, mcp, prompt-injection, webassembly, rust, ai-coding-agents]
link: ""
gmail_thread: "19c0f39bcee90106"
---

## Summary

Issue 505 of The New Stack's weekly digest leads with Nvidia's two new open-source weather forecasting models, Earth-2 Medium Range (15-day forecasts) and Earth-2 Nowcasting (six-hour forecasts), plus a tool that speeds up generating the models' starting conditions; the angle is that open models could bring warnings to the roughly 2.6 billion people without severe-weather early-warning systems, while selling more GPUs. The reader favourites cover WebAssembly versus JavaScript performance, Rust's pull-based async model, Anthropic's MCP extension for interactive UIs, hooks in Gemini CLI, a zero-click Cursor exploit through `tasks.json`, and the "head chef" model of AI-assisted development. A Makers podcast episode covers AI for taming API sprawl. Links were resolved by searching for each title; the pages could not be opened in this pass, so the summaries come from the digest's blurbs.

## Key takeaways

- A repo's editor config is attack surface: a malicious `tasks.json` in a cloned repo could silently rewrite a coding agent's instructions with zero clicks, so treat workspace config files as untrusted code and review them like source.
- Hooks (as in Gemini CLI) let you run deterministic scripts at fixed points in the agent loop, such as linting, tests or policy checks, instead of hoping the model remembers to do them.
- MCP now has an official extension for interactive UI widgets, turning chat clients into an app platform for tools such as Slack, Figma and Asana.
- Rust futures are lazy and "pull" based (an executor polls a state machine), unlike JavaScript promises, which start running as soon as they are created ("push").
- WebAssembly wins for heavy, CPU-bound data processing such as image filters, but measure first: for ordinary code the JS engine is already fast.
- In the "head chef" model the developer orchestrates AI "sous chefs" and owns system design and quality control rather than writing every line.

## Links

### Lead story

- [Nvidia makes AI weather forecasting more accessible, no supercomputer needed](https://thenewstack.io/nvidia-makes-ai-weather-forecasting-more-accessible-no-supercomputer-needed/) — Nvidia releases open Earth-2 Medium Range and Nowcasting models and a faster tool for creating initial conditions, aiming to bring forecasts to regions without early-warning systems. (not read: fetch limit)
- [NVIDIA Earth-2 open models (Nvidia blog)](https://blogs.nvidia.com/blog/nvidia-earth-2-open-models) — Nvidia's own announcement of the Earth-2 family of open weather and climate models. (not read: fetch limit)

### TNS Makers

- [Solving the problems that accompany API sprawl with AI](https://thenewstack.io/solving-the-problems-that-accompany-api-sprawl-with-ai/) — Podcast with IBM's Neeraj Nargund on AI-assisted API discovery, governance and observability across large API estates. (not read: fetch limit)

### Reader favourites

- [WebAssembly vs. JavaScript: Testing side-by-side performance](https://thenewstack.io/?p=22813160) — Benchmarks an image processor written in Rust and compiled to Wasm against a JavaScript version for heavy data processing. (not read: fetch limit)
- [How Rust does async differently (and why it matters)](https://thenewstack.io/how-rust-does-async-differently-and-why-it-matters/) — Explains Rust's pull-based async: lazy futures, the `poll` method and compiler-generated state machines, compared with JavaScript's push model. (not read: fetch limit)
- [Anthropic extends MCP with an app framework](https://thenewstack.io/anthropic-extends-mcp-with-an-app-framework/) — Anthropic turns Claude into an app platform with interactive widgets from Slack, Figma, Asana and others, built on an MCP extension. (not read: fetch limit)
- [MCP Apps (Model Context Protocol blog)](https://blog.modelcontextprotocol.io/posts/2026-01-26-mcp-apps/) — The protocol team's post on MCP Apps, the official extension that lets servers return interactive user interfaces. (not read: fetch limit)
- [Gemini CLI gets its hooks into the agentic development loop](https://thenewstack.io/gemini-cli-gets-its-hooks-into-the-agentic-development-loop/) — Gemini CLI adds hooks so developers can run deterministic scripts and checks at set points in the agent loop. (not read: fetch limit)
- [Developer proves AI agents can be reprogrammed via new exploit](https://thenewstack.io/developer-proves-ai-agents-can-be-reprogrammed-via-new-exploit/) — A zero-click flaw where a `tasks.json` file lets an attacker silently hijack Cursor's agent instructions across repos. (not read: fetch limit)
- [The head chef model for AI-assisted development](https://thenewstack.io/the-head-chef-model-for-ai-assisted-development/) — Recasts the developer as an orchestrator of AI helpers who owns overall design and quality control. (not read: fetch limit)

## Packages and tools

- [NVIDIA Earth-2](https://www.nvidia.com/en-us/high-performance-computing/earth-2/) — Nvidia's weather and climate AI platform, now with open Medium Range and Nowcasting models · area: ai-llm
- [Gemini CLI](https://github.com/google-gemini/gemini-cli) — Google's open-source terminal coding agent; now supports hooks at points in the agent loop · area: ai-llm
- [Cursor](https://cursor.com) — AI code editor whose agent could be hijacked through a malicious `tasks.json` · area: ai-llm

## Worth learning next

- Hardening coding-agent workflows: reviewing workspace config (`.vscode/tasks.json`, `AGENTS.md`, MCP configs) in cloned repos, and sandboxing agent tool execution.
- Adding hooks or pre-commit checks around coding agents so tests and linters always run.
- Rust async basics (futures, `poll`, Tokio) as a contrast to Node.js's event loop and promises.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c0f39bcee90106)
