---
title: "MCP Apps, clearly explained"
source: "Daily Dose of Data Science"
date: 2026-10-03
topic: ai-engineering
tags: [mcp, mcp-apps, ai-agents, react]
link: "https://blog.dailydoseofds.com/p/mcp-apps-clearly-explained"
gmail_thread: "1a0ff0589e29e37c"
---

## Summary

A video walkthrough of MCP Apps, the standard backed by OpenAI, Anthropic and Microsoft for showing interactive app UI inside AI chats, built end to end with the lead maintainer of Skybridge, an open-source framework that turns a React app into an MCP App. The email lists the chapters.

## Key takeaways

- An MCP server returns data; an MCP App returns data plus an interactive UI (hotel cards, an add-to-cart flow) rendered in the chat, and the model can see what the user clicked.
- The framing: SEO was about search finding your page, AEO about AI citing you, MCP Apps about your actual product appearing inside the assistant; Booking.com, Figma and Canva already ship one.
- The demo covers shared context and state between the chat and the UI, mapping MCP tools to React views, and syncing UI state so the model can answer "what's in my cart?".

## Links

- [Skybridge on GitHub](http://github.com/alpic-ai/skybridge) — Open-source framework used in the video to turn a React app into an MCP App, with devtools. (not read: from issue text)

## Packages and tools

- [Skybridge](https://github.com/alpic-ai/skybridge) — Framework for building MCP Apps from React components. · area: ai-llm

## Worth learning next

- Building an MCP server in Node.js and adding an MCP App UI for one tool

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/mcp-apps-clearly-explained
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0ff0589e29e37c)
