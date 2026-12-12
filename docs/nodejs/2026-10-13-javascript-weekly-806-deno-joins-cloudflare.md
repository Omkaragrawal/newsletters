---
title: "Ryan Dahl: 'Why reimplement Node? It works.'"
source: "JavaScript Weekly"
date: 2026-10-13
topic: nodejs
tags: [javascript-weekly, nodejs, nodejs-releases, aws-lambda, security-releases, websockets]
link: "https://javascriptweekly.com/issues/806"
gmail_thread: "1a13660017e43516"
---

## Summary

JavaScript Weekly #806 leads with the Deno team joining Cloudflare: the runtime gets one final year of fixes, Deno Deploy shuts down in six months and JSR moves to Cloudflare, with Ryan Dahl conceding that Node compatibility made reimplementing Node pointless. For backend developers the more practical items are AWS Lambda Web Functions, which run an ordinary port-listening Node server (Express, Fastify, Hono) on Lambda without a handler rewrite, and Express 5.3.0, which closes five CVEs through patched dependencies. The issue also covers Bun 1.4.3's built-in type checker, Node.js 26.11 with a process timeout flag and node:sqlite virtual tables, H3 v2 and Hono 5 RC moving to web-standard Request/Response and ESM-only, and a fresh benchmark where Node 26 now gets close to C latency for WebSocket relaying.

## Key takeaways

- Deno as an independent runtime is winding down; teams on Deno Deploy have six months to migrate, and Node remains the safe default for server JavaScript.
- Lambda Web Functions let you deploy an existing Express or Fastify app to Lambda as-is, billed on active CPU time plus memory.
- Upgrade to Express 5.3.0: patched qs, proxy-addr and body-parser fix five CVEs.
- Node 26.11 adds `--process-timeout` to kill a process after a set time and virtual table support in `node:sqlite`.
- Server frameworks are converging on web-standard Request/Response (H3 v2, Hono 5) so one app can run on Node, Bun, Deno and Workers.
- Handlebars 4.7.10 fixes two critical JavaScript injection flaws reaching back to 3.0; check any server-side templating that uses it.
- A WebSocket relay benchmark found Node 26 ahead of Bun and Deno and near a C baseline, reversing an older result that was caused by a bug.

## Links

### Lead stories

- [Deno is joining Cloudflare](https://deno.com/blog/cloudflare) — The Deno team announces it is moving to Cloudflare to work on distributed app primitives built around Workers and celld. The Deno runtime gets one more year of support before it is retired, Deno Deploy runs for six more months, and customers get help migrating to Workers.
- [Friendship ended with Deno, now Node is my best friend](https://dbushell.com/2026/10/03/deno-to-node/) — David Bushell explains why he moved back to Node: its modern APIs and TypeScript support have caught up, he prefers pnpm for supply-chain safety, and his static site generator built about 15% faster after the switch.
- [workerd (celld)](https://workerd.dev/) — The celld site now redirects to workerd, the open-source Workers runtime, pitched as self-hosted, clustered Durable Objects backed by SQLite and a shared object store bucket, with notes on which Workers services are supported.
- [Deno is joining Cloudflare (Cloudflare blog)](https://blog.cloudflare.com/deno-joins-cloudflare/) — Cloudflare's side of the announcement: Ryan Dahl and Kenton Varda plan to merge workerd and celld so Workers and Durable Objects are easy to self-host and scale across many instances.
- [JSR](https://jsr.io/) — The open-source JavaScript registry that publishes TypeScript source, generates API docs and works with npm, pnpm, Deno and Bun; the issue notes it is moving onto Cloudflare's infrastructure.
- [Ryan Dahl on Hacker News](https://news.ycombinator.com/item?id=50023277) — The HN thread where Ryan Dahl says the move was a joint decision, that Deno never escaped the pull of Node compatibility, and that celld is where he now wants to put his effort; others discuss forking Deno.
- [JavaScript trademark campaign](https://javascript.tm/) — The Deno-led campaign page challenging Oracle's JavaScript trademark, asking for donations toward legal costs and petition signatures; the issue wonders what happens to the case now.
- [Bun v1.4.3](https://bun.com/blog/bun-v1.4.3) — Release post for `bun check`, a built-in TypeScript checker claimed to be 3x to 6.4x faster than tsc 7 that also plugs into run/test/build via `--check`, plus 67-89% less idle CPU, `Bun.FetchSession`, faster large `node:http` responses and a JavaScriptCore upgrade.

### In brief

- [Announcing AWS Lambda Web Functions](https://aws.amazon.com/blogs/aws/announcing-aws-lambda-web-functions-for-fast-consistent-web-app-performance-anywhere/) — AWS's launch post for running a normal HTTP server framework such as Express on Lambda without event handlers, with up to 128 concurrent requests per instance, CPU-time metering suited to I/O-heavy apps and multi-region deploys with latency routing.
- [Stack Overflow Developer Survey 2026](https://survey.stackoverflow.co/2026) — Results from about 30,000 respondents in 169 countries, covering falling job satisfaction, more freelancing, heavy daily AI use and language rankings.
- [Zod 4.6.6 compromised by malware? (HN)](https://news.ycombinator.com/item?id=50052814) — The thread that revived worries about a malicious commit pushed to the Zod repo, where commenters establish that no compromised version reached npm.
- [Zod v4.6.6 release](https://github.com/colinhacks/zod/releases/tag/v4.6.6) — The GitHub release page for Zod 4.6.6, listing ordinary fixes, performance and publishing changes; the page itself says nothing about the incident.
- [Zod maintainer's explanation (HN)](https://news.ycombinator.com/item?id=50057591) — Colin McDonnell explains the incident was weeks old, CI was never compromised and release workflows blocked the attacker's publish attempts; he reinstalled his OS and tightened release security.
- [Upcoming Next.js security update](https://nextjs.org/blog/upcoming-nextjs-security-update-october-2026) — Next.js pre-announces an out-of-band release on October 14 fixing two critical and one high severity vulnerabilities in upstream dependencies.

### Releases

- [TanStack Start 1.0](https://tanstack.com/blog/tanstack-start-1-0) — TanStack Start is declared stable for production, with React Server Components support, explicit APIs for where code runs and deployment integrations with Cloudflare, Netlify and Vercel.
- [Partytown](https://partytown.qwik.dev/) — Library that moves third-party scripts off the main thread into a Web Worker; the issue notes it reached 1.0 after five years in beta.
- [Introducing Marionette 5](https://marionettejs.com/news/introducing-marionette-5/) — The maintainer explains reviving Marionette with an independent core that keeps Views and Regions but no longer needs Backbone or jQuery, built largely with agent help, plus a smooth migration path.
- [Bootstrap 6 Alpha](https://blog.getbootstrap.com/2026/10/08/bootstrap-6-alpha/) — First alpha of Bootstrap 6: Sass modules, ESM-only JavaScript plugins, native elements like `<dialog>`, CSS variable token maps, prefixed utilities and a modern-browsers-only support policy.
- [Express 5.3.0](https://github.com/expressjs/express/releases/tag/v5.3.0) — Maintenance release that bumps `qs`, `proxy-addr` and `body-parser` to close five CVEs; worth upgrading.

### Articles and videos

- [WebSocket servers in JavaScript: Node.js, Bun and Deno in 2026](https://lemire.me/blog/2026/10/10/websocket-servers-in-javascript-node-js-bun-and-deno-in-2026/) — Daniel Lemire reruns a ping-pong WebSocket benchmark and finds Node 26 with uWebSockets.js fastest at about 49,000 round trips per second, ahead of Deno and Bun, with the same order using the `ws` package.
- [A simple WebSocket benchmark in JavaScript: Node.js versus Bun (2023)](https://lemire.me/blog/2023/11/25/a-simple-websocket-benchmark-in-javascript-node-js-versus-bun/) — The original 2023 post where Bun looked roughly twice as fast as Node at relaying messages, a result later traced to a bug in the Bun server.
- [This Website Is Now Made in Swift](https://sindresorhus.com/blog/swift-website) — Sindre Sorhus describes replacing Astro with a Swift site generator using SwiftUI-like components, styles as modifiers, typed CSS variables and compile-time checks that catch broken links.
- [sindresorhus.github.com source](https://github.com/sindresorhus/sindresorhus.github.com) — The repository for Sindre Sorhus's personal site, which Swift generates from Markdown content and static files using Elementary components, with a CI workflow that deploys it to GitHub Pages.
- [Tiny Apps with TinyJS](https://www.raymondcamden.com/2026/10/08/tiny-apps-with-tinyjs) — Raymond Camden scaffolds a small desktop app with TinyJS, shows how its txiki.js bridge reaches the filesystem and OS, and notes that CORS still applies unless you use TinyJS's own fetch.
- [TinyJS](https://tinyjs.app/) — Project site for TinyJS, which builds macOS, Windows and Linux desktop apps of around 6 MB using a txiki.js backend and the system webview, with CLI commands for new, dev and build.
- [Yet another way to invoke functions without parentheses](https://blog.ikaes.de/yet-another-way-to-invoke-functions-without-parentheses/) — Shows how abusing `Error.prepareStackTrace`, overridden `toString`/`valueOf` and prototype pollution can create and run arbitrary functions without any parentheses.
- [The Remix Way](https://sergiodxa.com/articles/the-remix-way) — Sergio Xalambrí reports on six months with Remix 3, where copying the framework's contract-based design led him to write 88 small packages for caching, sessions, routing, jobs and an MCP server.
- [A visual notation for React's parent and owner trees](https://julesblom.com/writing/react-visual-notation) — Proposes diagrams that show both which component renders another and which one owns it and passes props, to make component structure easier to grasp than code alone.
- [React Trees Playground](https://julesblom.com/react-trees) — Paste React code and see it drawn as parent and owner trees, covering context, memo, Suspense, error boundaries and portals; backed by an npm library.
- [Testing an iframe's postMessage handler](https://blog.master.dev/testing-an-iframes-postmessage-handler/) — Walks through attacks on a widget's `postMessage` listener (unknown origins, right origin but wrong source, malformed data) and how to validate origin, source and payload.

### Code and tools

- [OpenCode 2.0](https://anoma.ly/notes/opencode-2-0/) — The open coding agent gets a background server model, a rebuilt API, a code mode that lets models script tool calls, background agents, 80+ internal plugins and an SDK for embedding it.
- [Pi](https://github.com/earendil-works/pi) — MIT-licensed agent toolkit with a multi-provider LLM API, agent runtime, terminal UI library and a scriptable coding agent CLI.
- [OpenCode](https://opencode.ai/) — Home page of the open-source coding agent, which runs in the terminal, on desktop and mobile and through an SDK, connects to models from more than 200 providers, and supports plugins, custom agents and multiple sessions.
- [Tamagui 3](https://tamagui.dev/blog/version-three) — Tamagui 3 adds a native runtime that updates themes without re-renders, a stronger optimising compiler, React Strict DOM support and Tailwind-style props for shared web and native UI.
- [H3 v2](https://h3.dev/blog/v2) — H3 v2 is stable: a rewrite on web-standard Request/Response that runs on Node, Bun, Deno and Workers, with rou3 routing, middleware, plugins, route rules and typed handlers.
- [H3 migration guide](https://h3.dev/migration) — Moving from v1 to v2 needs Node 20.19+, explicit returns instead of response helpers, the built-in router and web-standard body and header handling.
- [Shaders is open source](https://shaders.com/updates/shaders-is-open-source) — Now redirects to the Shaders home page, a desktop app for designing WebGPU effects with a coding agent and exporting them as components for React, Vue, Svelte and Solid.
- [Shaders component reference](https://shaders.com/docs/components) — Catalogue of 200+ MIT-licensed WebGPU components (fills, materials, filters, transitions) composed inside a `<Shader>` element.
- [ascii.rest](https://ascii.rest/) — Collection of 245 animated ASCII art pieces in dependency-free TypeScript for React, Next.js, Astro or a single HTML tag.
- [Node.js 26.11.0 (Current)](https://nodejs.org/en/blog/release/v26.11.0) — Release notes listing new buffer helpers, HTTP header validation functions, perf hooks additions and Alpine Linux moving to tier 2; the issue highlights `--process-timeout` and `node:sqlite` virtual tables.
- [Migrating to Hono v5](https://hono.dev/docs/guides/migrating-to-v5) — Breaking changes in Hono 5: ESM only with Node 22.12+, runtime adapters in separate packages, changed return types and removed or deprecated APIs.
- [Handlebars 4.7.10](https://github.com/handlebars-lang/handlebars.js/releases/tag/v4.7.10) — Security release fixing two critical JavaScript injection flaws that affect versions back to 3.0.
- [he](https://github.com/mathiasbynens/he) — HTML entity encoder and decoder; 2.0 is its first release in eight years and moves to ESM with named exports.
- [React Aria 1.22](https://react-aria.adobe.com/releases/v1-22-0) — Release that introduces the Sheet component.
- [React Aria Sheet](https://react-aria.adobe.com/Sheet) — Docs for an accessible overlay that slides in from a screen edge, supports snap points and stacking, and can be swiped away.
- [pnpm 12.12](https://pnpm.io/blog/releases/12.12.0) — Point release of the pnpm package manager, listed without details in the issue.

### Elsewhere in the ecosystem

- [Fingerprints are the new cookies](https://royfish.dev/fingerprints-are-the-new-cookies) — Explains how device fingerprinting has replaced third-party cookies for tracking, how browsers differ in defending against it, and the limits of privacy browsers and extensions.
- [ts-rust](https://github.com/pingdotgg/ts-rust) — Theo Browne's experimental, agent-written Rust port of the Go TypeScript compiler, claiming matching output and about 2x faster checking but with known monorepo and memory issues.
- [Coinbase moving off React Native (LinkedIn)](https://www.linkedin.com/posts/adamawolf_senior-software-engineer-native-mobile-activity-7511201803389186048-JV6b) — Coinbase's mobile lead says its trading app is being rebuilt in Swift and Kotlin because AI coding agents make building each feature twice cheap enough.
- [klattsch engine is free software](https://crashunited.itch.io/klattsch/devlog/1580425/klattsch-engine-is-free-software-put-it-in-your-game) — The retro speech synthesiser behind the klattsch app is an MIT npm package taking ARPABET phonemes, usable in real time on the web via AudioWorklet or to bake WAV files.
- [Kiesel](https://kiesel.dev/) — Home page of Linus Groh's Zig-based JavaScript engine, still a work in progress.
- [Kiesel Devlog #15: Release 0.4.0](https://linus.dev/posts/kiesel-devlog-15/) — Kiesel 0.4.0 moves to Zig 0.17, adds iterator helpers and the await dictionary proposal, improves inline caches and runs on SerenityOS; the issue notes it now passes 94.7% of test262.

## Packages and tools

- [Deno](https://deno.com/) — Secure TypeScript-first JavaScript runtime; the team is joining Cloudflare, with one final year of fixes and Deno Deploy closing in six months. · area: runtime
- [workerd](https://github.com/cloudflare/workerd) — Open-source Cloudflare Workers runtime that celld is being folded into so Durable Objects can be self-hosted. · area: runtime
- [JSR](https://jsr.io/) — TypeScript-native JavaScript package registry, moving to Cloudflare infrastructure. · area: build-tooling
- [Bun](https://bun.com/) — All-in-one JavaScript runtime and toolkit; 1.4.3 adds the `bun check` type checker and cuts idle CPU. · area: runtime
- [AWS Lambda Web Functions](https://aws.amazon.com/lambda/) — New Lambda mode that runs a port-listening Express, Fastify or Hono server unchanged, billed on active CPU and memory. · area: devops-infra
- [zod](https://www.npmjs.com/package/zod) — TypeScript-first schema validation; no malicious release reached npm despite a compromised repo commit in September. · area: data-validation
- [next](https://www.npmjs.com/package/next) — React full-stack framework; an out-of-band security release was announced for October 14. · area: web-frameworks
- [@tanstack/react-start](https://www.npmjs.com/package/@tanstack/react-start) — TanStack Start full-stack framework for React and Solid, now 1.0 stable. · area: web-frameworks
- [@qwik.dev/partytown](https://www.npmjs.com/package/@qwik.dev/partytown) — Runs third-party scripts in a Web Worker; 1.0 after five years of beta. · area: frontend-ui
- [backbone.marionette](https://www.npmjs.com/package/backbone.marionette) — Backbone-era app framework; v5 has a core free of Backbone, jQuery and Underscore. · area: frontend-ui
- [bootstrap](https://www.npmjs.com/package/bootstrap) — CSS and component framework; 6.0 alpha with ESM-only JS plugins and modern CSS. · area: frontend-ui
- [express](https://www.npmjs.com/package/express) — Node.js web framework; 5.3.0 patches `qs`, `proxy-addr` and `body-parser` to close five CVEs. · area: web-frameworks
- [uWebSockets.js](https://github.com/uNetworking/uWebSockets.js) — Native-backed WebSocket and HTTP server for Node, used in the fastest Node result of the WebSocket benchmark. · area: http-networking
- [ws](https://www.npmjs.com/package/ws) — Popular pure-JS WebSocket library for Node, used as the second benchmark configuration. · area: http-networking
- [TinyJS](https://tinyjs.app/) — Builds ~6 MB desktop apps with a txiki.js backend and the system webview, an Electron alternative. · area: cli-terminal
- [txiki.js](https://github.com/saghul/txiki.js) — Small JavaScript runtime used as the TinyJS backend for filesystem and OS access. · area: runtime
- [remix](https://www.npmjs.com/package/remix) — Remix 3, the post-React full-stack web framework discussed in the six-months review. · area: web-frameworks
- [react-parent-owner-trees](https://www.npmjs.com/package/react-parent-owner-trees) — Library behind the React Trees playground that draws parent and owner trees from React code. · area: frontend-ui
- [OpenCode](https://opencode.ai/) — Open-source agentic coding app built on Bun; 2.0 adds background subagents, code mode for MCP tool calls and an SDK. · area: ai-llm
- [Pi](https://github.com/earendil-works/pi) — Agent toolkit with a multi-provider LLM API, agent runtime, TUI library and coding agent CLI. · area: ai-llm
- [tamagui](https://www.npmjs.com/package/tamagui) — Shared React and React Native UI kit with an optimising compiler; v3 adds Tailwind-style props and React Strict DOM. · area: frontend-ui
- [h3](https://www.npmjs.com/package/h3) — Minimal HTTP framework behind Nitro and Nuxt; v2 is stable, rebuilt on web-standard Request/Response for every runtime. · area: web-frameworks
- [rou3](https://www.npmjs.com/package/rou3) — Lightweight router used by H3 v2 for URLPattern-like routes. · area: web-frameworks
- [shaders](https://www.npmjs.com/package/shaders) — 190+ WebGPU effect components for React, Vue, Svelte, Solid and plain JS, now MIT licensed. · area: frontend-ui
- [ascii.rest](https://ascii.rest/) — 245 animated ASCII art pieces for web pages, dependency-free TypeScript. · area: frontend-ui
- [Node.js](https://nodejs.org/) — v26.11.0 adds `--process-timeout` and virtual tables in `node:sqlite`. · area: runtime
- [hono](https://www.npmjs.com/package/hono) — Web-standards server framework; 5.0 RC goes ESM-only and moves runtime adapters into separate packages. · area: web-frameworks
- [handlebars](https://www.npmjs.com/package/handlebars) — Templating library; 4.7.10 fixes two critical JavaScript injection flaws reaching back to 3.0. · area: security
- [he](https://www.npmjs.com/package/he) — HTML entity encoder/decoder; 2.0 is ESM with named exports, first release in eight years. · area: utilities
- [react-aria-components](https://www.npmjs.com/package/react-aria-components) — Adobe's accessible React components; 1.22 adds a Sheet component. · area: frontend-ui
- [pnpm](https://www.npmjs.com/package/pnpm) — Fast, disk-efficient package manager; 12.12 released. · area: build-tooling
- [ts-rust](https://github.com/pingdotgg/ts-rust) — Very experimental agent-built Rust port of the TypeScript 7 compiler. · area: build-tooling
- [klattsch](https://www.npmjs.com/package/klattsch) — Retro formant speech synthesiser for the web and Node.js. · area: utilities
- [Kiesel](https://kiesel.dev/) — Zig-based JavaScript engine; v0.4.0 passes 94.7% of test262. · area: runtime

## Worth learning next

- Try deploying a small Express or Fastify service as a Lambda Web Function and compare cold starts and cost with a container on ECS or Kubernetes.
- Audit your Node services for Express and Handlebars versions and add dependency CVE checks to CI.

## Source

- Issue on the web: https://javascriptweekly.com/issues/806
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a13660017e43516)
