---
title: "JavaScript Weekly #788: How to vet an npm package in 2026"
source: "JavaScript Weekly"
date: 2026-06-03
topic: nodejs
tags: [npm, supply-chain-security, dependency-management, typescript, node-releases, digest]
link: "https://javascriptweekly.com/issues/788"
gmail_thread: "19e899ef6dda9ac0"
---

## Summary

The issue leads with Hocuspocus 4, a Yjs collaboration backend that now also runs on Cloudflare Workers, and a 2026 checklist for vetting npm packages. In brief: date-fns turns "Temporal-first", another Shai-Hulud wave backdoors Red Hat npm packages, and npm 11.16 adds an advisory-only allowScripts install-script policy. Releases include Ember 7.0, Node.js 26.3.0, Astro 6.4, pnpm 11.5 and ESLint 10.4.1. Articles cover reviewing PRs with several AI models, TypeScript tips, intentional render-blocking scripts, tsgo memory use, missing tail-call optimisation, Sentry's CMS removal and VS Code agent hooks.

## Key takeaways

- The three npm checks to always run: do you really need the package, does it have provenance that matches its repo and commit, and does it ship unexplained preinstall or postinstall scripts (`npm view <pkg>@<ver> scripts --json`, `npm audit signatures`).
- Trust a package's publish pipeline when it uses `npm publish --provenance` with `id-token: write` and no long-lived `NPM_TOKEN`, and pins CI actions to full commit SHAs rather than `@v3` or `@main`.
- npm 11.16's `allowScripts` field records which dependency install scripts you've reviewed (`npm approve-scripts`, `npm deny-scripts`), but for now it only warns; scripts still run.
- The latest Shai-Hulud variant used a preinstall script in `@redhat-cloud-services` packages to steal GitHub Actions and npm tokens, cloud, Kubernetes and Vault credentials and SSH keys.
- Node.js 26.3.0 raises the default `Buffer.poolSize` to 64 KiB, adds an `httpValidation` option and a `permission.drop` API, demotes macOS x64 to tier 2 and adds QUIC hostname verification, idle timeouts and rate limiting.
- Tail-recursive JavaScript still overflows the stack in V8, SpiderMonkey and JavaScriptCore; use loops or trampolines when depth depends on input.
- Running several models (a Claude subagent, Codex, Cursor Bugbot) over one PR, then ranking and verifying their findings by severity, is a way to use AI to write better code more slowly.

## Links

- [Hocuspocus overview](https://tiptap.dev/docs/hocuspocus/getting-started/overview) — Tiptap's open-source Yjs collaboration suite built around a WebSocket server; v4 adds Cloudflare Workers to Node, Bun and Deno.
- [How to evaluate an npm package: 2026 edition](https://blog.gaborkoos.com/posts/2026-05-29-How-to-Evaluate-an-npm-Package-2026-Edition/) — A scorecard covering need, maintenance, provenance and signatures, install scripts, real CI with coverage thresholds, typed exports, a security policy and slopsquatting checks for AI-suggested packages.

### In brief

- [You don't need date-fns](https://date-fns.org/you-dont-need-date-fns) — date-fns's page on its move to being a Temporal-first library. (not read: fetch limit)
- [date-fns v4.4.0](https://github.com/date-fns/date-fns/releases/tag/v4.4.0) — Leaner current release. (not read: fetch limit)
- [date-fns v5.0.0-alpha.0](https://github.com/date-fns/date-fns/releases/tag/v5.0.0-alpha.0) — First alpha of the Temporal-shaped v5. (not read: fetch limit)
- [Mini Shai-Hulud campaign hits Red Hat Cloud Services npm packages](https://socket.dev/blog/mini-shai-hulud-campaign-hits-red-hat-cloud-services-npm-packages) — Socket's write-up: a preinstall script in `@redhat-cloud-services` packages exfiltrates CI, npm, cloud, Kubernetes, Vault, SSH and Git secrets, encrypted.
- [Dozens of Red Hat packages backdoored through its official npm channel](https://arstechnica.com/security/2026/06/dozens-of-red-hat-packages-backdoored-through-its-offical-npm-channel/) — Ars Technica's report on the same compromise. (not read: failed)
- [npm CLI v11.16.0](https://github.com/npm/cli/releases/tag/v11.16.0) — Release with the first, advisory-only install-script policy. (not read: fetch limit)
- [npm/cli PR #9360: allowScripts](https://github.com/npm/cli/pull/9360) — Phase 1 of the install-scripts RFC: an `allowScripts` field in package.json managed by `npm approve-scripts` and `npm deny-scripts`; strict modes are no-ops for now.
- [What's new in Svelte: June 2026](https://svelte.dev/blog/whats-new-in-svelte-june-2026) — The Svelte team's monthly update. (not read: fetch limit)

### Releases

- [Ember 7.0](https://blog.emberjs.com/ember-released-7-0/) — Major release that removes deprecated features, with a roundup of changes since 6.0. (not read: fetch limit)
- [Node.js 26.3.0](https://nodejs.org/en/blog/release/v26.3.0) — Bigger default Buffer pool, `httpValidation`, `permission.drop`, NSS 3.123.1 root certificates, WebCrypto prototype-pollution hardening and many QUIC improvements; warns macOS universal binaries may not last the whole 26 line.
- [nodejs/node PR #63055](https://github.com/nodejs/node/pull/63055) — The change demoting macOS x64 to a tier 2 platform. (not read: fetch limit)
- [Astro 6.4](https://astro.build/blog/astro-640/) — Pluggable Markdown pipeline, a Rust-based Markdown processor and advanced routing helpers on Cloudflare. (not read: fetch limit)
- [pnpm v11.5.0](https://github.com/pnpm/pnpm/releases/tag/v11.5.0) and [v11.5.1](https://github.com/pnpm/pnpm/releases/tag/v11.5.1) — Package manager releases. (not read: fetch limit)
- [ESLint v10.4.1](https://eslint.org/blog/2026/05/eslint-v10.4.1-released/) — Patch release. (not read: fetch limit)
- [Angular v22.0.0-rc.3](https://github.com/angular/angular/releases/tag/v22.0.0-rc.3) — Release candidate. (not read: fetch limit)

### Articles and videos

- [Using AI to write better code more slowly](https://nolanlawson.com/2026/05/25/using-ai-to-write-better-code-more-slowly/) — Nolan Lawson runs several models over each PR, ranks and verifies their findings, fixes critical and high issues in passes, skips low-value fixes, and asks agents to explain how the code could fail before merging.
- [TypeScript tips everyone should know](https://github.com/AllThingsSmitty/typescript-tips-everyone-should-know) — 18 patterns: `unknown` over `any`, `satisfies` over `as`, types derived from values, discriminated unions, strict options, runtime validation, `as const`, branded types and `NoInfer<T>`.
- [Intentionally blocking rendering with JavaScript](https://www.jayfreestone.com/writing/intentional-render-blocking-javascript/) — Use `blocking="render"` on small inline scripts (such as a priority-plus nav that measures space) to avoid layout shift without stopping the HTML parser.
- [Why does tsgo use so much memory?](https://zackoverflow.dev/writing/why-does-tsgo-use-so-much-memory) — Why the Go-based TypeScript 7 compiler can use gigabytes on large projects. (not read: failed)
- [CSS vs. JavaScript for web animations](https://www.joshwcomeau.com/animation/css-vs-javascript/) — Josh Comeau on the performance differences and when to pick each. (not read: fetch limit)
- [Your recursion is lying to you](https://blog.gaborkoos.com/posts/2026-05-09-Your-Recursion-Is-Lying-to-You/) — Major engines don't reliably do tail-call optimisation, so use loops or trampolines for input-dependent depth.
- [How we cut build times by two-thirds by deleting our CMS](https://blog.sentry.io/cut-build-times-delete-cms/) — Sentry moved about 2,500 pages from Gatsby plus a headless CMS to Astro, Markdown and Claude Code skills: builds from 14 to under 4 minutes, 95% fewer broken staging builds, Web Vitals 89 to 97.
- [Creating a VS Code agent hook to respond to file changes](https://humanwhocodes.com/blog/2026/05/vscode-agent-hooks/) — A `PostToolUse` hook in `.github/hooks` runs a Node script that spots edits to a given file (like `wrangler.jsonc`) and triggers follow-up work instead of relying on the model.

### Code and tools

- [Component Party](https://component-party.dev/) — Side-by-side snippets of the same UI tasks across React, Vue, Svelte, Angular, Ember and more. (not read: fetch limit)
- [tsParticles playground presets](https://particles.js.org/playground/presets) — Live demos of the particle engine's effects. (not read: fetch limit)
- [officeParser demo](https://officeparser.harshankur.com/#visualizer) — In-browser view of the AST officeParser returns. (not read: fetch limit)
- [You might not need an Effect](https://react.dev/learn/you-might-not-need-an-effect) — React docs page the new ESLint plugin enforces. (not read: fetch limit)

### Elsewhere

- [Anders Hejlsberg on The Pragmatic Engineer](https://www.youtube.com/watch?v=K-Xv8D8NjTk) — Interview on his career, TypeScript, JavaScript's strengths and weaknesses and his use of AI. (not read: failed)
- [Websites have a new way to spy on visitors: analyzing their SSD activity](https://arstechnica.com/security/2026/05/websites-have-a-new-way-to-spy-on-visitors-analyzing-their-ssd-activity/) — A tracking technique that reads SSD usage patterns through the Origin Private File System. (not read: failed)
- [State of Web Dev AI 2026](https://2026.stateofai.dev/en-US) — Survey results on AI use from over 7,000 developers. (not read: fetch limit)

## Packages and tools

- [@hocuspocus/server](https://www.npmjs.com/package/@hocuspocus/server) — Yjs real-time collaboration backend; v4 runs on Node, Bun, Deno and Cloudflare Workers · area: http-networking
- [yjs](https://www.npmjs.com/package/yjs) — CRDT library behind Hocuspocus · area: utilities
- [date-fns](https://www.npmjs.com/package/date-fns) — Date utility library; v4.4 is leaner and v5 alpha is Temporal-first · area: utilities
- [npm](https://www.npmjs.com/package/npm) — v11.16.0 adds advisory allowScripts install-script policy · area: build-tooling
- [Ember.js](https://www.npmjs.com/package/ember-source) — v7.0 removes deprecated features · area: frontend-ui
- [Node.js](https://nodejs.org/) — v26.3.0 Current: Buffer pool 64 KiB, permission.drop, QUIC improvements · area: runtime
- [astro](https://www.npmjs.com/package/astro) — v6.4 adds pluggable Markdown pipeline and Rust Markdown processor · area: web-frameworks
- [pnpm](https://www.npmjs.com/package/pnpm) — v11.5.0 and 11.5.1 released · area: build-tooling
- [eslint](https://www.npmjs.com/package/eslint) — v10.4.1 patch release · area: build-tooling
- [@angular/core](https://www.npmjs.com/package/@angular/core) — Angular 22 RC3 · area: frontend-ui
- [plotly.js](https://www.npmjs.com/package/plotly.js) — v3.6 declarative graphing library with 50+ chart types · area: frontend-ui
- [tsparticles](https://www.npmjs.com/package/tsparticles) — v4 particle engine for confetti, fireworks and similar effects · area: frontend-ui
- [officeparser](https://www.npmjs.com/package/officeparser) — v7.1 parses docx, pptx, xlsx and odt files into an AST · area: utilities
- [fuse.js](https://www.npmjs.com/package/fuse.js) — v7.4 fuzzy search adds parallel search with Web Workers · area: utilities
- [eslint-plugin-react-you-might-not-need-an-effect](https://www.npmjs.com/package/eslint-plugin-react-you-might-not-need-an-effect) — v1.0 ESLint/Oxlint plugin flagging unnecessary React Effects · area: build-tooling
- [@electric-sql/pglite](https://www.npmjs.com/package/@electric-sql/pglite) — v0.5 runs Postgres 18.3 in WASM with reactivity and live sync · area: databases-orms
- [tinybase](https://www.npmjs.com/package/tinybase) — v8.4 reactive store and sync engine adds full SolidJS support · area: databases-orms
- [sugar-high](https://www.npmjs.com/package/sugar-high) — v1.2 1KB JS/JSX syntax highlighter · area: frontend-ui
- [@mantine/core](https://www.npmjs.com/package/@mantine/core) — v9.3 React component suite · area: frontend-ui
- [@gql-x/Composer](https://github.com/gql-x/Composer) — Kyle Simpson's JavaScript DSL for composing GraphQL query strings · area: http-networking
- [Socket](https://socket.dev/) — Behavioural analysis of npm packages and install-time firewall · area: security

## Worth learning next

- Adding provenance and Trusted Publishing (OIDC) to your own npm packages
- Rolling out an allowScripts policy across a Node.js monorepo
- Node.js permission model, including the new permission.drop API

## Source

- Issue on the web: https://javascriptweekly.com/issues/788
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e899ef6dda9ac0)
