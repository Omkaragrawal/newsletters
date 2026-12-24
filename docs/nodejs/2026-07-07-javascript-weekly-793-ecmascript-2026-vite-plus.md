---
title: "What's new in ECMAScript 2026 (and usable today)"
source: "JavaScript Weekly"
date: 2026-07-07
topic: nodejs
tags: [javascript, ecmascript, vite, build-tooling, typescript, mcp]
link: "https://javascriptweekly.com/issues/793"
gmail_thread: "19f3dadee343671b"
---

## Summary

JavaScript Weekly #793. The lead items are the Vite+ beta (Vite, Vitest, Oxlint and friends behind one `vp` command, now MIT-licensed) and a round-up of what made the approved ECMAScript 2026 spec, almost all of it already shipping in browsers and runtimes. Also: a TC39 proposal for a standard `code` property on Error, releases (vinext 1.0 beta, webpack-dev-server 6, npm 11.18, pnpm 11.10), articles on working with AI, Electron bundle cutting and hydration strategies, new libraries (Wordgard, Meta's Astryx design system, Upyo), a Safari MCP server for agents, and PGlite passing 10M weekly downloads.

## Key takeaways

- ES2026 features such as `Array.fromAsync` and native `Uint8Array` Base64/Hex conversion are already in browsers and runtimes; the one gap noted is `Math.sumPrecise` in Node.
- A TC39 proposal would standardise the `code` property on Error, which Node has used by convention for years (champion: James Snell).
- Vite+ unifies dev server, tests, lint, formatting and bundling under `vp`; it was planned as a commercial product but was open-sourced under MIT.
- webpack-dev-server 6.0 moves to Express 5 and native ESM.
- Medal cut an Electron frontend bundle from 40MB+ to 2.7MB with Vite, Rolldown, code splitting and aggressive dead-code elimination.
- Upyo gives one type-safe API for sending email over SMTP or HTTP providers (SendGrid, SES) from Node, Deno, Bun or edge runtimes.
- Safari Technology Preview adds an MCP server so agents can drive and debug a real Safari window.

## Links

### Top stories

- [Vite+ beta: a web dev toolchain behind one command](https://voidzero.dev/posts/announcing-vite-plus-beta) — VoidZero's unified toolchain combining Vite, Vitest, Oxlint and others behind the `vp` command. (not read: fetch limit)
- [What's new in ECMAScript 2026](https://pawelgrzybek.com/whats-new-in-ecmascript-2026/) — Pawel Grzybek's tour of ES2026 additions with examples, from `Array.fromAsync` to Uint8Array Base64/Hex. (not read: fetch limit)
- [ECMA-262 (ECMAScript 2026 spec)](https://ecma-international.org/publications-and-standards/standards/ecma-262/) — The approved 876-page language specification. (not read: fetch limit)

### In brief

- [js1024 2026](https://js1024.fun/#2026) — Annual 1KB JavaScript code-golf contest, theme "dreaming". (not read: fetch limit)
- [TC39 proposal: Error code property](https://github.com/tc39/proposal-error-code-property) — Proposal to standardise `error.code`, long a Node convention. (not read: fetch limit)

### Releases

- [vinext 1.0 beta](https://github.com/cloudflare/vinext) — Cloudflare's Vite plugin that reimplements Next.js's API surface. (not read: fetch limit)
- [webpack-dev-server 6.0](https://github.com/webpack/webpack-dev-server/releases/tag/v6.0.0) — Upgrades to Express 5 and native ESM. (not read: fetch limit)
- [npm 11.18.0](https://github.com/npm/cli/releases/tag/v11.18.0) — npm CLI release. (not read: fetch limit)
- [pnpm 11.10](https://pnpm.io/blog/releases/11.10) — pnpm release notes. (not read: fetch limit)

### Articles and videos

- [Working with AI: a concrete example](https://htmx.org/essays/working-with-ai/) — The htmx creator walks through using Claude to investigate a bug report and reflects on AI as an older developer. (not read: fetch limit)
- [How Medal cut its Electron frontend bundle from 40MB to 2.7MB](https://medal.tv/blog/posts/w-key-in-frontend-synergizing-technology-and-product) — Bundle slimming with Vite, Rolldown, code splitting and dead-code elimination. (not read: fetch limit)
- [A guide to hydration and rendering strategies](https://neciudan.dev/hydration-and-rendering-strategies) — Compares SSR, streaming, islands, resumability and React Server Components. (not read: fetch limit)
- [WebGL without a GPU](https://microlink.io/blog/webgl-without-a-gpu) — Tips for testing and screenshotting WebGL content on GPU-less machines. (not read: fetch limit)
- [Understanding TypeScript's distributive conditional types](https://tejasbubane.github.io/posts/2026-07-04-typescript-distributive-union-types/) — How conditional types distribute over unions. (not read: fetch limit)
- [Things you no longer need JavaScript for](https://aarontgrogg.github.io/NoLoJS/) — Catalogue of patterns modern HTML and CSS handle alone. (not read: fetch limit)

### Elsewhere in the ecosystem

- [Introducing the Safari MCP server for web developers](https://webkit.org/blog/18136/introducing-the-safari-mcp-server-for-web-developers/) — Safari preview ships an MCP server that lets agents connect to a Safari window to debug and emulate users. (not read: fetch limit)
- [shadcn/ui changelog](https://ui.shadcn.com/docs/changelog) — shadcn/ui now defaults to Base UI instead of Radix for new projects. (not read: fetch limit)
- [PGlite reaches 10 million weekly downloads](https://electric.ax/blog/2026/06/25/pglite-reaches-10-million-weekly-downloads) — The WebAssembly Postgres build's use cases and getting started. (not read: fetch limit)
- [Commit History](https://commit-history.com/) — Charts a GitHub user's commits over time, e.g. for a profile README. (not read: fetch limit)

## Packages and tools

- [Vite+](https://voidzero.dev/posts/announcing-vite-plus-beta) — Unified `vp` toolchain for dev, test, lint, format and build; now MIT. · area: build-tooling
- [vite](https://www.npmjs.com/package/vite) — Frontend build tool and dev server underlying Vite+. · area: build-tooling
- [vinext](https://github.com/cloudflare/vinext) — Vite plugin reimplementing Next.js APIs; 1.0 beta. · area: web-frameworks
- [webpack-dev-server](https://www.npmjs.com/package/webpack-dev-server) — v6.0 moves to Express 5 and native ESM. · area: build-tooling
- [dependency-cruiser](https://www.npmjs.com/package/dependency-cruiser) — Validates and graphs project dependencies; v18.0. · area: build-tooling
- [npm](https://www.npmjs.com/package/npm) — Package manager CLI; 11.18.0. · area: build-tooling
- [pnpm](https://www.npmjs.com/package/pnpm) — Package manager; 11.10. · area: build-tooling
- [htmx](https://www.npmjs.com/package/htmx.org) — Hypermedia library whose author wrote the AI essay. · area: frontend-ui
- [Wordgard](https://wordgard.net/) — New modular rich text editor with collaborative editing from ProseMirror's creator. · area: frontend-ui
- [Astryx](https://astryx.atmeta.com/) — Meta's open-sourced design system: 150+ React components, theming, dark mode, CLI. · area: frontend-ui
- [driver.js](https://www.npmjs.com/package/driver.js) — In-app tours, highlights and contextual help; v1.6. · area: frontend-ui
- [Upyo](https://upyo.org/) — Cross-runtime, type-safe email sending over SMTP or HTTP providers; v0.5. · area: utilities
- [eslint-plugin-perfectionist](https://www.npmjs.com/package/eslint-plugin-perfectionist) — Sorts objects, imports and types; v5.10. · area: build-tooling
- [tinybase](https://www.npmjs.com/package/tinybase) — Reactive data store and sync engine; v9.0 stability release. · area: databases-orms
- [wavesurfer.js](https://www.npmjs.com/package/wavesurfer.js) — Interactive audio waveform rendering; 7.12.10. · area: frontend-ui
- [@vis.gl/react-google-maps](https://www.npmjs.com/package/@vis.gl/react-google-maps) — Google Maps as a React component; v1.9. · area: frontend-ui
- [PocketJS](https://pocketjs.dev/) — JS VM plus Vue Vapor and Solid UI in an 8MB memory budget; runs on the PSP, WASM and macOS. · area: runtime
- [@electric-sql/pglite](https://www.npmjs.com/package/@electric-sql/pglite) — Postgres compiled to WebAssembly for JS environments. · area: databases-orms
- [Base UI](https://base-ui.com/) — Unstyled React components, now shadcn/ui's default. · area: frontend-ui
- [Safari MCP server](https://webkit.org/blog/18136/introducing-the-safari-mcp-server-for-web-developers/) — Lets coding agents drive Safari for debugging. · area: ai-llm

## Worth learning next

- Try `Array.fromAsync` and Uint8Array Base64/Hex in a Node.js service, and check which ES2026 features your Node version supports.
- Look at Upyo or a similar abstraction to keep email providers swappable in a Node backend.

## Source

- Issue on the web: https://javascriptweekly.com/issues/793
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f3dadee343671b)
