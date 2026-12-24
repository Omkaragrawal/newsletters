---
title: "JavaScript Weekly #791: Babel 8.0, Vite 8.1, and TypeScript 7.0 RC"
source: "JavaScript Weekly"
date: 2026-06-23
topic: nodejs
tags: [javascript, typescript, build-tools, deno, github-actions, supply-chain]
link: "https://javascriptweekly.com/issues/791"
gmail_thread: "19ef59f77e8f3155"
---

## Summary

A big tooling week: Babel 8.0 ships after eight years as an ESM-only modernisation, the Go-based TypeScript 7.0
compiler reaches release candidate, Vite 8.1 adds an experimental bundled dev mode, and Deno can now package JS
projects as native desktop apps. Also: Node.js security/patch releases on three lines, a TanStack Table refactor
that cut memory 90%, GitHub hardening actions/checkout against "pwn request" patterns, and an MCP server from MDN
for coding agents.

## Key takeaways

- TanStack Table v9 cut memory about 90% on large tables by putting methods on shared prototypes instead of creating closures per row object; the same trick applies to any library that builds many objects.
- Babel 8 is ESM-only and targets roughly ES2023 by default instead of ES5, so older configs relying on heavy down-levelling need review; @babel downloads grew 380x since 7.0 despite SWC/Oxc.
- TypeScript 7.0 RC is the Go-native compiler promising about 10x faster builds; worth trialling on large monorepos and CI.
- actions/checkout v7 refuses to fetch fork PR code in pull_request_target and workflow_run by default, closing a common CI supply-chain hole; check workflows that rely on the old behaviour.
- Deno Desktop packages apps with the OS WebView or a bundled Chromium, cross-compiles, and with --compress shrank a basic app from 65MB to 19MB.
- Node.js v26.3.1 (Current), v24.17.0 and v22.23.0 (LTS) shipped.

## Links

### Headlines

- [Deno Desktop](https://docs.deno.com/runtime/desktop/) — Docs for turning a Deno/JS project (including Next.js or SvelteKit apps) into a self-contained macOS, Windows or Linux app using the system WebView or bundled Chromium. (not read: fetch limit)
- [Babel 8.0.0 released](https://babeljs.io/blog/2026/06/16/8.0.0/) — Release post for the ESM-only, modern-defaults major. (not read: fetch limit)
- [Babel 7.0 announcement](https://babeljs.io/blog/2018/08/27/7.0.0/) — The 2018 release, for comparison. (not read: fetch limit)
- [Announcing TypeScript 7.0 RC](https://devblogs.microsoft.com/typescript/announcing-typescript-7-0-rc/) — Release candidate of the Go-powered TypeScript compiler with much faster builds. (not read: fetch limit)

### In brief

- [Cloudflare temporary accounts](https://blog.cloudflare.com/temporary-accounts/) — Create and deploy a Worker without signing up; it runs for 60 minutes, aimed at AI agents but usable by anyone. (not read: fetch limit)
- [Proposal: localized time formatting for `<time>`](https://github.com/whatwg/html/issues/12591) — WHATWG issue proposing built-in localized/relative formatting on the time element. (not read: fetch limit)
- [GitHub relative-time-element](https://github.com/github/relative-time-element) — GitHub's web component that the proposal is modelled on. (not read: fetch limit)
- [Introducing the MDN MCP server](https://developer.mozilla.org/en-US/blog/introducing-mdn-mcp-server/) — Official MCP server giving coding agents current MDN JS and web docs. (not read: fetch limit)
- [Shared-memory threads for JavaScriptCore (Bun PR)](https://github.com/oven-sh/WebKit/pull/249) — Bun team's proposal for traditional threads in JSC. (not read: fetch limit)
- [Node.js worker_threads docs](https://nodejs.org/api/worker_threads.html#worker-threads) — The worker model the proposal contrasts with. (not read: fetch limit)

### Releases

- [Vite 8.1](https://vite.dev/blog/announcing-vite8-1) — Experimental bundled dev mode for faster startup and reloads on big apps, plus WASM ESM integration. (not read: fetch limit)
- [WebAssembly ESM integration proposal](https://github.com/WebAssembly/esm-integration/blob/main/proposals/esm-integration/README.md) — Spec for importing WASM modules as ES modules. (not read: fetch limit)
- [Astro 7](https://astro.build/blog/astro-7/) — Rust-powered compile pipeline for .astro and Markdown/MDX, and Advanced Routing over the request pipeline. (not read: fetch limit)
- [pnpm 11.7](https://pnpm.io/blog/releases/11.7) — Adds `pnpm install --dry-run` and `--frozen-store` for read-only stores. (not read: fetch limit)
- [pnpm 11.8](https://github.com/pnpm/pnpm/releases/tag/v11.8.0) — Follow-up release notes. (not read: fetch limit)
- [Node.js v26.3.1](https://nodejs.org/en/blog/release/v26.3.1) — Current line patch release. (not read: fetch limit)
- [Node.js v24.17.0](https://nodejs.org/en/blog/release/v24.17.0) — LTS release. (not read: fetch limit)
- [Node.js v22.23.0](https://nodejs.org/en/blog/release/v22.23.0) — Older LTS release. (not read: fetch limit)

### Articles and videos

- [How an underrated refactor saved 90% memory usage](https://tanstack.com/blog/tanstack-table-v9-memory-performance) — TanStack Table v9 moves per-object methods to shared prototypes; benchmarks and a reusable pattern. (not read: fetch limit)
- [window.showDirectoryPicker opens up a whole new world](https://steveharrison.dev/showdirectorypicker-opens-up-a-whole-new-world/) — What web apps can do once users grant access to a local folder. (not read: fetch limit)
- [Open a directory (web.dev pattern)](https://web.dev/patterns/files/open-a-directory) — Reference pattern for the File System Access directory picker. (not read: fetch limit)
- [What are Git worktrees, and why should I use them?](https://github.blog/ai-and-ml/github-copilot/what-are-git-worktrees-and-why-should-i-use-them/) — GitHub explainer on worktrees, newly popular for running parallel AI agents. (not read: fetch limit)
- [TanStack Start: a mental model for Next.js devs](https://www.adarsha.dev/blog/tanstack-mental-model-for-nextjs-developers) — Maps TanStack Start concepts onto Next.js with side-by-side code. (not read: fetch limit)

### Elsewhere

- [33-byte JS signal implementation](https://gist.github.com/GulgDev/7b113b5e971682a6512d96c9c0fdf6da) — A code-golfed reactive signal. (not read: fetch limit)
- [Reddit breakdown of the 33-byte signal](https://www.reddit.com/r/javascript/comments/1uc0scy/33byte_js_signal_implementation/ot4dm0o/) — Comment explaining how it works. (not read: fetch limit)
- [Safer pull_request_target defaults for actions/checkout](https://github.blog/changelog/2026-06-18-safer-pull_request_target-defaults-for-github-actions-checkout/) — checkout v7 blocks common pwn-request patterns by default. (not read: fetch limit)
- [How pull request limits are cutting down the noise](https://github.blog/open-source/maintainers/how-pull-request-limits-are-cutting-down-the-noise/) — Maintainers can cap open PRs per user. (not read: fetch limit)
- [I stored a website in a favicon](https://www.timwehrle.de/blog/i-stored-a-website-in-a-favicon/) — A fun hack packing a site into a favicon. (not read: fetch limit)

## Packages and tools

- [Deno](https://github.com/denoland/deno) — JS/TS runtime; 2.9 (canary) adds desktop app packaging. · area: runtime
- [@babel/core](https://www.npmjs.com/package/@babel/core) — JavaScript transpiler; 8.0 is ESM-only with ~ES2023 default target. · area: build-tooling
- [typescript](https://www.npmjs.com/package/typescript) — 7.0 RC of the Go-native compiler, ~10x faster builds. · area: build-tooling
- [vite](https://www.npmjs.com/package/vite) — 8.1 adds experimental bundled dev mode and WASM ESM integration. · area: build-tooling
- [astro](https://www.npmjs.com/package/astro) — Web framework; 7.0 adds a Rust compile pipeline and Advanced Routing. · area: web-frameworks
- [pnpm](https://www.npmjs.com/package/pnpm) — Package manager; 11.7/11.8 add install --dry-run and --frozen-store. · area: build-tooling
- [@tanstack/table-core](https://www.npmjs.com/package/@tanstack/table-core) — Headless table library; v9 uses ~90% less memory. · area: frontend-ui
- [@github/relative-time-element](https://www.npmjs.com/package/@github/relative-time-element) — Web component for localized relative times. · area: frontend-ui
- [@tanstack/react-start](https://www.npmjs.com/package/@tanstack/react-start) — TanStack Start full-stack React framework. · area: web-frameworks
- [fullcalendar](https://www.npmjs.com/package/fullcalendar) — Google Calendar-style calendar component; 7.0 adds Angular 22 support. · area: frontend-ui
- [Eve](https://vercel.com/blog/introducing-eve) — Vercel's Next.js-like framework for building agents in TypeScript and Markdown. · area: ai-llm
- [js.foresight](https://www.npmjs.com/package/js.foresight) — ForesightJS predicts user intent from pointer/keyboard to prefetch; v4 adds React and Vue packages. · area: frontend-ui
- [Prop for That](https://nerdy.dev/prop-for-that) — Exposes JS-only values (pointer, time, slider value) to CSS as custom properties. · area: frontend-ui
- [kage](https://github.com/tamnd/kage) — Clones JS-rendered sites with a headless browser for offline viewing. · area: cli-terminal
- [goja](https://github.com/dop251/goja) — Pure-Go ECMAScript engine for scripting Go apps without CGo/V8. · area: runtime
- [animejs](https://www.npmjs.com/package/animejs) — Animation engine; 4.5 adds adapters for non-DOM targets like Three.js. · area: frontend-ui
- [ink](https://www.npmjs.com/package/ink) — React for terminal UIs; 7.1 adds suspendTerminal() to hand the TTY to a child process. · area: cli-terminal
- [@nuxt/ui](https://www.npmjs.com/package/@nuxt/ui) — Vue UI library; 4.9 adds useTour and better calendar. · area: frontend-ui
- [nx](https://www.npmjs.com/package/nx) — Monorepo tool; 23.0 lets nx migrate hand migrations to AI agents. · area: build-tooling
- [suncalc](https://www.npmjs.com/package/suncalc) — Sun and Moon position/phase calculations; 2.0 released. · area: utilities
- [actions/checkout](https://github.com/actions/checkout) — v7 refuses fork PR code in pull_request_target/workflow_run by default. · area: security
- [MDN MCP server](https://developer.mozilla.org/en-US/blog/introducing-mdn-mcp-server/) — Gives coding agents up-to-date MDN docs. · area: ai-llm

## Worth learning next

- The prototype-vs-closure memory trade-off in Node.js services that allocate many objects.
- GitHub Actions supply-chain risks: pull_request_target, workflow_run and safe checkout patterns.
- Trialling the TypeScript 7 native compiler in a Node.js backend's CI.

## Source

- Issue on the web: https://javascriptweekly.com/issues/791
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ef59f77e8f3155)
