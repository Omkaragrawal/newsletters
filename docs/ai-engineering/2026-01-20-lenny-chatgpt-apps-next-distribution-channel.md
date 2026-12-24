---
title: "ChatGPT apps are about to be the next big distribution channel: Here's how to build one"
source: "Lenny's Newsletter"
date: 2026-01-20
topic: ai-engineering
tags: [mcp, mcp-apps, ai-product, tool-calling, distribution]
link: "https://www.lennysnewsletter.com/p/chatgpt-apps-are-about-to-be-the"
gmail_thread: "19bdbab2fd34a677"
---

## Summary

A guest post by Colin Matthews on ChatGPT apps, the interactive widgets third-party products can render inside a ChatGPT conversation (launched at OpenAI DevDay in October 2025 with partners like Expedia, Canva, Booking.com and Spotify). It explains how users find apps (by name, or surfaced automatically from the conversation's intent), the three display modes, and the architecture: an MCP server exposing tools, plus a React widget that runs sandboxed inside ChatGPT. It then walks through building a first app two ways: importing OpenAI's Apps SDK examples into Replit, or prototyping with the author's own tool, Chippy, and connecting it through ChatGPT's Developer Mode.

## Key takeaways

- Architecture in three parts: the model decides whether an app helps; your backend exposes tools (functions with a name, description and parameters) over MCP; a web widget (usually React) renders results in a sandbox and can trigger follow-up tool calls.
- Tool names and descriptions are the new SEO: ChatGPT picks which app to surface and which tool to call from them, so write descriptions that uniquely and accurately state what the tool does.
- Three display modes: inline cards/lists (default, for results), fullscreen (maps, dashboards, editors) and picture-in-picture (players, timers). Only one widget can appear per message, so multi-app tasks run sequentially.
- The interaction loop is: user message, tool call, widget renders, user clicks, widget posts a message back (for example a selected ID), next tool call. ChatGPT orchestrates; your app only exposes capabilities and UI.
- Deployment gotchas from the Replit route: build widgets with absolute asset URLs (the sandbox fetches assets from your server), serve assets with CORS enabled, and bind the MCP server to 0.0.0.0 so ChatGPT can reach it.
- Build a "golden set" of prompts that should trigger your app and test against it as you iterate.

## Links

- [OpenAI DevDay](https://openai.com/devday/) — Where ChatGPT apps and the Apps SDK launched in October 2025. (not read: fetch limit)
- [Become a more technical product manager](https://www.lennysnewsletter.com/p/become-a-more-technical-product-manager) — The author's earlier Lenny's post explaining APIs and technical concepts for PMs, referenced for the API-to-MCP comparison. (not read: fetch limit)
- [MCP Apps: Extending servers with interactive user interfaces](https://blog.modelcontextprotocol.io/posts/2025-11-21-mcp-apps/) — The November 2025 proposal, backed by Anthropic and OpenAI, for a standard way to ship interactive UIs through MCP. (not read: fetch limit)
- [openai-apps-sdk-examples](https://github.com/openai/openai-apps-sdk-examples) — OpenAI's official example ChatGPT apps (MCP servers plus Vite-built React widgets), the starting point for the Replit walkthrough. (not read: fetch limit)
- [ChatGPT Developer Mode](https://developers.openai.com/api/docs/guides/developer-mode) — How to enable Developer Mode to add your own MCP server as an app under Settings > Apps & Connectors. (not read: fetch limit)
- [Chippy](https://chippy.build/) — The author's agent for prototyping ChatGPT apps, with an in-browser chat preview and connection to ChatGPT without deploying. (not read: fetch limit)
- [Maven Lightning Lessons](https://maven.com/free-lessons) — Free 30-minute expert talks used as the data source for the sample app. (not read: fetch limit)

## Packages and tools

- [OpenAI Apps SDK examples](https://github.com/openai/openai-apps-sdk-examples) — Reference ChatGPT apps built on MCP with React widgets. · area: ai-llm
- [@modelcontextprotocol/sdk](https://www.npmjs.com/package/@modelcontextprotocol/sdk) — TypeScript SDK for building MCP servers that expose tools to ChatGPT or Claude. · area: ai-llm
- [Replit](https://replit.com/) — Hosted IDE and agent used to import and run the example app. · area: devops-infra
- [Chippy](https://chippy.build/) — Prototyping agent specialised in ChatGPT apps. · area: ai-llm
- [Vite](https://www.npmjs.com/package/vite) — Bundles each React widget into standalone HTML/JS/CSS assets. · area: build-tooling

## Worth learning next

- Build a small MCP server in Node.js with one or two well-described tools and a widget, then connect it in ChatGPT Developer Mode.
- Authentication for MCP apps (OAuth) before exposing real user data.
- How the same MCP server can serve both ChatGPT apps and Claude via the MCP Apps standard.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/chatgpt-apps-are-about-to-be-the
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bdbab2fd34a677)
