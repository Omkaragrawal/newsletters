---
title: "A fast, modern way to browse and compare npm packages"
source: "JavaScript Weekly"
date: 2026-02-11
topic: nodejs
tags: [javascript-weekly, npm, javascript, digest, explicit-resource-management]
link: "https://javascriptweekly.com/issues/772"
gmail_thread: "19c49043af98721b"
---

## Summary

JavaScript Weekly #772 leads with npmx, a faster front end for browsing and comparing packages on the npm registry. It also covers the State of JS 2025 results, ESLint v10 (legacy eslintrc removed), webpack's 2026 roadmap, Deno Deploy going GA, Transformers.js v4 on WebGPU and Bun 1.3.9. Articles include an explainer on `Symbol.dispose` and `using`, a test of Claude debugging subtle React bugs, and Inngest's move from Next.js to TanStack Start; Heroku moving to a "sustaining engineering" model is the ecosystem news worth acting on.

## Key takeaways

- npmx shows more package info up front and compares packages side by side on size, dependencies, module format and licence; handy when choosing between libraries such as nitro and h3.
- ESLint v10 completes the removal of eslintrc and looks up config starting from the linted file, which suits monorepos with per-package configs.
- `Symbol.dispose` with `using` declarations gives deterministic cleanup of connections and handles when a scope ends, replacing hand-written try/finally.
- Heroku now gets no new features, so apps still hosted there should plan a migration.
- Bun 1.3.9 runs several package.json scripts with `--parallel` or `--sequential`, and webpack plans a universal target plus TypeScript and CSS modules without loaders or plugins.

## Links

### Top stories

- [npmx](https://npmx.dev/) — A fast, modern UI over the official npm registry with richer package pages (for example [axios](https://npmx.dev/package/axios)) and a [compare view](https://npmx.dev/compare?packages=nitro,h3). (not read: fetch limit)
- [State of JS 2025 results](https://2025.stateofjs.com/en-US/) — Survey of over 12,000 developers on [language pain points](https://2025.stateofjs.com/en-US/features/#language_pain_points), [front-end frameworks](https://2025.stateofjs.com/en-US/libraries/front-end-frameworks/), [build tools](https://2025.stateofjs.com/en-US/libraries/build-tools/), [AI-generated code share](https://2025.stateofjs.com/en-US/usage/#ai_generated_code_balance) and [other languages used](https://2025.stateofjs.com/en-US/other-tools/#non_js_languages). (not read: fetch limit)
- [ESLint v10.0.0 released](https://eslint.org/blog/2026/02/eslint-v10.0.0-released/) — Removes the legacy eslintrc system, adds file-relative config lookup and JSX reference tracking for scope analysis. (not read: fetch limit)

### In brief

- [webpack 2026 roadmap](https://webpack.js.org/blog/2026-04-02-roadmap-2026/) — Plans a universal multi-runtime target, TypeScript builds without loaders and CSS modules without plugins. (not read: fetch limit)
- [VoidZero January 2026 recap](https://voidzero.dev/posts/whats-new-jan-2026) — Updates to Oxlint, Oxfmt, Vitest and the rest of the Rust-based toolchain. (not read: fetch limit)
- [Deno Deploy is GA](https://deno.com/blog/deno-deploy-is-ga) — Deno's hosting platform for JS/TS apps is generally available, with a demo video from Ryan Dahl. (not read: fetch limit)
- [Promethee](https://codeberg.org/smnx/promethee) — UEFI bindings so a bootloader can be written in JavaScript. (not read: fetch limit)

### Releases

- [Transformers.js v4 preview](https://huggingface.co/blog/transformersjs-v4) — Runs ML models in the browser on a new WebGPU runtime. (not read: fetch limit)
- [Bun v1.3.9](https://bun.sh/blog/bun-v1.3.9) — Parallel/sequential script runs, faster `Bun.markdown.react()`, SIMD-accelerated regexps. (not read: fetch limit)
- [Ember 6.10](https://blog.emberjs.com/ember-released-6-10/) — Cleanups and modernisation for the framework. (not read: fetch limit)

### Articles and videos

- [It's about to get a lot easier for your JavaScript to clean up after itself](https://piccalil.li/blog/its-about-to-get-a-lot-easier-for-your-javascript-to-clean-up-after-itself/) — Explores `Symbol.dispose` and `using` for freeing resources and closing connections automatically. (not read: fetch limit)
- [Evan You on Vite, Rust and the future of JS tooling](https://www.youtube.com/watch?v=LSGZtHafiM4) — Podcast on the path from Vite to VoidZero and a Rust JS toolchain. (not read: failed)
- [Debugging React with AI: can it replace an experienced developer?](https://www.developerway.com/posts/debugging-with-ai) — An app seeded with subtle bugs, handed to Claude, which mostly failed to find the real causes. (not read: fetch limit)
- [Why Inngest migrated from Next.js to TanStack Start](https://www.inngest.com/blog/migrating-off-nextjs-tanstack-start) — Inngest's reasons and experience moving its app framework. (not read: fetch limit)
- [Implementing the Temporal proposal in JavaScriptCore](https://blogs.igalia.com/compilers/2026/02/02/implementing-the-temporal-proposal-in-javascriptcore/) — Igalia on bringing the Temporal date/time API to Safari's engine. (not read: fetch limit)
- [What to expect in Angular 22](https://developer.mescius.com/blogs/what-to-expect-in-angular-22) — Preview of upcoming Angular changes. (not read: fetch limit)
- [Solid.js best practices](https://www.brenelz.com/posts/solid-js-best-practices/) — Guidance for writing idiomatic Solid apps. (not read: fetch limit)

### Code and tools

- [Introducing Shovel.js](https://shovel.js.org/blog/introducing-shovel/) — A full-stack framework that models the server as a Service Worker, using Web APIs for one surface across Node, Bun and edge runtimes. (not read: fetch limit)
- [VerifyFetch](https://verifyfetch.com/) — fetch with resumable downloads and integrity checks that fail fast on corruption. (not read: fetch limit)
- [React Grab 1.0](https://www.react-grab.com/blog/1-0) — Select components in the browser to hand to coding agents ([agent post](https://www.react-grab.com/blog/agent)). (not read: fetch limit)

### Elsewhere

- [Shades of Halftone](https://blog.maximeheckel.com/posts/shades-of-halftone/) — A tour of pixelation, dithering and GLSL halftone effects with React Three Fiber. (not read: fetch limit)
- [An update on Heroku](https://www.heroku.com/blog/an-update-on-heroku/) — Heroku moves to a sustaining engineering model with no new features ([HN discussion](https://news.ycombinator.com/item?id=46913903)). (not read: fetch limit)
- [Remotion 5-minute tutorial](https://www.youtube.com/watch?v=5NRAOnKc3c8) — Basics of making videos with Remotion and agents. (not read: failed)
- [Preview of the new Node.js docs design](https://nodejs-api-docs-tooling.vercel.app/) — New look for the official Node.js API docs; issues go to [nodejs/doc-kit](https://github.com/nodejs/doc-kit/issues). (not read: fetch limit)

## Packages and tools

- [npmx](https://npmx.dev/) — Fast browser and comparison tool for npm registry packages. · area: utilities
- [eslint](https://www.npmjs.com/package/eslint) — v10.0.0 drops eslintrc and adds file-relative config lookup. · area: build-tooling
- [webpack](https://www.npmjs.com/package/webpack) — Bundler; 2026 roadmap with a universal target. · area: build-tooling
- [Oxlint](https://github.com/oxc-project/oxc) — Rust-based linter and formatter (Oxfmt) from VoidZero. · area: build-tooling
- [vitest](https://www.npmjs.com/package/vitest) — Vite-native test runner. · area: testing
- [Deno Deploy](https://deno.com/deploy) — Hosting platform for JS/TS apps, now GA. · area: devops-infra
- [Promethee](https://codeberg.org/smnx/promethee) — UEFI bindings for JavaScript. · area: runtime
- [@huggingface/transformers](https://www.npmjs.com/package/@huggingface/transformers) — Transformers.js v4 preview with a WebGPU runtime. · area: ai-llm
- [Bun](https://github.com/oven-sh/bun) — v1.3.9 adds `--parallel`/`--sequential` script runs and SIMD regexps. · area: runtime
- [ink](https://www.npmjs.com/package/ink) — React for terminal apps; 6.7 adds concurrent rendering and synchronized updates. · area: cli-terminal
- [ember-source](https://www.npmjs.com/package/ember-source) — Ember 6.10 release. · area: frontend-ui
- [Shovel.js](https://shovel.js.org/) — Service Worker-style full-stack framework across Node, Bun and edge. · area: web-frameworks
- [verifyfetch](https://github.com/hamzaydia/verifyfetch) — Resumable, verified large-file fetch. · area: http-networking
- [otpauth](https://www.npmjs.com/package/otpauth) — HOTP/TOTP generation and validation for Node, Deno, Bun and browsers. · area: security
- [shaka-player](https://www.npmjs.com/package/shaka-player) — 5.0: DASH/HLS playback with offline storage. · area: frontend-ui
- [meriyah](https://www.npmjs.com/package/meriyah) — 7.1: fast, ES2024-compliant JavaScript parser. · area: build-tooling
- [React Grab](https://www.react-grab.com/) — 1.0: pick browser components to feed to agents. · area: ai-llm
- [downshift](https://www.npmjs.com/package/downshift) — 9.3: accessible React autocomplete/combobox primitives. · area: frontend-ui
- [js_of_ocaml](https://github.com/ocsigen/js_of_ocaml) — 6.3: OCaml-to-JS compiler. · area: build-tooling
- [vue-pdf](https://github.com/TaTo30/vue-pdf) — 2.0: render PDFs in Vue 3. · area: frontend-ui
- [Lume](https://lume.land/) — 3.2: static site generator for Deno. · area: build-tooling
- [Remotion](https://www.remotion.dev/) — Make videos programmatically with React. · area: frontend-ui
- [React Three Fiber](https://r3f.docs.pmnd.rs/getting-started/introduction) — React renderer for three.js, used for halftone shaders. · area: frontend-ui
- [nodejs/doc-kit](https://github.com/nodejs/doc-kit) — Tooling behind the new Node.js docs. · area: build-tooling

## Worth learning next

- Explicit resource management (`using`, `await using`, `Symbol.asyncDispose`) for DB connections and file handles in Node.js.
- Migrating a flat ESLint config in a monorepo to v10's file-relative lookup.

## Source

- Issue on the web: https://javascriptweekly.com/issues/772
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c49043af98721b)
