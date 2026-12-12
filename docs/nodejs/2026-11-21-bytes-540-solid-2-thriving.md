---
title: "Bytes: Solid 2.0 is thriving"
source: "Bytes"
date: 2026-11-21
topic: nodejs
tags: [javascript, frontend-frameworks, tooling, coding-agents]
link: "https://bytes.dev/archives/540"
gmail_thread: "1a1facccf8a8249a"
---

## Summary

Bytes issue 540 leads with the Solid 2.0 release, which folds server functions into the core, retires the SolidStart meta-framework in favour of a Vite plugin, and makes diagnostics for coding agents a first-class feature. Short items cover built-in CSS/HTML in Webpack, a faster Node.js URL parser, agent-oriented tooling and testing AI apps deterministically in CI.

## Key takeaways

- Solid 2.0 moves server functions into the framework core; dev server, SSR and builds are handled by a Vite plugin, shrinking the API surface.
- Development builds report errors with location, a suggested fix and pointers to agent skills, an example of designing tooling output for coding agents.
- Upcoming experiments: a compile-to-Solid language that turns runtime warnings into compiler errors, and server components that send HTML diffs instead of JSON.
- ada 4.1, the URL parser used by Node.js, is about 2x faster on real-world URLs.
- Webpack now supports CSS and HTML natively.
- An AI emulator for CI lets you test LLM features with scripted, deterministic responses instead of live model calls.

## Links

### The Main Thing

- [Solid 2.0: The Long Hold](https://www.solidjs.com/blog/solid-2-0-the-long-hold/) — Ryan Carniato's release post: after five years Solid 2.0 is stable, with async built into the reactive graph (automatic promise states and fewer race conditions), server functions for RPC, diagnostics designed for coding agents, and a smaller set of primitives.
- [ReactiveScript](https://reactivescript.dev/) — A small language in `.rx` files that encodes Solid 2.0's reactive rules as language rules, so common mistakes become static errors before the code runs; it compiles to plain Solid 2.0 and works with existing Solid libraries.

### Cool Bits

- [CSS and HTML Are Built In](https://webpack.js.org/blog/2026-11-16-css-and-html-are-built-in/) — webpack 5.109.0 can import stylesheets and use HTML pages as entry points without extra loaders or plugins; the post lists which packages this replaces, how Sass and Tailwind still fit in, and codemods for migrating.
- [Lighting That Feels Just Right](https://blog.maximeheckel.com/posts/lighting-that-feels-just-right/) — An explainer on real-time global illumination for browser 3D work, covering screen-space GI with raymarching, its limits, and probe-based GI for more accurate indirect light, plus reflections and sky light.
- [Speeding up code review with `small-change`](https://lethain.com/small-changes/) — Will Larson describes how Imprint handles a 4x rise in merged PRs (with fewer incidents) by defining a `small-change` class of PRs, gated by size and author criteria, that get a faster review path while staying compliant.
- [Words, from Pierre](https://diffs.com/words) — Demo and docs for `@pierre/words`, a WebAssembly streaming Markdown renderer for GitHub Flavored Markdown that renders straight to HTML with incremental updates, low memory use and optional syntax highlighting.
- [Fast is a design decision](https://shannadige.com/blog/performance-is-design/) — Argues that now anyone can build a site, speed is a design choice: content distance, how HTML is generated, caching and JavaScript cost all shape the user's experience, and designers should work with performance engineers early.
- [On Drawing Icons](https://pierre.computer/writing/on-drawing-icons) — Mark Otto on redesigning Pierre's icon set into more than 1,200 icons at three sizes, and the Figma to canonical SVG to React pipeline built around it.
- [ada v4.1.0 release](https://github.com/ada-url/ada/releases/tag/v4.1.0) — Release notes for the WHATWG URL parser used by Node.js and Cloudflare Workers: mainly speed work (SIMD and AVX-512 parsing, faster percent-decoding), a new URLPatternList, and URLPattern and IDNA fixes.
- [shadcn lint](https://github.com/shadcn-ui/lint) — Repo for `@shadcn/lint`, an agent-first linter for Tailwind v4 design systems in React, Vue or Svelte; you define allowed styling, and when an agent breaks a rule the error explains it and suggests a fix based on your components and theme.
- [emulate: AI Responses](https://emulate.dev/docs/ai) — Docs for Vercel Labs' emulator, a local stand-in for OpenAI and Anthropic style APIs in CI and offline sandboxes that returns scripted, deterministic responses (text, images, audio, video) without network access or real API keys.
- [Epic Megabundle (Kent C. Dodds)](https://www.youtube.com/watch?v=7jdFbg3Ijq8) — A tongue-in-cheek music video from Kent C. Dodds promoting his Epic Web course bundle, linked as a joke about "deterministic but realistic" lyrics.

## Packages and tools

- [solid-js](https://www.npmjs.com/package/solid-js) — Reactive UI framework; 2.0 is stable with async in the reactive graph, server functions in core and agent-oriented diagnostics. · area: frontend-ui
- [vite-plugin-solid](https://www.npmjs.com/package/vite-plugin-solid) — Solid's Vite plugin, which now handles the dev server, SSR and builds in place of SolidStart. · area: build-tooling
- [SolidStart](https://start.solidjs.com/) — Solid's meta-framework, now being sunset as its features move into core and the Vite plugin. · area: web-frameworks
- [ReactiveScript](https://reactivescript.dev/) — Language that compiles to Solid 2.0 and turns reactivity warnings into compile-time errors. · area: frontend-ui
- [webpack](https://www.npmjs.com/package/webpack) — Bundler; 5.109.0 adds built-in CSS and HTML support, removing the need for several loaders and plugins. · area: build-tooling
- [three](https://www.npmjs.com/package/three) — 3D graphics library for the browser, the setting for the global illumination article. · area: frontend-ui
- [@pierre/words](https://www.npmjs.com/package/@pierre/words) — WebAssembly streaming Markdown renderer, claimed 17x faster than markdown-it. · area: frontend-ui
- [markdown-it](https://www.npmjs.com/package/markdown-it) — Popular Markdown parser used as the comparison baseline. · area: utilities
- [ada](https://github.com/ada-url/ada) — WHATWG URL parser in C++ used by Node.js; v4.1 is about 2x faster on real-world URLs. · area: runtime
- [@shadcn/lint](https://www.npmjs.com/package/@shadcn/lint) — Agent-first Tailwind v4 design-system linter with fix suggestions. · area: frontend-ui
- [emulate](https://emulate.dev/) — Vercel Labs' local API emulator for CI, including deterministic AI responses for testing LLM features. · area: testing
- [Clerk](https://clerk.com/) — Hosted authentication and user management, cited as an integration that is easier to build on Solid 2.0. · area: security
- [@sentry/solid](https://www.npmjs.com/package/@sentry/solid) — Sentry's Solid SDK for error and performance monitoring, the other integration named. · area: observability

## Worth learning next

- Making Node.js service errors and CLI output agent-friendly (clear location, cause and fix).
- Deterministic testing of LLM-backed endpoints with recorded or scripted responses.

## Source

- Issue on the web: https://bytes.dev/archives/540
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1facccf8a8249a)
