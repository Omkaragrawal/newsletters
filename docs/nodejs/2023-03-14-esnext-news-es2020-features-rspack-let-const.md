---
title: "ES.next News: All ES2020+ features; new Rust-based JS bundler; making let/const faster"
source: "ES.next News"
date: 2023-03-14
topic: nodejs
tags: [esnext-news, javascript, typescript, bundlers, v8]
link: ""
gmail_thread: "186e079b70f2018a"
---

## Summary

A short issue: a recap of every JavaScript and TypeScript feature added since 2020, the launch of ByteDance's Rust-based bundler Rspack, and a V8 design document on removing unnecessary temporal-dead-zone checks so `let` and `const` stop being slower than `var`.

## Key takeaways

- Rspack is a Rust bundler with webpack interoperability; it already runs community webpack loaders such as babel-loader, less-loader and svgr, with full loader support planned.
- `let` and `const` carry temporal-dead-zone checks that `var` doesn't, which costs time; V8 plans to skip those checks where they can be proven unnecessary.
- The TypeScript compiler got almost 8% faster when its code base swapped `let`/`const` for `var`, which prompted the V8 work.
- A single article with short examples covers all JavaScript and TypeScript features from the last three years, handy for catching up.

## Links

- [All JavaScript and TypeScript Features of the last 3 years](https://medium.com/@LinusSchlumberger/all-javascript-and-typescript-features-of-the-last-3-years-629c57e73e42) — Linus Schlumberger lists the language features added to JS and TS since 2020, each with a short code sample. (summary from the issue)
- [Announcing Rspack](https://www.rspack.dev/blog/announcement.html) — ByteDance's Web Infra team introduces Rspack, a fast Rust bundler compatible with webpack loaders and config. (summary from the issue)
- [Narrowing the speed gap between let/const and var in V8](https://docs.google.com/document/d/1klT7-tQpxtYbwhssRDKfUMEgm-NS3iUeMuApuRgZnAw) — Shu-yu Guo's design doc on eliding TDZ checks in V8 when they aren't needed. (summary from the issue)
- [TypeScript issue #52924](https://github.com/microsoft/TypeScript/issues/52924) — The TypeScript issue reporting the near-8% compiler speedup from replacing let and const with var. (summary from the issue)

## Packages and tools

- [Rspack](https://www.rspack.dev/) — Rust-based bundler with webpack interoperability and loader support. · area: build-tooling
- [typescript](https://www.npmjs.com/package/typescript) — Typed JavaScript compiler whose let/const-to-var change exposed the TDZ cost. · area: build-tooling

## Worth learning next

- How the temporal dead zone works and when V8 can optimise it away.
- Evaluate Rspack as a drop-in for slow webpack builds.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/186e079b70f2018a)
