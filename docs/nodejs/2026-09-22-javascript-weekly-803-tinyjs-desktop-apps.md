---
title: "JavaScript desktop apps in under 10MB"
source: "JavaScript Weekly"
date: 2026-09-22
topic: nodejs
tags: [javascript, desktop-apps, npm-security, ci, supply-chain-security]
link: "https://javascriptweekly.com/issues/803"
gmail_thread: "1a0ca4f1e08d0ddd"
---

## Summary

Issue 803. The lead is tinyjs, a way to build JavaScript desktop apps under 10 MB on a txiki.js backend with a native webview, compared with Electrobun, Perry, Electron, Deno Desktop and Neutralinojs. Other items: persistent DuckDB in the browser via OPFS, how Linear cut CI time after agents quadrupled its tests, npm's new stage-only tokens, Node.js 26.10.0 adding `util.debounce`/`throttle`, a constant-time crypto library undermined by V8, and how a Google analyst infiltrated the group behind the Mini Shai-Hulud supply chain attacks. Sponsor items and classifieds are left out.

## Key takeaways

- Agents grow test suites and CI bills: Linear rewrote type-aware ESLint rules as plain AST checks (55% less lint time, easing a move to Oxlint) and selectively disabled Vitest isolation (17% monthly saving).
- npm stage-only tokens let CI stage a release that a maintainer approves with 2FA, a path for projects not yet on trusted publishing.
- GitHub Actions' new cache-mode setting limits cache access per workflow or job, defending against the cache poisoning that compromised TanStack's npm packages in May.
- Node.js 26.10.0 (Current) adds `util.debounce` and `util.throttle`.
- Branchless JavaScript is not automatically constant-time: V8's handling of booleans and -0 can leak secrets through cache behaviour.
- Evan You disputes Lovable's benchmark for its Rust rewrite of Vite's dev server and predicts AI will have everyone maintaining their own "slop fork".

## Links

- [tinyjs](https://tinyjs.app/) — Desktop app toolkit with a txiki.js backend (full system access including FFI), native webview rendering and small signed macOS, Linux and Windows builds.
- [txiki.js](https://github.com/saghul/txiki.js/) — Small JavaScript runtime that powers the tinyjs backend.
- [Electrobun](https://blackboard.sh/electrobun/) — Richer multi-window and GPU features with a larger TypeScript runtime, or a native main process in Zig, Rust, Go or Odin.
- [Perry](https://www.perryts.com/) — TypeScript-to-native AOT compiler rendering AppKit, Win32 and GTK4 widgets.
- [Electron](https://www.electronjs.org/) — Powerful but produces executables several times larger.
- [Deno Desktop](https://deno.com/blog/v2.9#deno-desktop) — Experimental desktop app support in Deno 2.9.
- [Neutralinojs](https://neutralino.js.org/) — Even smaller apps, but no general-purpose privileged JS backend by design.
- [Persistent databases in the browser with DuckDB-Wasm and OPFS](https://duckdb.org/2026/09/18/opfs-wasm) — Running DuckDB in the browser with a database file that survives reloads via the Origin Private File System.
- [Origin Private File System (MDN)](https://developer.mozilla.org/en-US/docs/Web/API/File_System_API/Origin_private_file_system) — The browser storage API used for persistence.
- [How Linear reworked its CI for 4x the tests](https://linear.app/now/ci-bottleneck-reworked) — Lint and test-isolation changes that cut CI time and cost.

### In brief

- [Lovable's faster previews](https://lovable.dev/blog/faster-previews-oj) — Lovable rewrote Vite's dev server in Rust.
- [Introducing OJ](https://rapha.land/introducing-oj/) — The author's post on the Rust dev server.
- [Evan You disputes the OJ benchmark](https://socket.dev/blog/oj-vite-rust) — Coverage of the pushback and the "slop fork" prediction.
- [npmchart.com](https://www.npmchart.com/) — Plots downloads, releases and repo activity for npm packages and compares them.
- [Stage-only npm tokens](https://github.blog/changelog/2026-09-18-stage-only-npm-tokens-for-safer-automation/) — Tokens that stage a release for 2FA approval.
- [npm trusted publishing](https://docs.npmjs.com/trusted-publishers) — OIDC-based publishing without long-lived tokens.

### Releases

- [Turborepo 2.11](https://turborepo.dev/blog/2-11) — Experimental Rust, Python and Go in the task graph; up to 4x faster startup.
- [ESLint 10.11.0](https://eslint.org/blog/2026/09/eslint-v10.11.0-released/) — Faster startup and linting.
- [Node.js 26.10.0](https://nodejs.org/en/blog/release/v26.10.0) — Current release with new util helpers.
- [util.debounce/throttle PR](https://github.com/nodejs/node/pull/65899) — The Node core PR adding them.
- [billboard.js 4.1](https://netil.medium.com/billboard-js-4-1-0-live-resizing-configurable-subchart-react-subpath-csp-safe-worker-e1a6fd0ece88), [QuickJS-ng 0.17.0](https://github.com/quickjs-ng/quickjs/releases/tag/v0.17.0), [VueUse 15.0](https://github.com/vueuse/vueuse/releases/tag/v15.0.0) — Other releases.

### Articles and videos

- [An undercover analyst infiltrated the gang behind Mini Shai-Hulud](https://www.wired.com/story/an-undercover-google-analyst-infiltrated-a-notorious-supply-chain-hacking-gang/) — How Google monitored and disrupted the supply chain attack group.
- [Two WA men charged (AFP)](https://www.afp.gov.au/news-centre/media-release/two-wa-men-charged-following-afp-fbi-wapf-disruption-alleged-global) — The arrests that followed.
- [The V8 runtime undermined my constant-time JavaScript library](https://soatok.blog/2026/09/12/the-v8-javascript-runtime-undermined-my-constant-time-javascript-library/) — Cache side channels from V8 quirks.
- [Do frameworks matter anymore?](https://brookslybrand.com/posts/do-frameworks-matter-anymore/) — With AI you either use a framework or your agent invents one ad hoc.
- [We are all product engineers now](https://seldo.com/posts/we-are-all-product-engineers-now) — Understanding customer needs as a core developer skill.
- [Is AI changing how JavaScript itself gets designed?](https://www.youtube.com/watch?v=_iVDudRDS-4) — A short take from TC39 delegate Michael Ficarra.
- [Solid 2.0: it's the little things](https://www.brenelz.com/posts/solidjs-its-the-little-things/) and [Solid 2.0 RC](https://www.solidjs.com/blog/solid-2-0-rc-the-big-reveal) — What changes in SolidJS 2.0.
- [How Notion handles concurrent editing with CRDTs](https://www.notion.com/blog/how-notion-handles-concurrent-editing-with-crdts) — Notion's CRDT approach.

### Code and tools

- [Plotly.js 4](https://plotly.com/blog/announcing-plotly-js-4-plotly-py-7/) — Built-in TypeScript types, quiver plots, CSS Color 4, MapLibre instead of Mapbox GL.
- [Transformers.js 4.3](https://github.com/huggingface/transformers.js/releases/tag/4.3.0) — Structured output, WebGPU on Safari 26+, DeepSeek v4; [docs](https://huggingface.co/docs/transformers.js/index) and an [agent skill](https://github.com/huggingface/transformers.js/blob/main/.ai/skills/transformers-js/SKILL.md).
- [207 Apache-2.0 WebGPU kernels](https://huggingface.co/blog/webgpu-kernels) — Matmul, attention and quantisation ops.
- [@shadcn/lint](https://github.com/shadcn-ui/lint) — Agent-first Tailwind lint rules.
- [Devframe](https://devfra.me/posts/pluggable-extensible-playful-devtools) — Framework for building devtools that mount anywhere.
- [Mailflare](https://github.com/hieunc229/mailflare) — Self-hosted inbox on Cloudflare Workers, D1 and R2.
- [gridstack.js 14.0](https://github.com/gridstack/gridstack.js/releases/tag/v14.0.0) — Adds a list mode ([demos](https://gridstackjs.com/demo/index.html)).
- [image-dimensions](https://github.com/sindresorhus/image-dimensions), [Feedsmith 3.0](https://feedsmith.dev/) — Small utilities.

### Elsewhere

- [Neat annotations](https://neat-annotations.syabro.com/) — Pure CSS hand-drawn annotations.
- [The senior engineer death spiral](https://sunilpai.dev/posts/the-senior-engineer-death-spiral/) — Going dark to prove yourself in a new role leads to burnout.
- [Simon Willison on Jev](https://simonwillison.net/2026/Sep/21/jev/) — The decision model that returns only probabilities, choices and scores.
- [GitHub Actions cache-mode](https://socket.dev/blog/github-actions-cache-mode) — Per-workflow cache access limits.
- [TanStack npm supply chain postmortem](https://tanstack.com/blog/npm-supply-chain-compromise-postmortem) — The cache-poisoning compromise from May.

## Packages and tools

- [txiki.js](https://github.com/saghul/txiki.js/) — Tiny JavaScript runtime used by tinyjs · area: runtime
- [Oxlint](https://oxc.rs/docs/guide/usage/linter) — Fast Rust-based JavaScript linter Linear moved to · area: build-tooling
- [vitest](https://www.npmjs.com/package/vitest) — Test runner; selectively disabling isolation cut Linear's CI cost · area: testing
- [eslint](https://www.npmjs.com/package/eslint) — 10.11.0 improves startup and lint speed · area: build-tooling
- [turbo](https://www.npmjs.com/package/turbo) — Turborepo 2.11 adds experimental Rust, Python and Go tasks · area: build-tooling
- [@huggingface/transformers](https://www.npmjs.com/package/@huggingface/transformers) — Transformers.js 4.3 adds structured output and Safari WebGPU · area: ai-llm
- [plotly.js](https://www.npmjs.com/package/plotly.js) — v4 ships its own types and quiver plots · area: frontend-ui
- [@duckdb/duckdb-wasm](https://www.npmjs.com/package/@duckdb/duckdb-wasm) — DuckDB in the browser with OPFS persistence · area: databases-orms
- [drizzle-paradedb](https://github.com/paradedb/drizzle-paradedb) — ParadeDB full-text search integration for Drizzle on Postgres · area: databases-orms
- [gridstack](https://www.npmjs.com/package/gridstack) — Drag-and-drop dashboard layouts; v14 adds list mode · area: frontend-ui
- [image-dimensions](https://www.npmjs.com/package/image-dimensions) — Reads image size from minimal bytes · area: utilities
- [feedsmith](https://www.npmjs.com/package/feedsmith) — Parse and generate RSS, Atom and JSON feeds · area: utilities

## Worth learning next

- Move your npm publishing to trusted publishing or stage-only tokens and set GitHub Actions cache-mode.
- Profile your CI for lint and test-isolation costs as AI-written tests grow.

## Source

- Issue on the web: https://javascriptweekly.com/issues/803
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0ca4f1e08d0ddd)
