---
title: "ES.next News: Ezno JS compiler; ESLint v8.24.0; import maps; JS landscape"
source: "ES.next News"
date: 2022-09-27
topic: nodejs
tags: [esnext-news, javascript, compilers, eslint, import-maps, tooling]
link: ""
gmail_thread: "1837f168aef1721f"
---

## Summary

The lead item is a first look at Ezno, a Rust-based JavaScript-to-JavaScript compiler that type-checks code and uses types for optimisations. The issue also covers ESLint 8.24.0's new rule for logical assignment operators, an explainer on import maps, and a post on why the JavaScript tooling and runtime landscape feels exciting again.

## Key takeaways

- Ezno does static type checking with more inference than TypeScript; TypeScript-style annotations are optional, and it supports JSX.
- Ezno aims to optimise output, for example removing the virtual DOM from React apps and replacing JSON blobs in server-rendered pages with incremental hydration; it ships a language server and was planned for release before the end of 2022.
- ESLint 8.24.0 adds `logical-assignment-operators`, which can require or forbid `a &&= b`, `a ||= b` and `a ??= b`.
- Import maps let a page map bare module specifiers to real URLs, so imports work without a bundler.
- The landscape post groups the shift into next-gen tooling (esbuild, SWC, Vite), new runtimes (Bun), meta-frameworks (Next.js, Remix) and edge infrastructure (Vercel, Fly.io).

## Links

- [Sneak peek at Ezno](https://kaleidawave.github.io/posts/introducing-ezno/) — Introduction to Ezno, a Rust-written JavaScript compiler with type checking, JSX support and type-enabled optimisations such as removing the virtual DOM. (summary from the issue)
- [ESLint v8.24.0 released](https://eslint.org/blog/2022/09/eslint-v8.24.0-released/) — Release post whose highlight is the new `logical-assignment-operators` rule. (summary from the issue)
- [Logical assignment operators (JavaScript for impatient programmers)](https://exploringjs.com/impatient-js/ch_operators.html#logical-assignment-operators) — Book section explaining `&&=`, `||=` and `??=` and what they roughly expand to. (summary from the issue)
- [Everything you need to know about JavaScript import maps](https://www.honeybadger.io/blog/import-maps/) — Honeybadger article on how import maps remap module specifiers in browsers and other platforms, and the benefits that brings. (summary from the issue)
- [The JavaScript landscape is exciting again](https://www.strictmode.io/articles/exciting-js) — Overview of what's new in JS: faster build tools, the Bun runtime, meta-frameworks and edge computing. (summary from the issue)

## Packages and tools

- [Ezno](https://kaleidawave.github.io/posts/introducing-ezno/) — Rust-based JavaScript compiler with type checking and type-driven optimisations; announced as a sneak peek. · area: build-tooling
- [eslint](https://www.npmjs.com/package/eslint) — JavaScript linter; 8.24.0 adds the logical-assignment-operators rule. · area: build-tooling
- [esbuild](https://www.npmjs.com/package/esbuild) — Fast Go-based bundler, named as next-gen tooling. · area: build-tooling
- [SWC](https://swc.rs/) — Rust-based JavaScript/TypeScript compiler, named as next-gen tooling. · area: build-tooling
- [vite](https://www.npmjs.com/package/vite) — Front-end dev server and build tool, named as next-gen tooling. · area: build-tooling
- [Bun](https://bun.sh/) — New JavaScript runtime covered in the landscape post. · area: runtime
- [next](https://www.npmjs.com/package/next) — Next.js React meta-framework. · area: web-frameworks
- [Remix](https://remix.run/) — React meta-framework covered in the landscape post. · area: web-frameworks
- [Vercel](https://vercel.com/) — Hosting and edge platform covered in the landscape post. · area: devops-infra
- [Fly.io](https://fly.io/) — Edge app hosting platform covered in the landscape post. · area: devops-infra

## Worth learning next

- Enable `logical-assignment-operators` in a Node codebase's ESLint config to standardise default-value code.
- Compare SWC and esbuild as TypeScript transpilers for a Node build step.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1837f168aef1721f)
