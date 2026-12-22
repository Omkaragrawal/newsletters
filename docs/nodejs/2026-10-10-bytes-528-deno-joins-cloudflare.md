---
title: "Bytes: Deno Joins Cloudflare"
source: "Bytes"
date: 2026-10-10
topic: nodejs
tags: [deno, cloudflare-workers, javascript-runtimes, npm]
link: "https://bytes.dev/archives/528"
gmail_thread: "1a1220528bd498c8"
---

## Summary

Bytes #528 leads with Cloudflare acquiring Deno: the company was burning cash with little hope of another round, and Cloudflare wanted a credible self-hosting off-ramp to reassure enterprises worried about lock-in. Cool Bits cover vlt's smaller package metadata, Armin Ronacher on codemode for MCP tools, Next.js 16.4's `use cache` model, a personal agent protocol built on OAuth, and some frontend items.

## Key takeaways

- What the Deno deal means: workerd (the Workers runtime) is being rewritten in Rust, Durable Objects become self-hostable (building on Ry's celld project), and the Deno runtime keeps funded maintainers for at least the next year.
- Deno's contributions came mostly from company employees, so the acquisition settles whether it could survive as a community project, for now.
- vlt.io serves about 70% less package metadata than npmjs.org by trimming bloated "packuments", which shrinks install downloads.
- Codemode orchestrates MCP tools by letting the agent write code that calls them, saving tokens versus one tool call per step.
- Next.js 16.4 introduces a new programming model around the `use cache` directive to address App Router frustrations.

## Links

### The Main Thing

- [Deno joins Cloudflare](https://blog.cloudflare.com/deno-joins-cloudflare/) — Cloudflare's announcement of acquiring Deno, with plans for workerd and self-hosting. (not read: from issue text)
- [Bytes #511](https://bytes.dev/archives/511) — The August issue that read Ry's celld release as a pitch to Cloudflare. (not read: from issue text)
- [Bytes #493](https://bytes.dev/archives/493) — Earlier issue on ZIRP-era VC-backed open source projects running out of money. (not read: from issue text)

### Cool Bits

- [Registry metadata 70 percent smaller](https://www.vlt.io/blog/registry-metadata-70-percent-smaller) — Luke Karrys on how vlt cut package metadata size compared with the npm registry. (not read: from issue text)
- [Codemode](https://lucumr.pocoo.org/2026/10/6/codemode/) — Armin Ronacher explains orchestrating MCP tools via generated code to save tokens. (not read: from issue text)
- [Next.js 16.4](https://nextjs.org/blog/next-16-4) — Release introducing the `use cache`-based model for App Router. (not read: from issue text)
- [Introducing the Personal Agent Protocol](https://sierra.ai/blog/introducing-personal-agent-protocol) — Bret Taylor and Clay Bavor's protocol for personal agents built on OAuth. (not read: from issue text)
- [React exit animations](https://barvian.me/react-exit-animations) — A React trick for smoother exit animations. (not read: from issue text)

## Packages and tools

- [Deno](https://deno.com/) — JavaScript/TypeScript runtime, now part of Cloudflare. · area: runtime
- [workerd](https://github.com/cloudflare/workerd) — Open-source Cloudflare Workers runtime, being rewritten in Rust with first-class self-hosting. · area: runtime
- [vlt](https://www.vlt.io/) — JavaScript package manager and registry serving much smaller package metadata. · area: build-tooling
- [next](https://www.npmjs.com/package/next) — Next.js 16.4 adds a new caching programming model via `use cache`. · area: web-frameworks
- [React Native Skia](https://github.com/wcandillon/react-native-skia) — v3 adds a new GPU backend for cross-platform graphics. · area: frontend-ui
- [gss](https://www.gss-lang.dev/) — "GPU style sheets", a language for writing shaders in CSS syntax. · area: frontend-ui
- [solid-yield](https://github.com/devagrawal09/solid-yield) — Lets Solid.js apps use generator functions where every read is a `yield*`. · area: frontend-ui

## Worth learning next

- Durable Objects and what self-hostable workerd means for running Workers-style Node.js code outside Cloudflare.
- MCP codemode vs direct tool calls for agent cost.

## Source

- Issue on the web: https://bytes.dev/archives/528
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1220528bd498c8)
