---
title: "JavaScript Weekly #804: Vite+ 1.0, optimizing objects with null prototypes, and Cloudflare's cf CLI"
source: "JavaScript Weekly"
date: 2026-09-29
topic: nodejs
tags: [javascript, v8-performance, build-tools, node-builtins, tc39]
link: "https://javascriptweekly.com/issues/804"
gmail_thread: "1a0ee36b133f53ca"
---

## Summary

Issue #804 leads with Anthropic's write-up on making Claude's web apps 3x faster (p75 time-to-typeable from 3.1 s to 0.55 s), then Vite+ 1.0, a single `vp` CLI for runtime, package manager, dev server, lint, format, test and build. Also: three iterator proposals reaching TC39 stage 4, a Bun ahead-of-time compilation preview, Cloudflare's unified `cf` CLI, MSW 3.0, Vinext 1.0, Mermaid 12, Matteo Collina on V8 null-prototype objects, Node built-ins that replace npm packages, GitHub moving off CSS-in-JS, and tools like Size Limit and Typia. Includes sponsor items.

## Key takeaways

- In V8, `Object.create(null)` or `{ __proto__: null }` starts objects in slow dictionary mode; create a plain object then set its prototype to null to keep fast properties (useful for hot-path lookup maps in Node).
- Small things can wreck frontend performance: certain characters pushing V8 onto a slower regex path, or a stray `location.reload()` causing hidden reloads at scale.
- Check which npm dependencies a Node built-in now replaces, but read the stability level before switching.
- MSW 3.0 is ESM-only, so plan the migration if your test setup is CommonJS.
- Mermaid 12 switches several diagram types to the ELK layout by default; set `layout: dagre` to keep existing diagrams unchanged.
- Add a size or load-time budget to CI (Size Limit) so bundle growth fails a PR instead of shipping.

## Links

- [How Anthropic made Claude's apps 3x faster in two weeks](https://claude.dev/blog/how-we-made-claude-ai-faster/) — performance lessons from a two-week sprint (not read: from issue text).
- [Vite+ 1.0](https://voidzero.dev/posts/announcing-vite-plus-1-0) — one CLI for the whole JS toolchain; [vp migrate guide](https://viteplus.dev/guide/migrate) (not read: from issue text).
- [VoidZero at Cloudflare update](https://blog.cloudflare.com/voidzero-update/) — Oxc React Compiler, Vitest 5, type-aware linting (not read: from issue text).
- [TC39 September 2026 agenda](https://github.com/tc39/agendas/blob/main/2026/09.md) — iterator [chunking](https://github.com/tc39/proposal-iterator-chunking/), [join](https://github.com/tc39/proposal-iterator-join) and [includes](https://github.com/tc39/proposal-iterator-includes) at stage 4 (not read: from issue text).
- [Cloudflare cf CLI launch](https://blog.cloudflare.com/cloudflare-cf-cli-launch/) — a TypeScript CLI covering all Cloudflare APIs (not read: from issue text).
- [Angular's TypeScript 7 compiler update](https://blog.angular.dev/an-update-on-angulars-typescript-7-powered-compiler-9619a35e2b0a) — partly Rust-based because the Go port lacks needed APIs (not read: from issue text).
- [MSW 3.0 release](https://github.com/mswjs/msw/releases/tag/v3.0.0) — ESM-only, Vite plugin, GraphQL subscriptions (not read: from issue text).
- [Vinext 1.0](https://blog.cloudflare.com/vinext-nextjs-on-vite/) — Vite-based Next.js reimplementation (not read: from issue text).
- [Optimizing objects with null prototypes](https://adventures.nodeland.dev/archive/optimizing-objects-with-null-prototypes/) — keeping fast properties in V8 (not read: from issue text); background in [Fast properties in V8](https://v8.dev/blog/fast-properties).
- [Node.js built-ins that replace npm packages](https://flaviocopes.com/node-builtins/) — 12 built-ins with stability notes (not read: from issue text).
- [The grand unifying architecture of frontend](https://dev.to/playfulprogramming/the-grand-unifying-architecture-of-frontend-bhk) — how frameworks split navigation, content and instant feedback (not read: from issue text).
- [How GitHub improved performance by moving off CSS-in-JS](https://github.blog/engineering/architecture-optimization/improving-site-performance-by-shipping-more-css/) (not read: from issue text).
- [Git 2.56 highlights](https://github.blog/open-source/git/highlights-from-git-2-56/) — `git add --resolved`, `git branch --delete-merged` (not read: from issue text).
- [JavaScript Weekly #804](https://javascriptweekly.com/issues/804) — the issue itself.

## Packages and tools

- [Size Limit](https://github.com/ai/size-limit) — Performance budget tool that fails CI when bundle size or load time grows past a limit. · area: build-tooling
- [Typia](https://typia.io/) — Turns TypeScript types into runtime validators. · area: data-validation
- [docx](https://github.com/dolanmiu/docx/releases/tag/9.8.0) — Generate Word .docx files from JavaScript; 9.8 adds charts, shapes and watermarks. · area: utilities
- [postal-mime](https://github.com/postalsys/postal-mime) — Email parsing library that runs in Node, browsers and workers. · area: utilities
- [pretty-bytes](https://github.com/sindresorhus/pretty-bytes) — Human-readable byte strings. · area: utilities
- [MSW](https://github.com/mswjs/msw/releases/tag/v3.0.0) — API mocking library for tests and development. · area: testing
- [Mermaid](https://github.com/mermaid-js/mermaid/releases/tag/mermaid%4012.0.0) — Text-to-diagram tool; v12 defaults to ELK layout. · area: utilities
- [pnpm](https://github.com/pnpm/pnpm/releases/tag/v12.8.0) — Package manager, release 12.8. · area: build-tooling
- [Redact](https://github.com/TanStack/redact) — TanStack's lightweight React-compatible reimplementation. · area: frontend-ui
- [wavesurfer.js](https://github.com/katspaugh/wavesurfer.js) — Audio waveform renderer and player. · area: frontend-ui

## Worth learning next

- V8 hidden classes and inline caches, and how object shape affects Node performance.
- Replacing small dependencies with Node built-ins safely.

## Source

- Issue on the web: https://javascriptweekly.com/issues/804
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0ee36b133f53ca)
