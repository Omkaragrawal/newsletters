---
title: "Node Weekly #467: The best of Node Weekly in 2022"
source: "Node Weekly"
date: 2022-12-15
topic: nodejs
tags: [node-weekly, year-in-review, best-practices, testing, supply-chain-security]
link: "https://nodeweekly.com/issues/467"
gmail_thread: "18516dd3797ffc29"
---

## Summary

The final issue of 2022 revisits the year's most popular links: Tao of Node, Express 5.0 stuck in beta, Node patterns worth reconsidering, testing best practices, the colors.js and faker.js sabotage, the most popular Node frameworks, the peacenotwar protestware and how to create a modern npm package. The tools half recalls Wild Wild Path, Fastify 4, Pintora, Trilium Notes, zx 7 and Crawlee.

## Key takeaways

- The year's top reads were about structure and practice: Tao of Node, Yoni Goldberg's patterns to reconsider and his 50 testing best practices.
- Express 5.0 had been in beta for nine months, eight years after its first alpha.
- 2022 had two big npm trust incidents: a maintainer breaking colors.js and faker.js, and node-ipc's peacenotwar protestware; pin and review dependency updates.
- Fastify 4.0 was a stabilization-focused major release.
- zx 7 rewrote Google's shell-scripting tool in TypeScript and added `echo`, `within` and a REPL.
- Crawlee builds on Puppeteer and Playwright to add proxies, retries and crawling.

## Links

### The best of 2022

- [Tao of Node: Design, Architecture and Best Practices](https://alexkondov.com/tao-of-node/) — Alex Kondov's distilled guidance for structuring high-quality Node apps. (summary from the issue)
- [Tao of React](https://alexkondov.com/tao-of-react/) — The same author's companion guide applying the approach to React. (summary from the issue)
- [Express 5.0 History.md](https://github.com/expressjs/express/blob/5.0/History.md) — The changelog for the Express 5 branch, still in beta long after its first alpha. (summary from the issue)
- [Popular Node.js Patterns and Tools to Reconsider](https://practica.dev/blog/popular-nodejs-pattern-and-tools-to-reconsider/) — Yoni Goldberg questions entrenched Node patterns and tools. (summary from the issue)
- [JavaScript and Node Testing Best Practices](https://github.com/goldbergyoni/javascript-testing-best-practices#readme) — Yoni Goldberg's 2022 edition of fifty categorized testing practices with examples. (summary from the issue)
- [JavaScript Developer Messes Up Popular npm Packages](https://www.theregister.com/2022/01/10/npm_fakerjs_colorsjs/) — The Register on the colors.js and faker.js author's breaking commits and GitHub suspending his access. (summary from the issue)
- [The Most Popular Node.js Frameworks in 2022](https://stackdiary.com/node-js-frameworks/) — Alex Ivanovs ranks frameworks using survey data and GitHub stars. (summary from the issue)
- [How peacenotwar Protested the Invasion of Ukraine](https://snyk.io/blog/peacenotwar-malicious-npm-node-ipc-package-vulnerability/) — Liran Tal of Snyk explains how the node-ipc dependency began doing destructive things. (summary from the issue)
- [Best Practices for Creating a Modern npm Package](https://snyk.io/blog/best-practices-create-modern-npm-package/) — Brian Clark of Snyk walks through creating a package with current practices. (summary from the issue)

### Code and tools

- [Wild Wild Path](https://github.com/ehmicky/wild-wild-path) — ehmicky's library for querying nested object properties with wildcards and regexps. (summary from the issue)
- [Fastify v4 GA](https://medium.com/@fastifyjs/fastify-v4-ga-59f2103b5f0e) — The Fastify team announces the stabilization-focused 4.0 release. (summary from the issue)
- [Pintora](https://github.com/hikerpig/pintora) — A text-to-diagram renderer like Mermaid that needs no headless browser on the server. (summary from the issue)
- [Trilium Notes](https://github.com/zadam/trilium) — A hierarchical note-taking app built on Express and often run as an Electron app. (summary from the issue)
- [zx 7.0.0 release](https://github.com/google/zx/releases/tag/7.0.0) — Google's scripting tool rewritten in TypeScript with `echo`, `within` and a REPL mode. (summary from the issue)
- [Announcing Crawlee](https://blog.apify.com/announcing-crawlee-the-web-scraping-and-browser-automation-library/) — Apify introduces its scraping and browser automation library built on Puppeteer and Playwright. (summary from the issue)
- [Crawlee screencast](https://www.youtube.com/watch?v=g1Ll9OlFwEQ) — A video introduction to using Crawlee. (summary from the issue)

## Packages and tools

- [express](https://github.com/expressjs/express) — Web framework; 5.0 still in beta · area: web-frameworks
- [colors](https://www.npmjs.com/package/colors) — Terminal colors package sabotaged by its author in January 2022 · area: cli-terminal
- [node-ipc](https://www.npmjs.com/package/node-ipc) — IPC module that shipped the peacenotwar protestware · area: security
- [wild-wild-path](https://github.com/ehmicky/wild-wild-path) — Object property paths with wildcards and regexps · area: utilities
- [fastify](https://www.npmjs.com/package/fastify) — Fast web framework; 4.0 released · area: web-frameworks
- [pintora](https://github.com/hikerpig/pintora) — Extensible text-to-diagram rendering · area: frontend-ui
- [Trilium Notes](https://github.com/zadam/trilium) — Knowledge base app built with Node and Electron · area: utilities
- [zx](https://github.com/google/zx) — Write shell scripts in JavaScript; 7.0 is a TypeScript rewrite · area: cli-terminal
- [Crawlee](https://crawlee.dev/) — Web scraping and automation library · area: utilities

## Worth learning next

- Read Tao of Node and compare its project structure advice with your own services.
- Set up dependency review (lockfile pinning, update review) after the colors.js and node-ipc incidents.

## Source

- Issue on the web: https://nodeweekly.com/issues/467
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/18516dd3797ffc29)
