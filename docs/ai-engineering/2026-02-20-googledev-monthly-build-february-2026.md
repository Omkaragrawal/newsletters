---
title: "The Monthly Build - Google Developer Program - February 2026"
source: "Google Developer Program"
date: 2026-02-20
topic: ai-engineering
tags: [agent-frameworks, gemini, google-cloud, agent-harness, firestore]
link: ""
gmail_thread: "19c7945e692f21df"
---

## Summary

Google's monthly developer roundup for February 2026. The headline items are agent tooling: Agent Development Kit (ADK) arriving for TypeScript, ADK's no-code Visual Builder, a Vertex AI Agent Designer in the Cloud Console, new Skills in Gemini CLI and the Antigravity IDE, hooks in Gemini CLI, and more flexible model choice and Agent Mode in Android Studio. It also covers Agentic Vision in Gemini 3 Flash (the model writes and runs code to inspect images), a new Firestore Enterprise query engine with pipeline operations, Chrome 145 Beta, GPU acceleration in LiteRT for on-device inference, Addy Osmani's video series on being an effective engineer, an ADK learning path, and two community articles (Gemini Live API in Flutter via Firebase AI Logic, and an MCP server written in COBOL).

## Key takeaways

- ADK now has a TypeScript version (github.com/google/adk-js): code-first, model-agnostic agents, tools and multi-agent setups that run locally, in a container or on Cloud Run, so Node.js teams no longer need Python for Google's agent stack.
- Agent CLI hooks are middleware for the agent loop: Gemini CLI runs your script on events like `BeforeTool` (approve or block an action), `AfterAgent` (keep iterating) and idle or confirmation notifications, configured in `.gemini/settings.json` with a tool-name matcher; use them to block secret leaks or enforce policy.
- Agentic Vision turns image understanding into a think, act, observe loop where the model crops, rotates or annotates the image with Python before answering, which Google says gives a 5 to 10% gain on most vision benchmarks.
- Firestore Enterprise adds pipeline queries with 100+ new features (chained aggregation stages, map operations, regex matching, index-optional queries), but only in a new Enterprise database, and unindexed queries on large collections are slow.

## Links

### Builder spotlight

- [Introducing Agent Development Kit for TypeScript](https://developers.googleblog.com/en/introducing-agent-development-kit-for-typescript-build-ai-agents-with-the-power-of-a-code-first-approach/) — Open-source, code-first framework for defining agents, instructions and tools in TypeScript; optimised for Gemini and Vertex AI but model-agnostic and deployable anywhere, with the repo, docs and samples on GitHub.
- [Unveiling Firestore Pipeline operations](https://firebase.blog/posts/2026/01/firestore-enterprise-pipeline-operations) — The new Enterprise-edition query engine: chained stages for aggregations, maps and regex, optional indexes, and SDK support on Android, iOS, web and Admin SDKs first; Standard edition stays as is.
- [New Firestore query engine enables pipelines (Google Cloud blog)](https://cloud.google.com/blog/products/data-analytics/new-firestore-query-engine-enables-pipelines) — Google Cloud's announcement of the same engine, with migration tooling and observability for query performance. (not read: fetch limit)
- Gemini CLI and Antigravity Skills, Android Studio Agent Mode updates, the ADK Visual Builder, the Vertex AI Agent Designer, the Google AI Pro and Ultra developer benefits, and Addy Osmani's effective-engineer video series are only reachable through tracking links in the email. (not read: failed)

### Fast five

- [Introducing Agentic Vision in Gemini 3 Flash](https://blog.google/innovation-and-ai/technology/developers-tools/agentic-vision-gemini-3-flash/) — The model plans, writes and runs Python to transform the image, then reviews the result before answering; code execution gives a consistent 5 to 10% quality gain across most vision benchmarks.
- [Tailor Gemini CLI to your workflow with hooks](https://developers.googleblog.com/en/tailor-gemini-cli-to-your-workflow-with-hooks/) — Hooks are scripts the CLI waits on at lifecycle events such as `BeforeTool` and `AfterAgent`, configured in `.gemini/settings.json`; examples include scanning file writes for API keys, injecting project context and powering autonomous loops.
- Chrome 145 Beta (CSS multi-column wrapping, device bound session credentials, a new Origin API) and LiteRT's cross-platform GPU acceleration are only reachable through tracking links. (not read: failed)

### Community

- The Flutter plus Firebase AI Logic Live API walkthrough and the COBOL MCP server built with Gemini CLI, Firestore and Cloud Run are only reachable through tracking links. (not read: failed)

## Packages and tools

- [adk-js](https://github.com/google/adk-js) — Agent Development Kit for TypeScript/JavaScript: code-first agents, tools and multi-agent systems. · area: ai-llm
- [Gemini CLI](https://github.com/google-gemini/gemini-cli) — Google's terminal coding agent; added hooks and Skills. · area: ai-llm
- [Firestore](https://firebase.google.com/docs/firestore) — Serverless document database; Enterprise edition adds pipeline queries. · area: databases-orms
- [LiteRT](https://ai.google.dev/edge/litert) — Google's on-device inference runtime (formerly TensorFlow Lite), now with cross-platform GPU acceleration. · area: ai-llm
- [Firebase AI Logic](https://firebase.google.com/docs/ai-logic) — Client SDKs for calling Gemini models, including the Live API, from apps. · area: ai-llm

## Worth learning next

- Build a small agent with adk-js in a Node.js service and compare it with the agent loop you would write by hand.
- Agent guardrails through hooks: pre-tool policy checks, secret scanning and audit logging for coding agents.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c7945e692f21df)
