---
title: "ES.next News: Turbopack vs. Vite; ESLint v8.27.0"
source: "ES.next News"
date: 2022-11-08
topic: nodejs
tags: [esnext-news, turbopack, vite, benchmarks, eslint]
link: ""
gmail_thread: "184579873491e6cf"
---

## Summary

The main story is Evan You's benchmark questioning Vercel's claim that Turbopack is ten times faster than Vite, since Vercel had not published its benchmarks. The issue also covers ESLint 8.27.0 and its two new rules.

## Key takeaways

- Vercel's speed claims for Turbopack came without published benchmarks, so Evan You built his own comparison of HMR using Next 13 and Vite 3.2.
- Treat vendor performance headlines with care until the benchmark setup is public and reproducible.
- ESLint 8.27.0 adds `no-new-native-nonconstructor`, which catches `new BigInt()` and `new Symbol()` (both throw); it will replace `no-new-symbol` in `eslint:recommended` in the next major.
- ESLint 8.27.0 also adds `no-empty-static-block`, which flags empty ES2022 class `static {}` blocks.

## Links

- [Is Turbopack really 10 times faster than Vite?](https://github.com/yyx990803/vite-vs-next-turbo-hmr/discussions/8) — Evan You's GitHub discussion and benchmark repo testing Vercel's Turbopack speed claims against Vite with Next 13 and Vite 3.2. (summary from the issue)
- [ESLint v8.27.0 released](https://eslint.org/blog/2022/11/eslint-v8.27.0-released/) — Release post introducing the `no-new-native-nonconstructor` and `no-empty-static-block` rules. (summary from the issue)

## Packages and tools

- [Turbopack](https://turbo.build/pack) — Vercel's Rust bundler whose speed claims are being benchmarked. · area: build-tooling
- [vite](https://www.npmjs.com/package/vite) — Dev server and build tool; 3.2 used in the HMR comparison. · area: build-tooling
- [next](https://www.npmjs.com/package/next) — Next.js 13, the Turbopack-based setup in the comparison. · area: web-frameworks
- [eslint](https://www.npmjs.com/package/eslint) — JavaScript linter; 8.27.0 adds no-new-native-nonconstructor and no-empty-static-block. · area: build-tooling

## Worth learning next

- Learn how to benchmark HMR and dev-server startup fairly (cold vs warm cache, module counts).
- Review class static initialisation blocks and when they help.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/184579873491e6cf)
