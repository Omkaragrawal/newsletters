---
title: "API calls as GIFs, silent Next.js bugs, lessons from building a bot, and more!"
source: "DEV Community Newsletter"
date: 2026-06-03
topic: nodejs
tags: [community-digest, nextjs, caching, rag, bun]
link: ""
gmail_thread: "19e8b1acd406657f"
---

## Summary

DEV's weekly newsletter with its top 7 featured posts and two discussion threads. The most useful items for a backend engineer are a field report on four Next.js 16 upgrade changes that break apps without throwing, a guide to which data belongs in which caching layer, and a Node.js sidecar for image compression in a Laravel app. The rest covers what an LLM API call does under the hood, a personal RAG bot, when a side project is production ready, Bun moving from Zig to Rust, and keeping your own reasoning sharp while using AI.

## Key takeaways

- Next.js 16 silently ignores `middleware.ts`: rename it and its export to `proxy.ts` / `proxy`, or your middleware simply stops running.
- In Next.js 16, single-argument `revalidateTag` falls back to legacy behaviour; pass the second argument and turn on strict TypeScript so the old call becomes a compile error.
- `next lint` is gone, and CI that called it can pass while linting nothing; call ESLint directly in scripts and CI.
- `params`, `searchParams`, `cookies()`, `headers()` and `draftMode()` must now be awaited; synchronous reads break on the first real request, not at build time.
- A personal RAG bot sounds like its owner because of what retrieval feeds it: the dataset shapes the voice more than the model does.

## Links

### Discussions

- [AI Won't Save You From Forgetting How to Think](https://dev.to/olehvolos/ai-wont-save-you-from-forgetting-how-to-think-55mp) — Argues that handing thinking to AI erodes reasoning in a way nothing flags, and that deliberate practice such as DSA problems keeps you able to check AI output instead of trusting it.
- [How Are Developers Actually Using AI At Work?](https://dev.to/sylwia-lask/how-are-developers-actually-using-ai-at-work-4g9c) — An open thread asking developers how they really use AI tools day to day. (not read: fetch limit)

### Top 7 of the week

- [An LLM API call, in 4 GIFs](https://dev.to/jasmin/an-llm-api-call-in-4-gifs-33b1) — A visual walk through what happens when you call an LLM API, from the request shape to how tokens are counted and billed. (not read: fetch limit)
- [What Building My Own AI Bot Taught Me About Generative AI](https://dev.to/dannwaneri/what-building-my-own-ai-bot-taught-me-about-generative-ai-57il) — The author built a RAG bot over about 50,000 of his own saved X posts and found its voice came from what retrieval pulled in; he calls the model a compositor and the dataset the author, says fluent output hides bad data, and criticises AI detectors as classifiers that flag formal human writing.
- [Next.js 16 Broke My App in 4 Places and None of Them Threw an Error](https://dev.to/shubhradev/nextjs-16-broke-my-app-in-4-places-and-none-of-them-threw-an-error-51mn) — Four silent upgrade breaks and their fixes: middleware renamed to proxy, two-argument `revalidateTag`, the removed `next lint` command, and request APIs that must now be awaited.
- [Anyone Can Make Software Now. But When Does a Side Project Become Production Ready?](https://dev.to/viktor_koves/anyone-can-make-software-now-but-when-does-a-side-project-become-production-ready-37n1) — Looks at the gap between how fast AI lets you build and what it takes to ship software real users can rely on. (not read: fetch limit)
- [Why Bun Leaving Zig is Great for Zig](https://dev.to/dayvster/why-bun-leaving-zig-is-great-for-zig-hl2) — A contrarian take on Bun's rewrite from Zig to Rust, arguing the move could be good for the Zig ecosystem and walking through possible outcomes. (not read: fetch limit)
- [How I Smashed Image Compression in Laravel Using Node.js](https://dev.to/msulaimanmisri/how-i-smashed-image-compression-in-laravel-using-nodejs-4pgb) — Fixes slow uploads in a Laravel app by handing image compression to a Node.js process, rethinking which part of the stack owns that work. (not read: fetch limit)
- [Caching Layers in 2026: CDN, App, DB, Query: What Goes Where](https://dev.to/gabrielanhaia/caching-layers-in-2026-cdn-app-db-query-what-goes-where-4p4m) — Breaks down the CDN, application, database and query caching layers with a decision matrix for placing each kind of data. (not read: fetch limit)

## Packages and tools

- [Next.js](https://www.npmjs.com/package/next) — React framework; v16 renames middleware to proxy, removes `next lint` and makes request APIs async · area: web-frameworks
- [ESLint](https://www.npmjs.com/package/eslint) — JavaScript linter, now called directly instead of through `next lint` · area: build-tooling
- [Bun](https://github.com/oven-sh/bun) — JavaScript runtime and toolkit, being rewritten from Zig to Rust · area: runtime
- [Laravel](https://github.com/laravel/laravel) — PHP web framework, paired here with a Node.js image compression service · area: web-frameworks

## Worth learning next

- Auditing a framework major-version upgrade for silent behaviour changes (feature flags, strict types, CI checks that can't pass vacuously).
- Placing data in CDN, app, database and query caches for a Node.js API, and how invalidation differs per layer.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e8b1acd406657f)
