---
title: "How ChatGPT's New Marketplace Actually Works"
source: "System Design One (Neo Kim)"
date: 2026-01-28
topic: ai-engineering
tags: [mcp, mcp-apps, openai, sandboxing, oauth, idempotency]
link: "https://newsletter.systemdesign.one/p/apps-in-chatgpt"
gmail_thread: "19c04609fb228ea6"
---

## Summary

Guest author Colin Matthews (founder of Chippy) explains the architecture of ChatGPT Apps, opened for submissions on 17 December 2025, using a restaurant-finder example. An app has three parts: an MCP server (your backend, exposing tools and UI resources), a widget (HTML rendered in a sandboxed iframe) and ChatGPT as the host that decides when to call tools and renders the widget. The post walks through one tool call end to end, the `window.openai` bridge, display modes, the security boundaries, OAuth 2.1 authentication, three tiers of state, production concerns (errors, retries, rate limits, privacy rules) and how to build a first app.

## Key takeaways

- Unlike the deprecated Plugins (API wrappers that returned text), Apps return UI: a tool result carries `content` (a text summary for the model), `structuredContent` (raw data for the widget) and `_meta["openai/outputTemplate"]` pointing at a `ui://` HTML resource to render.
- The tool description is what ChatGPT uses to decide relevance, so write it precisely; vague descriptions mean the tool never gets called.
- From the widget, `window.openai.callTool()` fetches data directly without the model, while `sendFollowUpMessage()` puts the model back in the loop; only one widget can show per message.
- The widget sandbox has no cookies, no localStorage, no parent DOM access, no direct form posts or popups, and can only reach domains declared in `openai/widgetCSP`; put external API calls and secrets in the MCP server, not the widget.
- Auth: ChatGPT is an OAuth 2.1 client with PKCE and dynamic client registration; the MCP server must expose `/.well-known/oauth-protected-resource` (RFC 9728), validate JWTs (signature, issuer, expiry, audience, scopes) on every request and return 401 with `WWW-Authenticate` on failure. Sessions are scoped to one conversation.
- State tiers: widget state (`setWidgetState`, visible to the model, keep it under about 4k tokens and never put secrets there), conversation context (held by ChatGPT), and backend state (the only thing that survives new conversations).
- ChatGPT may retry failed tool calls, so handlers must be idempotent (no double bookings); add per-user rate limits, cap result sizes (return 20, not 20,000) and return partial results rather than failing.
- Tools that send, post or upload must be marked as write actions so users confirm them; mislabelling one as read-only is a common rejection reason. Payment card data, health data, government IDs and credentials may not be collected at all.

## Links

- [What makes a great ChatGPT app (OpenAI developer blog)](https://developers.openai.com/blog/what-makes-a-great-chatgpt-app) — OpenAI's guidance that an app should show, do or know something ChatGPT can't on its own, and stay quick and conversational rather than porting a whole web app. (not read: fetch limit)
- [openai-apps-sdk-examples](https://github.com/openai/openai-apps-sdk-examples) — Official example MCP servers and React widgets to start from (Vite bundling, local tunnel or Replit). (not read: fetch limit)

## Packages and tools

- [OpenAI Apps SDK](https://developers.openai.com/apps-sdk) — SDK and spec for building ChatGPT Apps on top of MCP with widget UIs. · area: ai-llm
- [Model Context Protocol](https://modelcontextprotocol.io/) — Open protocol for exposing tools and resources to AI hosts; the backend layer of ChatGPT Apps. · area: ai-llm
- [Chippy](https://chippy.build/) — AI agent for prototyping, testing and observing ChatGPT Apps (built by the guest author). · area: ai-llm
- [Vite](https://www.npmjs.com/package/vite) — Bundler used to compile React widgets into single HTML bundles. · area: build-tooling
- [ngrok](https://ngrok.com/) — Tunnel for exposing a local MCP server to ChatGPT during development. · area: devops-infra

## Worth learning next

- Building an MCP server in Node.js with the official TypeScript SDK, including OAuth resource-server discovery and JWT validation.
- Idempotency keys and per-user rate limiting for tool endpoints that an AI host may retry.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/apps-in-chatgpt
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c04609fb228ea6)
