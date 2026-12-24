---
title: "Web AI Monthly #33: The WebMCP revolution, Embeddable front end assistants, and running local AI inside SaaS"
source: "Web AI Monthly (Jason Mayes)"
date: 2026-07-09
topic: ai-engineering
tags: [webmcp, browser-ai, on-device-ai, agent-tools, csp]
link: "https://www.linkedin.com/pulse/web-ai-monthly-33-webmcp-revolution-embeddable-front-end-jason-mayes-xyyyc"
gmail_thread: "19f475655f746d7e"
---

## Summary

Jason Mayes' monthly round-up of client-side AI, themed on the "agentic web" growing around the W3C WebMCP proposal. It features Persona.js, an MIT-licensed, framework-agnostic vanilla JS chat UI from Runtype Labs whose assistant discovers and calls typed tools that the host page exposes through WebMCP; webmcp.cool, a directory of more than 145 sites that already ship WebMCP tools, with an agent-readable JSON API; and a community talk by Don Capuano on running local browser AI inside SaaS platforms you don't own, such as Salesforce and DocuSign, where CSP, CORS and iframe sandboxing get in the way.

## Key takeaways

- WebMCP replaces brittle DOM scraping: the page declares typed tools (search, add to cart, book, fill a form) through `document.modelContext`, so an in-page agent keeps working when the layout changes.
- Persona.js shows the shape of a WebMCP-native assistant: vanilla JS, backend-agnostic, streaming chat and voice, and tools discovered from the parent page instead of hard-coded.
- Adoption is measurable: webmcp.cool lists 145+ sites by category (commerce, fintech, travel, developer tools), shows each tool's input schema, and offers a JSON API for crawlers and agents.
- Running local models inside a SaaS app you don't control is mostly a security-boundary problem: Content Security Policy, CORS and sandboxed iframes block loading model files and scripts, so workarounds have to respect the host's rules.

## Links

- [Web AI Monthly #33 on LinkedIn](https://www.linkedin.com/pulse/web-ai-monthly-33-webmcp-revolution-embeddable-front-end-jason-mayes-xyyyc) — The full issue on LinkedIn. (not read: failed)
- [Persona.js on Product Hunt](https://www.producthunt.com/posts/persona-js) — Launch page for the WebMCP-native chat UI library, with discussion. (not read: fetch limit)
- [WebMCP Directory (webmcp.cool)](https://webmcp.cool) — Live catalogue of sites that expose WebMCP tools, browsable by category with schemas and demos; also served at webmcp.com. (not read: fetch limit)
- Don Capuano's talk on local Web AI inside Salesforce and DocuSign — Presentation and slides on getting client-side models past CSP, CORS and iframe sandboxing in enterprise SaaS; only a LinkedIn link was given. (not read: failed)

## Packages and tools

- [@runtypelabs/persona](https://www.npmjs.com/package/@runtypelabs/persona) — Persona.js, MIT-licensed vanilla JS agent chat UI with native WebMCP tool discovery, streaming and voice (repo: github.com/runtypelabs/persona). · area: frontend-ui
- [WebMCP proposal](https://github.com/webmachinelearning/webmcp) — W3C community proposal that lets web pages register tools for in-browser agents from JavaScript. · area: ai-llm

## Worth learning next

- Compare exposing a product's actions as server-side MCP tools versus page-level WebMCP tools: auth reuse, state and security.
- Content Security Policy and CORS in depth, since they decide what client-side AI can load inside third-party apps.

## Source

- Issue on the web: https://www.linkedin.com/pulse/web-ai-monthly-33-webmcp-revolution-embeddable-front-end-jason-mayes-xyyyc
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f475655f746d7e)
