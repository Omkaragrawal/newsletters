---
title: "This week on How I AI: The internal AI tool that's transforming how Stripe designs products"
source: "Lenny's Newsletter (How I AI)"
date: 2026-05-04
topic: llm-usage
tags: [ai-prototyping, design-systems, cursor, mcp, context-management]
link: "https://www.lennysnewsletter.com/p/this-week-on-how-i-ai-the-internal"
gmail_thread: "19df389b2873d323"
---

## Summary

How I AI episode with Owen Williams, a design manager at Stripe who built Protodash, an internal AI prototyping tool that turns Stripe's Sail design system into clickable, production-quality prototypes. It began as Cursor rules, bundled React components and an MCP server for Sail, needing only `npm run dev`, and grew into a browser-based platform with a design-review mode. The episode covers why generic AI design tools produce off-brand "blurple slop", why PMs became as heavy users as designers, how prototyping in code with data exposes edge cases Figma can't, and Owen's rules for working with AI.

## Key takeaways

- Teach the AI your design system explicitly: Protodash's Cursor rules say to check the Sail MCP server whenever a Figma link is pasted and never to invent components if the server is unavailable. Rules like these come from months of fixing failure cases.
- Generic tools like v0 produce uncanny Tailwind prototypes (wrong nav, fonts and components) because they don't know your components; feeding the real component library is what makes output look like your product.
- Prototyping in code with data lets you flip between states that are painful in Figma: zero state, one transaction a day, half a million in volume, startup versus enterprise.
- Internal tools pay off most when they mirror company rituals: Protodash's review mode copies Stripe's doc-table feedback habit, adds AI summaries of comments and sends fixes straight to the AI.
- Avoid sunk cost with agents: be specific in the first prompt, and when you feel like swearing at it, run `/clear` and start a fresh context instead of pushing on.
- PMs using the tool improved designer-PM work: conversations moved from "should we staff a designer?" to critiquing an actual prototype.

## Links

- [Stripe's Owen Williams on killing "blurple slop" with an internal prototyping studio (ChatPRD)](https://www.chatprd.ai/how-i-ai/stripe-owen-williams-on-buildling-internal-prototyping-studio) — Written recap of the episode and Protodash's evolution. (not read: fetch limit)
- [How to connect a design system to an AI code editor for high-fidelity prototypes](https://www.chatprd.ai/how-i-ai/workflows/how-to-connect-a-design-system-to-an-ai-code-editor-for-high-fidelity-prototypes) — Step-by-step workflow for bundling components, an MCP server and editor rules so the AI builds from your design system. (not read: fetch limit)
- [Streamline design reviews with an AI-powered prototyping studio](https://www.chatprd.ai/how-i-ai/workflows/streamline-design-reviews-with-an-ai-powered-prototyping-studio) — Workflow for commenting on prototypes, summarising feedback with AI and sending fixes back to the agent. (not read: fetch limit)
- [Build a personal AI app to track purchases and user manuals](https://www.chatprd.ai/how-i-ai/workflows/build-a-personal-ai-app-to-track-purchases-and-user-manuals) — A side workflow from the episode for a personal app that stores purchases and their manuals. (not read: fetch limit)

## Packages and tools

- [Cursor](https://cursor.com) — AI code editor whose rules files formed Protodash's first version. · area: ai-llm
- [v0](https://v0.app) — Vercel's AI UI generator, cited as producing generic Tailwind prototypes. · area: frontend-ui
- [Figma](https://www.figma.com) — Design tool whose links trigger the Sail MCP lookup. · area: frontend-ui
- [Claude](https://claude.ai) — Used by designers to learn terminal and Git basics on demand. · area: ai-llm

## Worth learning next

- Writing editor rules (Cursor rules or CLAUDE.md) that force an agent to use internal libraries and fail loudly when a tool is missing.
- Building an MCP server that exposes an internal component or API catalogue to coding agents.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/this-week-on-how-i-ai-the-internal
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19df389b2873d323)
