---
title: "Anders Hejlsberg demos TypeScript 7's 10x speedup"
source: "JavaScript Weekly"
date: 2026-07-28
topic: nodejs
tags: [typescript, rust, prototype-pollution, tc39, build-tooling, digest]
link: "https://javascriptweekly.com/issues/796"
gmail_thread: "19fa9054c2de493f"
---

## Summary

JavaScript Weekly #796. The lead is Lee Robinson's 2026 update to "Rust is eating JavaScript", plus Octane, a compiled React-like framework with no virtual DOM. In brief: Promise.allKeyed (Await Dictionary) reached Stage 3, `deno compile` will be able to use QuickJS for much smaller binaries, Node.js previewed a new API docs site with search, and Oxlint's type-aware linting went stable. Articles include Anders Hejlsberg demoing the Go-based TypeScript 7 compiler, Domenic Denicola's agentic coding setup, Matteo Collina on why Node.js can't be hardened against prototype pollution, and a warning that LLMs still hallucinate package names. Releases include a React DoS fix in server function endpoints, pnpm 11.11 to 11.14, Bruno 4, tslog 5 and MapLibre GL JS 6.

## Key takeaways

- Prototype pollution must be stopped at the application boundary where untrusted input becomes objects (for example rejecting `__proto__`/`constructor` keys at JSON parse); asking Node.js to patch each downstream "gadget" can't work, because every gadget assumes pollution already happened.
- TypeScript 7's Go compiler is about 10x faster on VS Code's 1.3M-line codebase and ships a new LSP server; tools that use the compiler API (Vue, Astro, Svelte) must stay on TypeScript 6 for now.
- Rust (and Go) rewrites of JS tooling have largely arrived: SWC, Turbopack, Rolldown, Oxc, Biome, Rspack and Bun's own rewrite.
- `Promise.allKeyed({ a, b })` (Stage 3) awaits an object of promises in parallel and returns an object with the same keys, avoiding positional mix-ups of `Promise.all`.
- Patch React 19.0.8 / 19.1.9 / 19.2.8 for a DoS in server function endpoints, and Nuxt 4.5.1 / 3.21.10 for security fixes.
- LLMs keep inventing package names that attackers can register ("slopsquatting"), so verify any dependency an agent adds before installing it.
- Agent setup pattern from Domenic Denicola: a disposable Linux VM reached over Tailscale, agents running with approvals off inside it, parallel git worktrees, and remote review in VS Code.

## Links

### Featured
- [Rust is eating JavaScript](https://leerob.com/rust) — Lee Robinson's updated essay: Rust is replacing Babel, Terser, webpack, Prettier and ESLint because native code makes tools far faster, and by 2026 SWC, Turbopack, Rolldown and Oxc are stable, though Rust's learning curve remains a barrier.
- [Bun in Rust](https://bun.com/blog/bun-in-rust) — Bun's post on its recent rewrite. (not read: fetch limit)
- [Octane](https://octanejs.dev/) — A compiled React-like framework from the creator of Inferno that generates reactivity ahead of time with no VDOM, with TanStack integrations. (not read: fetch limit)
- [Octane: differences from React](https://octanejs.dev/docs/differences-from-react) — Docs page on where Octane's model diverges from React. (not read: fetch limit)

### In brief
- [htmx 4.0](https://four.htmx.org/) — htmx 4 release, launched with a joke Game Boy cartridge. (not read: fetch limit)
- [Await Dictionary proposal](https://github.com/tc39/proposal-await-dictionary) — Proposes `Promise.allKeyed`, which takes an object of promises and resolves to an object with the same keys so named values can be awaited in parallel and destructured.
- [deno compile with QuickJS (PR)](https://github.com/denoland/deno/pull/36194) — Pull request letting `deno compile` embed QuickJS instead of V8 for much smaller binaries. (not read: fetch limit)
- [New Node.js API docs beta](https://nodejs.org/en/blog/announcements/new-api-docs-beta) — Preview at beta.docs.nodejs.org built with doc-kit from the same Markdown, adding search, a full module sidebar, an llms.txt entry point and the nodejs.org design; feedback goes to the nodejs/doc-kit repo.
- [Oxlint type-aware linting is stable](https://oxc.rs/blog/2026-07-22-type-aware-linting-stable) — Oxc announces stable type-aware lint rules. (not read: fetch limit)

### Releases
- [pnpm 11.11 to 11.14](https://pnpm.io/blog/releases/11.11-11.14) — Native workspace release management and a `doctor` command for install problems. (not read: fetch limit)
- [React security advisory GHSA-wx67-qw84-cm4g](https://github.com/react/react/security/advisories/GHSA-wx67-qw84-cm4g) — Potential DoS in server function endpoints, fixed in 19.2.8, 19.1.9 and 19.0.8. (not read: fetch limit)
- [Ember 7.1](https://blog.emberjs.com/ember-released-7-1/) — New helpers and operators and modernised docs. (not read: fetch limit)
- [Nuxt 4.5.1 and 3.21.10 security releases](https://nuxt.com/blog/v4-5-security) — Security patches following [Nuxt 4.5](https://nuxt.com/blog/v4-5). (not read: fetch limit)
- [ESLint 10.8](https://eslint.org/blog/2026/07/eslint-v10.8.0-released/), [Deno 2.9.4](https://github.com/denoland/deno/releases/tag/v2.9.4), [Prisma 7.9](https://github.com/prisma/prisma/releases/tag/7.9.0), [React Router 8.3](https://github.com/remix-run/react-router/blob/main/CHANGELOG.md#v830), [Vue 3.6 RC2](https://github.com/vuejs/core/blob/minor/CHANGELOG.md#360-rc2-2026-07-22) — Point releases. (not read: fetch limit)

### Articles and videos
- [The creator of TypeScript shows off TypeScript 7](https://www.youtube.com/watch?v=OytpXXeNmTQ) — Hejlsberg demos the Go compiler's 10x speedup on VS Code's codebase, the new LSP server, and why compiler-API users stay on TS 6. (not read: failed)
- [Domenic Denicola's agentic coding setup](https://domenic.me/agentic-coding-setup/) — A disposable Linux VM on a home desktop reached over Tailscale, running Claude Code and Codex CLI with approvals off, parallel git worktrees, Portless preview servers, VS Code Remote-SSH for review and chezmoi-synced configs, so agent work can be run and reviewed from any device.
- [How Medium built its new table of contents feature](https://medium.engineering/how-we-built-the-new-table-of-contents-feature-c3825d8c279d) — Building a dynamic per-article ToC widget inspired by a Chrome extension. (not read: fetch limit)
- [Introducing deferred module evaluation with import defer](https://nitayneeman.com/blog/introducing-import-defer-in-ecmascript/) — Stage 3 `import defer`, which loads a module but delays evaluating it until first use. (not read: fetch limit)
- [Measuring component performance with the Container Timing API](https://csswizardry.com/2026/07/meaasuring-component-performance-with-the-container-timing-api/) — Harry Roberts on timing when a component's subtree renders; the API is in a [Chrome origin trial](https://developer.chrome.com/blog/container-timing-origin-trial). (not read: fetch limit)
- [No, we can't harden Node.js against prototype pollution](https://adventures.nodeland.dev/archive/no-we-cant-harden-nodejs-against-prototype/) — Matteo Collina argues reports asking Node.js to fix individual gadgets miss the point, since each needs an already-polluted prototype; apps must block dangerous keys where untrusted input becomes objects.
- [Cloudflare Workers and Hyperdrive with SvelteKit](https://master.dev/blog/cloudflare-workers-and-hyperdrive-with-sveltekit/) — Connecting a SvelteKit app on Workers to Postgres through Hyperdrive. (not read: fetch limit)

### Elsewhere
- [js1024 2026 entries](https://js1024.fun/demos/2026) — This year's 1024-byte JavaScript code-golf entries. (not read: fetch limit)
- [How I stopped running out of tokens](https://danielabaron.me/blog/how-i-stopped-running-out-of-tokens/) — Tools such as rtk for stretching Claude usage limits. (not read: fetch limit)
- [Slopsquatting targets across frontier LLMs](https://socket.dev/blog/slopsquatting-targets-across-frontier-llms) — Socket's research on package names that LLMs hallucinate and attackers can register. (not read: fetch limit)

## Packages and tools

- [typescript](https://www.npmjs.com/package/typescript) — TypeScript 7 moves to a Go-based compiler with about 10x faster builds and a new LSP server. · area: build-tooling
- [bun](https://bun.com/) — JS runtime, recently rewritten in Rust. · area: runtime
- [Octane](https://octanejs.dev/) — Compiled React-like UI framework with no VDOM. · area: frontend-ui
- [htmx](https://www.npmjs.com/package/htmx.org) — Hypermedia library; version 4.0 released. · area: frontend-ui
- [deno](https://github.com/denoland/deno) — Runtime; `deno compile` gaining a QuickJS option; 2.9.4 released. · area: runtime
- [oxlint](https://www.npmjs.com/package/oxlint) — Rust linter from Oxc; type-aware linting now stable. · area: build-tooling
- [pnpm](https://www.npmjs.com/package/pnpm) — Package manager; adds workspace release management and a `doctor` command. · area: build-tooling
- [react](https://www.npmjs.com/package/react) — 19.2.8, 19.1.9 and 19.0.8 fix a server function DoS. · area: frontend-ui
- [ember-source](https://www.npmjs.com/package/ember-source) — Ember 7.1 adds helpers and operators. · area: frontend-ui
- [nuxt](https://www.npmjs.com/package/nuxt) — 4.5.1 and 3.21.10 security patches. · area: web-frameworks
- [eslint](https://www.npmjs.com/package/eslint) — 10.8 released. · area: build-tooling
- [prisma](https://www.npmjs.com/package/prisma) — ORM, 7.9 released. · area: databases-orms
- [react-router](https://www.npmjs.com/package/react-router) — 8.3 released. · area: frontend-ui
- [vue](https://www.npmjs.com/package/vue) — 3.6 RC2. · area: frontend-ui
- [maplibre-gl](https://www.npmjs.com/package/maplibre-gl) — WebGL vector maps; v6 is ESM-only and needs WebGL 2. · area: frontend-ui
- [Bruno](https://github.com/usebruno/bruno) — Open-source HTTP API client, a Postman alternative; 4.0 released. · area: testing
- [tslog](https://www.npmjs.com/package/tslog) — Zero-dependency logger for Node, Deno, Bun and browsers; v5 rewrite is ESM-only with transports, secret masking and source-mapped stacks. · area: observability
- [eslint-package-json](https://github.com/sindresorhus/eslint-package-json) — ESLint rules that catch and fix package.json mistakes. · area: build-tooling
- [shadscan](https://www.shadscan.com/) — Deterministic static audits for shadcn component apps. · area: frontend-ui
- [slick-carousel](https://www.npmjs.com/package/slick-carousel) — jQuery carousel; 2.0 supports jQuery 4. · area: frontend-ui
- [isomorphic-git](https://www.npmjs.com/package/isomorphic-git) — Pure JS Git for Node and browsers; 1.40. · area: utilities
- [satori](https://www.npmjs.com/package/satori) — Converts HTML/CSS in JSX to SVG; 0.29. · area: frontend-ui
- [dompdf.js](https://github.com/lmn1919/dompdf.js) — HTML to multi-page PDF in the browser; 2.0. · area: utilities
- [verdaccio](https://www.npmjs.com/package/verdaccio) — Self-hosted private npm proxy registry; 6.9. · area: devops-infra
- [rtk](https://github.com/rtk-ai/rtk) — Tool for reducing token use with coding agents. · area: ai-llm
- [jsdom](https://www.npmjs.com/package/jsdom) — JS implementation of web standards for Node. · area: testing

## Worth learning next

- Prototype-pollution-safe input handling in Express/Fastify (schema validation, `Object.create(null)`, rejecting dangerous keys).
- Planning a TypeScript 7 upgrade for Node.js services and checking which tools depend on the compiler API.
- Dependency hygiene with coding agents: lockfiles, allow-lists and verifying new packages.

## Source

- Issue on the web: https://javascriptweekly.com/issues/796
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19fa9054c2de493f)
