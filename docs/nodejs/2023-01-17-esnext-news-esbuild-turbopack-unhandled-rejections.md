---
title: "ES.next News: Esbuild v0.17.0; plans for Turbopack; ESLint 2022 review; unhandled promise rejections; runtime environment keys"
source: "ES.next News"
date: 2023-01-17
topic: nodejs
tags: [esnext-news, javascript, bundlers, promises, error-handling]
link: ""
gmail_thread: "185c015a057d06f0"
---

## Summary

This issue covers build tools and runtime behaviour: esbuild 0.17.0 reworks its incremental, watch and serve APIs, and Vercel lays out where Turbopack is heading. It also has ESLint's 2022 review, Jake Archibald's explanation of when a promise rejection counts as unhandled, and a WinterCG proposal for standard runtime identifiers.

## Key takeaways

- esbuild 0.17.0 is a breaking release: incremental builds move to a new context API, watch and serve can run together, and it adds live reload over server-sent events and built-in HTTPS.
- Turbopack's alpha targets `next dev` first; production builds via `next build`, a plugin system for other frameworks and build insights come later.
- A rejected promise must be handled by just after the next microtask checkpoint, otherwise Node and Deno may treat it as unhandled and exit the process with an error.
- The WinterCG runtime-keys proposal defines standard names such as `node` and `deno`, which could be used in package.json `exports` and `engines`.
- ESLint's 2022 review covers the new flat config preview, ES2022 support and the project's income and spending.

## Links

- [esbuild v0.17.0](https://github.com/evanw/esbuild/releases/tag/v0.17.0) — Release notes for the breaking change that moves incremental, watch and serve onto a context API and adds live reloading and HTTPS. (summary from the issue)
- [The Turbopack vision](https://vercel.com/blog/the-turbopack-vision) — Tobias Koppers explains the roadmap for Turbopack, from Next.js dev server parity to production builds, plugins and build analysis. (summary from the issue)
- [ESLint's 2022 year in review](https://eslint.org/blog/2023/01/eslint-2022-year-review/) — The ESLint team reviews its website redesign, the new configuration system preview, ES2022 updates, finances and plans for 2023. (summary from the issue)
- [The gotcha of unhandled promise rejections](https://jakearchibald.com/2023/unhandled-rejections/) — Jake Archibald explains the timing that makes a rejection "unhandled", why it can crash Node and Deno, and how to avoid it. (summary from the issue)
- [Runtime keys proposal](https://runtime-keys.proposal.wintercg.org/) — WinterCG proposal for standard identifier keys for JavaScript runtimes, with a package.json example exporting separate builds for Node.js and Deno. (summary from the issue)

## Packages and tools

- [esbuild](https://github.com/evanw/esbuild) — Fast JavaScript bundler; 0.17.0 adds a context API, combined watch and serve, live reload and HTTPS. · area: build-tooling
- [eslint](https://www.npmjs.com/package/eslint) — JavaScript linter; previewed its new flat configuration system in 2022. · area: build-tooling

## Worth learning next

- Audit async code in Node services for promises that reject before a handler is attached.
- Use the `exports` field with condition keys to ship runtime-specific builds of a package.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/185c015a057d06f0)
