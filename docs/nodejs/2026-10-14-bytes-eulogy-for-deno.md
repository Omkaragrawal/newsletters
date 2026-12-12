---
title: "Bytes: A Eulogy for Deno"
source: "Bytes"
date: 2026-10-14
topic: nodejs
tags: [bytes, nodejs, javascript-ecosystem, typescript]
link: "https://bytes.dev/archives/529"
gmail_thread: "1a13b15a9f156e30"
---

## Summary

Bytes #529 marks the end of Deno as an independent runtime after the team joined Cloudflare, and looks at what it left behind for the JavaScript ecosystem. Deno pushed scoped runtime permissions (which fed into Node's opt-in permission model), browser-standard server APIs like fetch and Web Streams through WinterCG, and running TypeScript without a build step, all of which Node and Bun now offer. Its early stance against npm and centralised packages faded as it chased Node compatibility. The rest of the issue is short links: mise auto-updating dev tools, OpenCode 2.0, TanStack Start 1.0, and a post on leaky-bucket algorithms.

## Key takeaways

- Deno's runtime is winding down; its main ideas live on in Node and Bun.
- Node's permission model, now stable, came partly from Deno's deny-by-default permissions for network and file access.
- Web-standard APIs on the server (fetch, Request/Response, Web Streams) make code more portable across Node, Bun and edge runtimes.
- Native TypeScript execution without a separate build has become an expected runtime feature.
- Spot-the-bug reminder: `Array.prototype.push` returns the new length, not the array, so `array.push(x).sort()` throws.

## Links

### The Main Thing

- [Deno is joining Cloudflare](https://deno.com/blog/cloudflare) — Deno's own announcement that the team moved to Cloudflare in October 2026. The runtime gets one more year of support and stays open source, Deno Deploy runs for six more months with help migrating to Workers, and the plan is to build on Workers and Durable Objects instead.
- [10 Things I Regret About Node.js (Ryan Dahl, JSConf EU)](https://www.youtube.com/watch?v=M3BM9TB-8yA) — The 2018 talk where Node's creator lists his design regrets (dropping promises, weak security, the build system, package.json and module resolution) and introduces Deno as the fix: secure by default, simpler modules and built-in TypeScript.

### Cool Bits

- [mise: automatic tool updates](https://mise.jdx.dev/dev-tools/#automatic-tool-updates) — The mise dev-tools docs: declare Node, Python, Go and other tool versions per project in `mise.toml`, install and run them, and now let mise check for and install newer versions on a configurable schedule.
- [Building a swipeable Sheet (React Aria)](https://react-aria.adobe.com/blog/sheet) — How Adobe built React Aria's new Sheet overlay with swipe-to-dismiss, snap points, stacking and keyboard handling, driven almost entirely by CSS scroll snapping and view timelines for native-feeling performance.
- [What today's software owes to Bronze Age clocks (leaky buckets)](https://planetscale.com/blog/leaky-buckets-in-software-explained) — PlanetScale explains the leaky bucket as an admission-control meter, traces it from water clocks to API rate limits such as Shopify's GraphQL cost model, and shows how it underpins their Postgres Database Traffic Control.
- [Base UI v1.9.0 release notes](https://base-ui.com/react/overview/releases/v1-9-0) — A broad fix release for the headless React component library: new `CssVariables` and `DataAttributes` exports plus many focus, animation and state fixes across Accordion, Combobox, Drawer, Menu, Dialog and others.
- [OpenCode 2.0](https://anoma.ly/notes/opencode-2-0/) — The coding agent's major release: a background client/server model shared by TUI, web and desktop, a redesigned API and SDK, Code Mode for tool use, background tasks, and a plugin system with 80+ plugins; 1.x plugins need changes.
- [Muse Wonder (Meta AI Research)](https://research.meta.ai/blog/muse-wonder) — Meta introduces the Muse Wonder frontier models for personal and work agents, with Active Memory and Active Focus features, availability on the Meta Model API, and strong claimed benchmark results in coding and long tasks.
- [Tov](https://github.com/richiemcilroy/Tov) — An early (0.0.1) TypeScript-like language aimed at coding agents that compiles to small native binaries; the author's own benchmarks claim it beats Node and Bun with much lower memory use.
- [TanStack Start 1.0 is stable](https://tanstack.com/blog/tanstack-start-1-0) — Tanner Linsley announces the production-ready 1.0 of the full-stack React framework, stressing that it keeps a familiar app model while adding server rendering and end-to-end type safety you can adopt gradually.

## Packages and tools

- [Deno](https://github.com/denoland/deno) — Secure-by-default JavaScript/TypeScript runtime; development is ending after the team joined Cloudflare, with one more year of support. · area: runtime
- [Node.js](https://nodejs.org/) — JavaScript runtime that adopted ideas Deno pushed: a stable opt-in permission model, web-standard APIs and native TypeScript execution. · area: runtime
- [Bun](https://bun.sh/) — JavaScript runtime and toolkit that also runs TypeScript without a build step. · area: runtime
- [left-pad](https://www.npmjs.com/package/left-pad) — The tiny string-padding package that became the symbol of npm micro-dependencies, which Deno's standard library aimed to avoid. · area: utilities
- [mise](https://mise.jdx.dev/) — Polyglot dev tool version manager and task runner; the new release can keep installed tools up to date automatically. · area: cli-terminal
- [react-aria-components](https://www.npmjs.com/package/react-aria-components) — Adobe's accessible React component library; adds a swipeable Sheet with snap points and stacking. · area: frontend-ui
- [Base UI](https://base-ui.com/) — Unstyled, accessible React components; v1.9.0 adds `CssVariables`/`DataAttributes` exports and many component fixes. · area: frontend-ui
- [OpenCode](https://anoma.ly/notes/opencode-2-0/) — Open-source terminal coding agent; 2.0 brings a new API and SDK, Code Mode, background tasks and plugins. · area: ai-llm
- [Tov](https://github.com/richiemcilroy/Tov) — Experimental TypeScript-shaped language for coding agents that compiles to native binaries. · area: build-tooling
- [@tanstack/react-start](https://www.npmjs.com/package/@tanstack/react-start) — TanStack Start full-stack React framework; reached stable 1.0. · area: web-frameworks

## Worth learning next

- Try Node's permission model (`--permission` with file system and network allow-lists) on a small service to see what it blocks.
- Read up on leaky bucket versus token bucket rate limiting and implement one as Express or Fastify middleware.

## Source

- Issue on the web: https://bytes.dev/archives/529
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a13b15a9f156e30)
