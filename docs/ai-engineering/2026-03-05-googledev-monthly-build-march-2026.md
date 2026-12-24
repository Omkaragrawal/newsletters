---
title: "The Monthly Build - Google Developer Program - March 2026"
source: "Google Developer Program"
date: 2026-03-05
topic: ai-engineering
tags: [gemini, mcp, webmcp, multi-agent, google-cloud, observability]
link: ""
gmail_thread: "19cbe87b13f8254e"
---

## Summary

Richard Seroter's March roundup for Google Developer Program members leads with Gemini 3.1 Pro and the preview of the Developer Knowledge API and MCP server, which give coding agents Google's official docs as a source of truth. The "fast five" covers Flutter 3.41 and Dart 3.11, the first Android 17 beta, WebMCP's early preview in Chrome, Go 1.26 and exporting Crashlytics data to Cloud Logging. Community picks show live-data grounding with Gemini 3 Flash and a move from one agent to a multi-agent system using ADK, MCP, A2A and AG-UI.

## Key takeaways

- Point coding agents at canonical docs instead of model memory: the Developer Knowledge API and MCP server search Google's docs (Firebase, Android, Google Cloud and more) and return them as Markdown; set up with a restricted API key, enable the server with gcloud, then add it to the tool's config.
- WebMCP lets a website expose structured tools to agents rather than having them click through the DOM: a declarative API for standard actions defined in HTML forms and an imperative JavaScript API for dynamic ones.
- Go 1.26 turns on the Green Tea garbage collector by default, lets `new` take an initial-value expression, allows self-referencing generic types, and rebuilds `go fix` around "modernizer" analyzers plus `//go:fix inline`.
- A production multi-agent layout: specialist agents expose tools over MCP, agents become independently deployable services via A2A, an orchestrator delegates and merges results, and AG-UI streams the interaction to the frontend.
- Crashlytics data can now go to Cloud Logging, so crash events can be queried and dashboarded next to server logs.

## Links

### Builder spotlight

- [Gemini 3.1 Pro: A smarter model for your most complex tasks](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-1-pro/) — Google's announcement of Gemini 3.1 Pro, aimed at reasoning and complex problem solving, available in the Gemini app, NotebookLM, AI Studio, Gemini CLI, Android Studio, Antigravity and Vertex AI. (not read: fetch limit)
- [Introducing the Developer Knowledge API and MCP Server](https://developers.googleblog.com/introducing-the-developer-knowledge-api-and-mcp-server/) — Gives agents a machine-readable way to search Google's official developer docs and fetch them as Markdown; setup is a restricted API key, enabling the server via gcloud and adding it to your AI tool's configuration.
- Google I/O 2026 (May 19-20) registration and the video on using Google Antigravity for Flutter and Dart development are only reachable through tracking links in the email. (not read: failed)

### Fast five

- [What's new in Flutter 3.41](https://flutter.dev/blog/whats-new-in-flutter-3-41) — Decoupled design libraries, platform-specific assets, fragment shader and Widget Preview improvements; Dart 3.11 focuses on responsiveness and tooling. (not read: fetch limit)
- [The first beta of Android 17](https://developer.android.com/blog/posts/the-first-beta-of-android-17) — New Canary release model, performance work, pro camera features, mandatory adaptive layouts and privacy and security changes. (not read: fetch limit)
- [WebMCP is available for early preview](https://developer.chrome.com/blog/webmcp-epp) — Proposed standard for websites to expose structured tools so agents act faster and more reliably than by driving the raw page, with a declarative HTML-form API and an imperative JavaScript API.
- [Go 1.26 is released](https://go.dev/blog/go1.26) — `new` accepts an expression for the initial value, generic types may reference themselves in their type parameters, the Green Tea GC is on by default, and `go fix` is rewritten with dozens of modernizers and an `inline` analyzer.
- [Export Crashlytics data to Cloud Logging](https://firebase.google.com/docs/crashlytics/cloud-logging-export) — Docs for streaming Crashlytics crash data into Google Cloud Logging for queries, dashboards and joining with server logs. (not read: fetch limit)

### Level up with learning

- The Gemini Enterprise Agent Ready (GEAR) learning programme and local "Build with AI" workshops are course and event promotions behind tracking links. (not read: failed)

### Developer community

- Fetching live sports data with Gemini 3 — Connie's post on combining URL context, Google Search grounding and structured output in Gemini 3 Flash to feed real-time data into an app; only a tracking link was given. (not read: failed)
- [From single agent to production-ready multi-agent architecture with ADK, MCP, A2A and AG-UI](https://dev.to/gde/from-single-agent-to-production-ready-multi-agent-architecture-with-adk-mcp-a2a-and-ag-ui-1eg8) — Builds a travel assistant with Weather and Maps specialist agents plus an Atlas orchestrator in ADK; MCP serves the tools, A2A makes each agent a separately deployable service, and AG-UI streams to a Next.js/CopilotKit frontend.

## Packages and tools

- [Developer Knowledge MCP server](https://developers.google.com/knowledge/mcp) — MCP server that serves Google's official developer docs to AI tools. · area: ai-llm
- [Gemini CLI](https://github.com/google-gemini/gemini-cli) — Google's terminal coding agent, now with Gemini 3.1 Pro. · area: ai-llm
- [Agent Development Kit (ADK)](https://github.com/google/adk-python) — Google's framework for building single and multi-agent systems. · area: ai-llm
- [AG-UI](https://github.com/ag-ui-protocol/ag-ui) — Protocol for streaming agent events to user interfaces. · area: ai-llm
- [CopilotKit](https://www.npmjs.com/package/@copilotkit/react-core) — React toolkit for agent front ends, used with AG-UI in the multi-agent article. · area: frontend-ui
- [Go](https://go.dev/) — Programming language; 1.26 brings the Green Tea GC by default and modernizers in go fix. · area: runtime
- [Flutter](https://github.com/flutter/flutter) — Cross-platform UI toolkit, now 3.41 with Dart 3.11. · area: frontend-ui

## Worth learning next

- Adding a docs MCP server (Google's, or Context7-style) to your coding agent so answers about cloud APIs come from current docs.
- The A2A protocol and when to split one agent into separately deployed specialists.
- WebMCP as a way to make your own web app's actions callable by agents.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cbe87b13f8254e)
