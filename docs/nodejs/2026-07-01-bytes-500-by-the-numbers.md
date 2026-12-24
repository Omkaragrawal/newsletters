---
title: "Bytes #500: By the numbers"
source: "Bytes"
date: 2026-07-01
topic: nodejs
tags: [bytes, javascript, nextjs, turbopack, mcp, frontend]
link: "https://bytes.dev/archives/500"
gmail_thread: "19f1e90badc32068"
---

## Summary

Bytes' 500th issue is mostly a look back: the main story counts what the newsletter has covered (the web platform 115 times, React 71, AI and agents 42, TypeScript and bundlers 32) and lists its 4,694 Cool Bits, with TkDodo the most-featured author. The Cool Bits section has the news: Turbopack improvements in Next.js 16.3, a CSS-only "just right" select height trick from Jake Archibald, an Rspress link checker, Meta's open-source Astryx design system, Docker support in Vercel Functions, Kubernetes ported to the browser, agent skills for visuals, an official X MCP server, and Claude Sonnet 5.

## Key takeaways

- Next.js 16.3's Turbopack update cuts memory use, improves file-system caching and shrinks its runtime size.
- Vercel Functions now accept a Dockerfile, so container-based services can deploy there without rewriting for its runtime.
- Rspress can fail the build on broken markdown links and anchors, a cheap guard for docs sites.
- Meta open-sourced Astryx, a design system it says is used by about 13,000 internal apps and is built to work well with agents.
- X now has an official MCP server, making the platform scriptable from agents (at X's API prices).

## Links

### Cool Bits

- [Bytes #500 web archive](https://bytes.dev/archives/500) — The issue on the web. (not read: fetch limit)
- [Next.js 16.3: Turbopack](https://nextjs.org/blog/next-16-3-turbopack) — Turbopack gets lower memory use, better file-system caching and a smaller runtime. (not read: fetch limit)
- [Goldilocks select height](https://jakearchibald.com/2026/goldilocks-select-height/) — Jake Archibald builds a custom select picker that is neither too tall nor too short using a stack of newer CSS features. (not read: fetch limit)
- [Rspress markdown link check](https://rspress.rs/api/config/config-build#markdownlinkcheckanchors) — Rspress build option that checks markdown links and anchors so docs don't ship broken links. (not read: fetch limit)
- [Introducing Astryx](https://astryx.atmeta.com/blog/introducing-astryx) — Meta's open-source, agent-friendly design system. (not read: fetch limit)
- [Bring your Dockerfile to Vercel Functions](https://vercel.com/changelog/bring-your-dockerfile-to-vercel-functions) — Vercel Functions can now be deployed from Docker images. (not read: fetch limit)
- [I ported Kubernetes to the browser](https://ngrok.com/blog/i-ported-kubernetes-to-the-browser) — Sam Rose at ngrok runs Kubernetes inside a browser. (not read: fetch limit)
- [Builder.io skills](https://github.com/BuilderIO/skills) — A set of agent skills for producing visuals for plans, PR reviews and more. (not read: fetch limit)
- [X MCP server](https://docs.x.com/tools/mcp) — Official MCP server for the X platform API. (not read: fetch limit)
- [Claude Sonnet 5](https://www.anthropic.com/news/claude-sonnet-5) — Anthropic's announcement of the Sonnet 5 model. (not read: fetch limit)
- [TkDodo's blog](https://tkdodo.eu/blog) — The all-time most-featured author in Bytes' Cool Bits. (not read: fetch limit)

## Packages and tools

- [next](https://www.npmjs.com/package/next) — Next.js 16.3 improves Turbopack memory, caching and runtime size. · area: web-frameworks
- [Rspress](https://github.com/web-infra-dev/rspress) — Static docs site generator; adds markdown link and anchor checking. · area: build-tooling
- [Astryx](https://astryx.atmeta.com/) — Meta's open-source, agent-friendly design system. · area: frontend-ui
- [Vercel Functions](https://vercel.com/docs/functions) — Serverless functions; now deployable from a Dockerfile. · area: devops-infra
- [Builder.io skills](https://github.com/BuilderIO/skills) — Agent skills that generate visuals for plans and PR reviews. · area: ai-llm
- [X MCP server](https://docs.x.com/tools/mcp) — Official MCP server for X's API. · area: ai-llm
- [Sentry](https://sentry.io) — Error monitoring (sponsor workshops on traces and the Sentry MCP). · area: observability

## Worth learning next

- Deploying a containerised Node.js API to a serverless platform that accepts Docker images, and what changes for cold starts.
- Adding link checking to a docs build (useful for this knowledge base's MkDocs site too).

## Source

- Issue on the web: https://bytes.dev/archives/500
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f1e90badc32068)
