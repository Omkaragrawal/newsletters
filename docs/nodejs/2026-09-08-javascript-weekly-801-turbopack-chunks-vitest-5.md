---
title: "When 8 chunks weigh more than 355"
source: "JavaScript Weekly"
date: 2026-09-08
topic: nodejs
tags: [javascript, build-tools, testing, bun, supply-chain]
link: "https://javascriptweekly.com/issues/801"
gmail_thread: "1a0823b1967a32e6"
---

## Summary

JavaScript Weekly #801. Lead stories: how Turbopack decides chunking (fewer requests vs less code), Vitest 5.0 with faster runs, Trace View and `vitest doctor`, and how Safari rewrote its module loader to fix top-level await. Also: jQuery at 20, arrests over the TeamPCP npm supply-chain attacks, Bun 1.4.1/1.4.2 with HTTP/2 on the same port as HTTP/1.1, NVM for Windows 2.0, what `await fetch()` actually waits for, anti-"slop" CI checks for AI-written code, and releases like Rslib 1.0 and SimpleWebAuthn 14 with post-quantum passkeys.

## Key takeaways

- `await fetch(url)` resolves when headers arrive, not the body; that affects connection reuse, `clone()`, abort handling and where your timeout actually applies.
- Bundler chunking is a trade-off: fewer, larger chunks can ship more total bytes (8 chunks outweighing 355 on the Next.js site).
- Vitest 5 claims up to 53% faster runs on dependency-heavy apps; `vitest doctor` suggests config changes to speed up a suite.
- Bun 1.4.1/1.4.2 cut idle memory, shrink `bun build` output and let `Bun.serve` speak HTTP/2 and HTTP/1.1 on one port.
- To keep AI-generated code reviewable, push checks into CI: OpenAPI codegen, enforced layer boundaries and mutation testing.
- npm supply-chain risk stays live: two arrests over the TeamPCP attacks, linked to "Mini Shai-Hulud" worm waves.
- SimpleWebAuthn 14 verifies post-quantum ML-DSA passkeys and prefers ML-DSA-44 at registration on Node 24.7+.

## Links

### Top stories

- [How Turbopack Chunks Your JavaScript](https://nextjs.org/blog/turbopack-chunking) — Works up from the Network tab to explain the chunking strategy and its request-count vs byte trade-offs, with numbers from the Next.js site (not read: from issue text).
- [Vitest 5.0](https://vitest.dev/blog/vitest-5) — Major release focused on speed and test debugging (not read: from issue text).
- [Vitest Trace View](https://vitest.dev/guide/browser/trace-view) — Step-by-step replay of Browser Mode tests (not read: from issue text).
- [vitest doctor](https://vitest.dev/guide/cli#vitest-doctor) — CLI command that recommends settings for faster suites (not read: from issue text).
- [Fixing top-level await in Safari](https://webkit.org/blog/18227/fixing-top-level-await-in-safari/) — Why Safari's module loader, built on an abandoned proposal, caused years of TDZ errors and needed a rewrite for Safari 27 (not read: from issue text).

### In brief

- [jQuery 1.0 is 20 years old](https://www.infoq.com/news/2026/09/jquery-20-years/) — InfoQ retrospective on jQuery's role and continued use (not read: from issue text).
- [JScript on Wikipedia](https://en.wikipedia.org/wiki/JScript) — Microsoft's 1996 JavaScript dialect for Internet Explorer (not read: from issue text).
- [TeamPCP arrests](https://www.aikido.dev/blog/teampcp-arrested-supply-chain) — Two men arrested over npm supply-chain attacks (not read: from issue text).
- [A Mini Shai-Hulud has appeared](https://www.stepsecurity.io/blog/a-mini-shai-hulud-has-appeared) — Write-up of the cloned npm worm waves (not read: from issue text).
- [VoidZero: what's new, August 2026](https://voidzero.dev/posts/whats-new-aug-2026) — Vitest at 100M weekly downloads, React Compiler support in Vite, Rolldown and Vite+ news (not read: from issue text).

### Releases

- [deck.gl 9.4](https://deck.gl/docs/whats-new#deckgl-v94) — Extends experimental WebGPU support (not read: from issue text).
- [Bun 1.4.1](https://bun.com/blog/bun-v1.4.1) and [Bun 1.4.2](https://bun.com/blog/bun-v1.4.2) — Lower idle memory, smaller bundles, HTTP/2 in `Bun.serve` (not read: from issue text).
- [NVM for Windows 2.0](https://docs.nvm-windows.com/features/newv2/) — No longer needs admin rights (not read: from issue text).
- [Astro 7.3](https://astro.build/blog/astro-730/) — Framework release (not read: from issue text).
- [ESLint 10.10.0](https://eslint.org/blog/2026/09/eslint-v10.10.0-released/) — Linter release (not read: from issue text).
- [Storybook 10.6](https://github.com/storybookjs/storybook/releases/tag/v10.6.0) — Release notes (not read: from issue text).
- [Vuetify 4.2](https://github.com/vuetifyjs/vuetify/releases/tag/v4.2.0) — Release notes (not read: from issue text).

### Articles and videos

- [The Story of VS Code](https://www.youtube.com/watch?v=kHL3XzjpT5w) — Official documentary on decisions like Electron, LSP and the extension API (not read: from issue text).
- [Half Past Fetch: what await fetch() waits for](https://blog.gaborkoos.com/posts/2026-09-08-Half-Past-Fetch/) — Consequences of fetch resolving on headers (not read: from issue text).
- [10 anti-'slop' moves for frontend projects](https://evilmartians.com/chronicles/ten-anti-ai-slop-moves-for-frontend-projects-going-faster-than-humans-can-review) — Automated checks that reduce how much AI code needs human review (not read: from issue text).
- [The browser's main thread is expensive](https://kciter.so/posts/the-expensive-main-thread/en/) — Splitting, batching, prioritizing and offloading main-thread work (not read: from issue text).
- [Why I ported Moonshine to JavaScript](https://petewarden.com/2026/08/15/why-i-ported-moonshine-to-javascript/) — Low-latency speech-to-text running in the browser (not read: from issue text).
- [How can someone actually change JavaScript?](https://www.youtube.com/watch?v=OkuNJo9tTtg) — Two-minute TC39 process explainer (not read: from issue text).

### Elsewhere

- [GitHub star history API](https://github.blog/changelog/2026-09-04-new-api-endpoint-provides-privacy-safe-star-history-data/) — New privacy-safe endpoint for repo star history (not read: from issue text).
- [Star-History on the new API](https://www.star-history.com/blog/new-github-star-history-api) — Background on charting stars with it (not read: from issue text).
- [Agentic coding: bet on primitives](https://www.robinwieruch.de/agentic-coding-bet-on-primitives/) — Argues agents make low-level primitives (D3) a better bet than high-level libraries (Recharts) (not read: from issue text).
- [You don't need initial-scale=1.0](https://vale.rocks/micros/20260902-1350) — The viewport setting only worked around old iOS quirks (not read: from issue text).
- [Submit ideas for Interop 2027](https://webkit.org/blog/18283/submit-your-ideas-for-interop-2027/) — Call for browser-compatibility pain points (not read: from issue text).

## Packages and tools

- [vitest](https://www.npmjs.com/package/vitest) — Vite-native test runner; v5 adds speed gains, Trace View and `vitest doctor` · area: testing
- [Turbopack](https://nextjs.org/blog/turbopack-chunking) — Next.js bundler whose chunking strategy is explained · area: build-tooling
- [Bun](https://bun.com/blog/bun-v1.4.2) — JS runtime; 1.4.1/1.4.2 lower memory and add HTTP/2 to `Bun.serve` · area: runtime
- [NVM for Windows](https://docs.nvm-windows.com/features/newv2/) — Node version manager for Windows; v2 drops the admin requirement · area: cli-terminal
- [deck.gl](https://www.npmjs.com/package/deck.gl) — GPU data-visualization library; 9.4 extends WebGPU support · area: frontend-ui
- [eslint](https://www.npmjs.com/package/eslint) — JavaScript linter; 10.10.0 released · area: build-tooling
- [ESLint Config Inspector](https://github.com/eslint/config-inspector) — 3.4 adds per-rule timing to find slow lint rules · area: build-tooling
- [dropzone](https://www.dropzone.dev/) — Drag-and-drop upload library; 6.x drops dependencies and fixes chunked-upload corruption · area: frontend-ui
- [Rslib](https://rslib.rs/blog/v1-0) — Rspack-based library build tool; 1.0 handles dual ESM/CJS output and Module Federation · area: build-tooling
- [vgpu](https://vgpu.sh/) — Render WebGPU shaders in the browser or headlessly in Node.js to PNG/MP4 · area: frontend-ui
- [SimpleWebAuthn](https://github.com/MasterKale/SimpleWebAuthn/releases/tag/v14.0.0) — Passkeys library; v14 verifies post-quantum ML-DSA passkeys · area: security
- [GPUIX](https://gpuix.dev/) — GPU-accelerated native desktop apps with React and TypeScript · area: frontend-ui
- [memlab](https://facebook.github.io/memlab/) — Meta's memory-leak finder for browser and Node.js apps · area: observability
- [Astro LilyPond](https://lilypond.ky.fyi/) — Build-time music notation rendering for Astro · area: frontend-ui
- [vue-echarts](https://vue-echarts.dev/) — Vue component for Apache ECharts; 8.3 released · area: frontend-ui

## Worth learning next

- memlab for hunting memory leaks in a Node.js service.
- Fetch body handling and timeouts in Node.js (undici) for HTTP clients.

## Source

- Issue on the web: https://javascriptweekly.com/issues/801
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0823b1967a32e6)
