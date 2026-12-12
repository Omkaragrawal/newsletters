---
title: "Bytes: Parcel's Big Rust Wave"
source: "Bytes"
date: 2026-11-06
topic: nodejs
tags: [javascript-ecosystem, rust, build-caching, security-releases, bytes]
link: "https://bytes.dev/archives/536"
gmail_thread: "1a1b1bf03b73b6ef"
---

## Summary

Issue #536 leads with the Parcel 3 alpha, a ground-up Rust rewrite of the bundler with no dependency on Node at all: CLI, dev server, transformers, bundler and optimisers ship as one binary under 30 MB. The team cites Node's inability to share memory across threads and AI being good at writing tedious Rust as the reasons. The rest of the issue flags Node.js security releases for the 22, 24 and 26 lines, a GitHub Actions hardening guide, Remix v3.2 with CSP support and Chrome's HTML-in-Canvas API.

## Key takeaways

- Parcel 3 claims up to 100x faster cold builds (React Spectrum docs went from 87.6 s to 810 ms) and 2.5x-6.6x less memory; install size drops from about 120 MB plus hundreds of npm deps to a single <30 MB binary.
- It removes the disk cache: when builds are fast enough, cache invalidation becomes the bottleneck and a source of bugs, so it keeps only in-memory incremental rebuilds.
- Plugins use a stable C interface (Rust, Go, Swift), with simple JS/TS plugins running in an embedded QuickJS runtime.
- The JS tooling trend continues: core tools move to native code (Rust), and Node becomes the host for configuration rather than the engine.
- Node.js announced HIGH-severity security releases for v22, v24 and v26 (details embargoed until 11 November); plan to patch runtimes promptly.
- The 11 November Node.js release fixed mostly HTTP/2 and TLS flaws (remote session aborts, memory and file-descriptor leaks to peers, an uncaught TLS exception), so HTTP/2 servers are the priority to patch.
- Remix v3.2 adds Content Security Policy support; Socket published guidance on hardening GitHub Actions against outside threats.
- Spot the bug: a queue's `peek()` must return the first item (`list[0]`), not the last, for FIFO semantics.

## Links

### The Main Thing

- [Announcing Parcel 3 alpha](https://v3.parceljs.org/blog/v3-alpha/) — The Parcel team's launch post for the Rust rewrite: up to 100x faster than v2 with much lower memory use, native plugins in Rust, Go, Swift or C plus a small runtime for JS/TS plugins, no disk cache, and improved code splitting, tree shaking, library mode and centralised config. It can be tried side by side with Parcel 2.

### Cool Bits

- [Rebuilding the global town square from scratch](https://blog.x.com/en/engineering/rebuilding-the-global-town-square-from-scratch) — X's engineering team explains replacing three separate web servers with a single Vite, React and Fastify server that renders HTML for people, crawlers and link previews alike, cutting time to first post on slow connections from over 22 s to about 2.7 s, rolled out gradually by country.
- [Ink](https://siliconjungle.github.io/ink-spec-site/) — Spec site for Ink, an MIT-licensed typed language for state and computation that keeps locally checked proofs for its optimisations and a growing knowledge base of rewrites, so programs can target CPU or GPU without manual rewrites; still a prototype.
- [Node.js November 2026 security releases](https://nodejs.org/en/blog/vulnerability/november-2026-security-releases) — The advisory for the 22.x, 24.x and 26.x patch releases of 11 November; most fixes are in HTTP/2 and TLS, including remote session aborts, server memory and file descriptor leaks to peers, a use-after-free in stream teardown and a remotely triggerable uncaught TLS exception.
- [HTML-in-Canvas in Chrome 157](https://developer.chrome.com/blog/html-in-canvas) — Chrome's post on the now-stable API that renders live, interactive and accessible DOM subtrees into 2D, WebGL and WebGPU canvases, keeping text, form controls, find-in-page and translation working; Three.js and Babylon.js already support it.
- [Remix v3.2.0 release](https://github.com/remix-run/remix/releases/tag/remix@3.2.0) — Release notes for Remix 3.2: a new `csp()` middleware that issues a per-request nonce, sets matching policy headers and handles generated scripts and styles, plus better mocking in `remix/test` and assorted fixes.
- [Hardening GitHub Actions Against Outside Threats](https://socket.dev/blog/hardening-github-actions-against-outside-threats) — Socket's practical guide to CI supply-chain defence: pin actions to full commit SHAs, default GITHUB_TOKEN to no permissions, never build untrusted code in pull_request_target, avoid expression injection in run steps, guard caches, isolate self-hosted runners, verify third-party scripts and limit runner egress.
- [OpenAI to acquire Pierre Computer Company](https://openai.com/index/openai-to-acquire-pierre/) — OpenAI's announcement that it will buy Pierre, maker of the open-source Trees and Diffs libraries and Code Storage, to strengthen how Codex builds, reviews and understands code; the libraries stay open source and the deal awaits regulatory approval.
- [BUI](https://github.com/ppmpreetham/BUI) — A GPL project that lifts Blender's user interface out of Blender into a standalone C-core library, usable from Python, Rust, JavaScript/React, C/C++ or Dear ImGui, drawing natively on CPU or GPU with no webview.
- [Introducing Gemini Omni 1.2 Flash](https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemini-omni-1-2-flash/) — Google's release of a video model that generates native 15-second clips with better consistency, multi-turn conversational editing, improved lip-sync and about 30% lower pricing, available through the Gemini API and Google Cloud.

## Packages and tools

- [parcel](https://www.npmjs.com/package/parcel) — Zero-config bundler; v3 alpha is a ground-up Rust rewrite shipped as one sub-30 MB binary with native plugins and no disk cache. · area: build-tooling
- [lightningcss](https://www.npmjs.com/package/lightningcss) — Rust CSS parser, transformer and minifier from the Parcel team. · area: build-tooling
- [SWC](https://swc.rs/) — Rust-based JavaScript and TypeScript compiler that Parcel builds on. · area: build-tooling
- [QuickJS](https://bellard.org/quickjs/) — Small embeddable JavaScript engine; Parcel 3 embeds it to run simple JS/TS plugins. · area: runtime
- [vite](https://www.npmjs.com/package/vite) — Frontend build tool and dev server, named as Parcel 3's main competitor and used in the X.com rebuild. · area: build-tooling
- [Rspack](https://rspack.rs/) — Rust webpack-compatible bundler, the other competitor Bytes names. · area: build-tooling
- [Node.js](https://nodejs.org/) — JavaScript runtime; 22.x, 24.x and 26.x got HIGH-severity HTTP/2 and TLS security fixes on 11 November 2026. · area: runtime
- [fastify](https://www.npmjs.com/package/fastify) — Fast Node.js web framework used for X.com's new single web server. · area: web-frameworks
- [remix](https://www.npmjs.com/package/remix) — Full-stack web framework; v3.2 adds `csp()` middleware for Content Security Policy and a ~10% smaller component runtime. · area: web-frameworks
- [Ink](https://siliconjungle.github.io/ink-spec-site/) — Experimental typed language with locally checked optimisation proofs. · area: utilities
- [Pierre Diffs](https://diffs.com/) — Pierre's open-source code diff rendering library, already used by Codex. · area: frontend-ui
- [BUI](https://github.com/ppmpreetham/BUI) — Blender's UI extracted as a standalone multi-language desktop UI library. · area: frontend-ui
- [Gemini Omni 1.2 Flash](https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemini-omni-1-2-flash/) — Google video generation model with 15-second clips and conversational editing via the Gemini API. · area: ai-llm

## Worth learning next

- Hardening GitHub Actions workflows for a Node.js service (pinned action SHAs, least-privilege tokens).
- Automating Node.js runtime patch upgrades in Docker base images.

## Source

- Issue on the web: https://bytes.dev/archives/536
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1b1bf03b73b6ef)
