---
title: "Bytes: Laravel's Big Bet"
source: "Bytes"
date: 2026-12-05
topic: nodejs
tags: [frameworks, rust, structuredclone, coding-agents, digest]
link: "https://bytes.dev/archives/543"
gmail_thread: "1a243322943f47b2"
---

## Summary

Bytes #543 leads with Laravel releasing Rust and Go versions of its framework, and argues framework conventions now matter more than the language, especially when agents write the code. Cool Bits include Next.js 16.5 with experimental Go route handlers, Vercel AI SDK 7.1, workerd as a self-hostable Workers runtime, React Aria 1.23, and an essay on how new models make elaborate AI "software factories" obsolete. The Spot the Bug covers what `postMessage` can't clone.

## Key takeaways

- `postMessage` to a Worker uses structured clone: Maps are fine but functions are not, so a Map holding a function throws `DataCloneError`; strip non-cloneable values before sending.
- Frameworks over languages: shipping the same conventions in PHP, Rust and Go suggests the architecture and opinions are what agents (and teams) benefit from; Laravel claims its Rust version is 18x faster than PHP in internal benchmarks.
- Laravel Rust is built on Axum and Tokio, with compile-time checks for columns, validated input and route URLs, plus queues, durable workflows, broadcasting and OpenTelemetry.
- AI SDK 7.1 adds harness adapters for other coding agents, provider-independent bash and fetch tools, streaming speech and a WebSocket transport for `useChat`; Vercel commits to one major release a year.
- The "bitter lesson" for AI workflows: heavy factories, prompt scaffolding and spec pipelines get overtaken by each stronger model; keep only the customisation the current model still needs.

## Links

### The main thing

- [Introducing Laravel for Rust](https://laravel.com/blog/introducing-laravel-for-rust) — Beta full-stack Rust framework that reworks Laravel's features idiomatically on Axum/Tokio, aimed at AI-assisted development.
- [Introducing Laravel for Go](https://laravel.com/blog/introducing-laravel-for-go) — The Go counterpart announced the same week (not read: from issue text).
- [Next.js 16.5](https://nextjs.org/blog/next-16-5) — Release adding experimental Go route handlers (not read: from issue text).

### Cool bits

- [The beauty of CSS mixins](https://patrickbrosset.com/articles/2026-11-25-the-beauty-of-css-mixins/) — Patrick Brosset on native CSS mixins (not read: from issue text).
- [React Aria 1.23.0](https://react-aria.adobe.com/releases/v1-23-0) — Adds ProgressList and Wizard components for multi-step flows (not read: from issue text).
- [The bitter lesson ate your AI factory](https://zmievsa.org/posts/the-bitter-lesson-ate-your-ai-factory/) — Argues elaborate agent workflows are outperformed by each new model and often hold strong models back; follow lab releases and assume your workflow is already obsolete.
- [workerd](https://workerd.dev/) — The open-source runtime behind Cloudflare Workers, positioned for self-hosted distributed Durable Objects.
- [AI SDK 7.1](https://vercel.com/blog/ai-sdk-7-1) — New harness adapters, realtime audio, WebSocket chat transport and a yearly-major release policy.
- [Rex is available to everyone](https://www.superlogical.com/updates/rex-available-to-everyone) — General availability of Rex (not read: from issue text).
- [Building the world's fastest signals library](https://isograph.dev/blog/2026/12/03/building-the-worlds-fastest-signals-library/) — How the Pico signals library was optimised (not read: from issue text).
- [Why is everything moving to Rust?](https://elian.codes/blog/26-12-03-why-is-everything-moving-to-rust) — Explainer on the wave of JS tooling and frameworks moving to Rust (not read: from issue text).

## Packages and tools

- [Laravel Rust](https://laravel.com/blog/introducing-laravel-for-rust) — Laravel conventions as a Rust web framework (beta) on Axum and Tokio · area: web-frameworks
- [Next.js](https://www.npmjs.com/package/next) — React framework; 16.5 adds experimental Go route handlers · area: web-frameworks
- [ai](https://www.npmjs.com/package/ai) — Vercel AI SDK; 7.1 adds harness adapters, realtime audio and WebSocket `useChat` transport · area: ai-llm
- [workerd](https://github.com/cloudflare/workerd) — Open-source Cloudflare Workers runtime, self-hostable · area: runtime
- [react-aria](https://www.npmjs.com/package/react-aria) — Accessible React primitives; 1.23 adds ProgressList and Wizard · area: frontend-ui
- [Pico signals](https://isograph.dev/blog/2026/12/03/building-the-worlds-fastest-signals-library/) — Signals library claimed to be the fastest · area: frontend-ui

## Worth learning next

- Structured clone rules for `worker_threads` and `MessageChannel` in Node.js.
- Running Workers-style code on self-hosted workerd vs Node.js.

## Source

- Issue on the web: https://bytes.dev/archives/543
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a243322943f47b2)
