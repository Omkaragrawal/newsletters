---
title: "How to fit Minesweeper into 247 bytes"
source: "JavaScript Weekly"
date: 2026-09-02
topic: nodejs
tags: [javascript-weekly, pnpm, data-validation, nodejs-releases, web-frameworks]
link: "https://javascriptweekly.com/issues/800"
gmail_thread: "1a05e9e553c5cbb9"
---

## Summary

JavaScript Weekly #800. The backend-relevant items are pnpm 12 (a stable Rust rewrite that keeps v11's commands and lockfile), Zod 4.5 with faster parsing and about 9x less memory per schema, NestJS 12, new Node.js 26.8.0 Current and 24.20.0 LTS releases, and a Node.js 26 runtime in preview on AWS Lambda. It also covers Remix 3's release candidate as a React-free full-stack framework, htmx 4.0 moving to fetch(), Lovable's Next.js-to-TanStack Start migration, a browser email verification API proposal, and a 247-byte Minesweeper.

## Key takeaways

- pnpm 12 is a Rust rewrite with the same commands, flags and lockfile; npm's `latest` tag still points to v11, so upgrade explicitly with `pnpm self-update next-12` and read the short list of differences first.
- Zod 4.5 cut a bare `z.string()` from 7.5 KB to 784 bytes of heap by memoising methods; large schema sets in long-running Node services get a real memory win.
- Big framework migrations can run both apps side by side behind a proxy with a shared code folder, moving routes over gradually (Lovable moved about 850K lines this way).
- Applying several linter autofixes at once can produce broken code that a fix-then-reanalyse loop would avoid.
- AWS Lambda now has a Node.js 26 runtime in public preview.
- Agents finishing tasks for you means building expertise must be deliberate: you still need to "do the reps".

## Links

- [Minesweeper in 247 bytes](https://yui.dev/blog/minesweeper-in-247-bytes) — Code-golf tricks that shrink a playable one-line Minesweeper by 62% (not read: from issue text).
- [Remix 3 release candidate](https://remix.run/blog/remix-3-release-candidate) — Remix rebuilt as an independent full-stack framework with no React requirement; final release due October 2 (not read: from issue text).
- [pnpm 12 release notes](https://pnpm.io/blog/releases/12.0) — Stable Rust rewrite of pnpm (not read: from issue text).
- [What's different in pnpm 12](https://pnpm.io/blog/whats-different-in-pnpm-12) — The handful of behaviour changes from v11 (not read: from issue text).
- [TypeScript PR #63931](https://github.com/microsoft/TypeScript/pull/63931) — Ambient module declarations that match import attributes such as `with { type: "css" }` (not read: from issue text).
- [What's new in Svelte, September 2026](https://svelte.dev/blog/whats-new-in-svelte-september-2026) — Svelte 5.57, SvelteKit 3 RC and an ai-tools add-on for the sv CLI (not read: from issue text).
- [What's new in Astro, August 2026](https://astro.build/blog/whats-new-august-2026/) — New project steward and the Astro Playground (not read: from issue text).
- [Rspack 2.2, Rsbuild 2.2 and Rslint 0.9](https://rspack.rs/blog/announcing-2-2) — Faster builds and HMR; Rslint now covers all typescript-eslint rules (not read: from issue text).
- [Cypress 16](https://www.cypress.io/blog/cypress-16-faster-tests-starting-with-http2-support) — Faster tests starting with HTTP/2 support (not read: from issue text).
- [NestJS 12](https://trilon.io/blog/nestjs-12-is-now-available) — New major version of the Node.js framework (not read: from issue text).
- [Node.js v26.8.0 (Current)](https://nodejs.org/en/blog/release/v26.8.0) — Current-line release (not read: from issue text).
- [Node.js v24.20.0 (LTS)](https://nodejs.org/en/blog/release/v24.20.0) — LTS-line release (not read: from issue text).
- [The browser's new email verification API](https://resend.com/blog/email-verification-api) — WICG proposal where browser and email provider verify an address with a token, removing the "check your inbox" step; Chrome origin trial and Gmail only (not read: from issue text).
- [Lovable's migration from Next.js to TanStack Start](https://lovable.dev/blog/how-we-migrated-lovable-dev-away-from-nextjs) — Running both apps in parallel behind a proxy during the move (not read: from issue text).
- [Building a data grid in React, Vue and Svelte](https://svar.dev/blog/building-data-grid-in-react-vue-svelte/) — The performance-critical parts stay the same across frameworks (not read: from issue text).
- [The problem with concurrent linter fixes](https://jfmengels.net/concurrent-linter-fixes/) — Why batch autofixes can break code (not read: from issue text).
- [Bumping the major version of your JavaScript library is user hostile](https://yob.id.au/2026/09/01/major-version-bumps.html) — Argument against frequent major bumps (not read: from issue text).
- [Uppy 6.0](https://uppy.io/blog/uppy-6.0/) — Clean-up release with a rewritten S3 plugin (not read: from issue text).
- [Zod 4.5](https://zod.dev/blog/zod-4-5) — Faster parsing and lower memory per schema (not read: from issue text).
- [Reducing Zod's memory footprint](https://zod.dev/blog/reducing-memory-footprint) — How method memoisation cut heap use (not read: from issue text).
- [htmx 4.0 released](https://four.htmx.org/announcements/2026-08-28-htmx-4.0.0-is-released) — Moves to fetch(), opt-in attribute inheritance, renamed events, morphing swaps and `<hx-partial>` (not read: from issue text).
- [What's new in htmx 4](https://four.htmx.org/docs/whats-new-in-htmx-4) — Full upgrade guide (not read: from issue text).
- [htmx patterns](https://four.htmx.org/patterns) — Hands-on patterns for common cases (not read: from issue text).
- [Agentic skill decay](https://addyo.substack.com/p/agentic-skill-decay) — Addy Osmani on keeping expertise when agents do the work (not read: from issue text).
- [Lean's verifier as a type checker, in TypeScript](https://gruhn.me/blog/2026-08-29/) — Proof checking explained via TypeScript types (not read: from issue text).
- [Google removed remaining Manifest V2 extensions](https://webiterate.dev/google-removed-extensions-ublock-origin-108/) — uBlock Origin included (not read: from issue text).
- [Public preview runtimes on AWS Lambda, starting with Node.js 26](https://aws.amazon.com/blogs/compute/introducing-public-preview-runtimes-on-aws-lambda-starting-with-node-js-26-and-python-3-15/) — Node.js 26 and Python 3.15 in preview (not read: from issue text).
- [A modern HTML boilerplate](https://www.matuzo.at/blog/2026/html-boilerplate) — What belongs in today's HTML starter (not read: from issue text).

## Packages and tools

- [pnpm](https://www.npmjs.com/package/pnpm) — Package manager; v12 is a stable Rust rewrite with the same lockfile · area: build-tooling
- [zod](https://www.npmjs.com/package/zod) — TypeScript-first schema validation; 4.5 parses faster with about 9x less memory per schema · area: data-validation
- [@nestjs/core](https://www.npmjs.com/package/@nestjs/core) — NestJS framework; v12 released · area: web-frameworks
- [remix](https://remix.run/) — Full-stack framework, v3 RC without React · area: web-frameworks
- [htmx.org](https://www.npmjs.com/package/htmx.org) — HTML-over-the-wire library; v4.0 built on fetch() · area: frontend-ui
- [@rspack/core](https://www.npmjs.com/package/@rspack/core) — Rust-based bundler; 2.2 with faster builds and HMR · area: build-tooling
- [Rsbuild](https://rsbuild.rs/) — Build tool on Rspack; 2.2 enables Node.js chunk splitting by default · area: build-tooling
- [Rslint](https://github.com/web-infra-dev/rslint) — Fast linter; 0.9 implements all typescript-eslint rules and presets · area: build-tooling
- [cypress](https://www.npmjs.com/package/cypress) — E2E testing; v16 adds HTTP/2 support · area: testing
- [mocha](https://www.npmjs.com/package/mocha) — Test framework; v12.0 · area: testing
- [Deno](https://github.com/denoland/deno) — JS runtime; 2.9.6 · area: runtime
- [Node.js](https://nodejs.org/) — Runtime; 26.8.0 Current and 24.20.0 LTS · area: runtime
- [electron](https://www.npmjs.com/package/electron) — Desktop app framework; v44 · area: runtime
- [vue](https://www.npmjs.com/package/vue) — Frontend framework; 3.6 RC6 · area: frontend-ui
- [uppy](https://www.npmjs.com/package/uppy) — Modular file uploader; 6.0 with a rewritten S3 plugin · area: frontend-ui
- [@noble/curves](https://www.npmjs.com/package/@noble/curves) — Audited minimal elliptic-curve cryptography; 2.4 · area: security
- [TanStack Start](https://tanstack.com/start) — Full-stack React framework Lovable moved to · area: web-frameworks
- [Mantine](https://mantine.dev/changelog/9-6-0/) — React component suite; 9.6 adds a lightbox · area: frontend-ui
- [Schedule-X](https://schedule-x.dev/) — Calendar component for several frameworks; 4.7 · area: frontend-ui
- [Cropper.js](https://fengyuanchen.github.io/cropperjs/) — Image cropping control; 2.2 · area: frontend-ui
- [Svelte Bits](https://sveltebits.xyz/) — Animated UI components for Svelte · area: frontend-ui
- [Lean](https://lean-lang.org/) — Language for machine-checked proofs · area: utilities

## Worth learning next

- Try pnpm 12 on a Node.js monorepo in CI and compare install times and lockfile diffs.
- Measure memory of your Zod schemas in a long-running service before and after 4.5.
- Strangler-style migrations behind a proxy, applied to moving an Express app to NestJS or Fastify.

## Source

- Issue on the web: https://javascriptweekly.com/issues/800
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a05e9e553c5cbb9)
