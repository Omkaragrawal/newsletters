---
title: "ES.next News: New generation of build tools; makefile vs. package.json; JS Proxies; Babel intro"
source: "ES.next News"
date: 2021-04-13
topic: nodejs
tags: [esnext-news, javascript, build-tools, npm-scripts, proxy, babel]
link: ""
gmail_thread: "178cb5f51bbbe266"
---

## Summary

The issue compares the new generation of frontend build tools and makes a case for makefiles over package.json scripts in Node.js projects. It also shows a JavaScript Proxy used for communication between isolated contexts and gives an introduction to how Babel works.

## Key takeaways

- The new build tools (esbuild, Snowpack, Vite and WMR) lean on native ES modules and fast compiled languages to cut dev-server start and rebuild times.
- Makefiles can replace long package.json scripts with targets that have dependencies and only rebuild what changed.
- A `Proxy` can intercept property access and method calls, which makes it a neat way to forward calls between isolated contexts such as iframes or workers.
- Babel works in three stages: parse source to an AST, transform it with plugins, then generate code.

## Links

- [Comparing the new generation of build tools](https://css-tricks.com/comparing-the-new-generation-of-build-tools/) — CSS-Tricks compares modern frontend build tools. (summary from the issue)
- [Why I prefer makefiles over package.json scripts for Node.js projects](https://spin.atomicobject.com/2021/03/22/makefiles-vs-package-json-scripts/) — Atomic Object post arguing for makefiles in Node.js projects. (summary from the issue)
- [Using a JavaScript Proxy for isolated context communication](https://dev.to/clementvidal/use-es6-proxy-for-isolated-context-intercommunication-mc1) — Clément Vidal uses a Proxy to talk across isolated JavaScript contexts. (summary from the issue)
- [An introduction to Babel](https://medium.com/aia-sg-techblog/understanding-how-babel-works-d6ca363bce1e) — An introduction to how the Babel compiler works. (summary from the issue)

## Packages and tools

- [esbuild](https://www.npmjs.com/package/esbuild) — Go-based bundler, one of the new-generation build tools compared. · area: build-tooling
- [snowpack](https://www.npmjs.com/package/snowpack) — ESM-first frontend build tool, one of those compared. · area: build-tooling
- [vite](https://www.npmjs.com/package/vite) — ESM-based dev server and build tool, one of those compared. · area: build-tooling
- [WMR](https://github.com/preactjs/wmr) — Preact team's build tool, one of those compared. · area: build-tooling
- [GNU Make](https://www.gnu.org/software/make/) — Classic build automation tool suggested as an alternative to npm scripts. · area: build-tooling
- [@babel/core](https://www.npmjs.com/package/@babel/core) — JavaScript compiler introduced in the Babel article. · area: build-tooling

## Worth learning next

- Writing a small Babel plugin to understand AST transforms.
- Task runners for Node monorepos (npm workspaces scripts, Make, Turborepo).

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/178cb5f51bbbe266)
