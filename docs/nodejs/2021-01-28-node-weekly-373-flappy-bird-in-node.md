---
title: "Node Weekly #373: Flappy bird written in Node"
source: "Node Weekly"
date: 2021-01-28
topic: nodejs
tags: [node-weekly, nodejs-releases, native-addons, testing, docker]
link: "https://nodeweekly.com/issues/373"
gmail_thread: "17749e035144ceee"
---

## Summary

The Node.js team opens its 2021 user survey, Node 15.7.0 adds `Blob` to the buffer module and a `base64url` encoding, and Deno 1.7 improves `deno compile` with cross-compilation and smaller binaries. Elsewhere the issue covers a speed comparison of browser automation tools, Puppeteer's move to TypeScript, a possible file-read issue with Express and `hbs`, and tools such as napi-nim, Middy 2.0 alpha and a native Flappy Bird clone.

## Key takeaways

- Node 15.7.0 adds `buffer.Blob` and `base64url` as a Buffer encoding.
- Deno 1.7 cross-compiles with `deno compile` and cuts compiled binary size by around 60%.
- Checkly's benchmark found Playwright among the fastest of Cypress, Selenium, Playwright and Puppeteer.
- An unverified report suggests passing user input straight into `hbs` render options in Express could allow local file read and possibly remote code execution; never spread request bodies into render calls.
- Middy 2.0 alpha, middleware for AWS Lambda handlers, was asking for TypeScript help.
- parse-xml 3.0 is a fast, standards-compliant XML parser with no native dependencies for Node 12+.

## Links

- [It's Time to Take the Node.js 2021 User Survey](https://nodejs.medium.com/have-20-minutes-take-the-node-js-2021-user-survey-b4a9ee7eb878) — The Node.js project asks users to fill in its 2021 survey before the February 15 deadline (summary from the issue)
- [parse-xml 3.0: A Fast, Compliant XML Parser](https://github.com/rgrove/parse-xml) — Ryan Grove's XML parser, rewritten in v3 with no native dependencies and support for Node 12+ (summary from the issue)
- [Cypress vs Selenium vs Playwright vs Puppeteer Speed Comparison](https://blog.checklyhq.com/cypress-vs-selenium-vs-playwright-vs-puppeteer-speed-comparison/) — Checkly benchmarks four browser automation tools and finds Playwright performs very well (summary from the issue)
- [Node v15.7.0 (Current) Released](https://nodejs.org/en/blog/release/v15.7.0/) — Release notes adding `Blob` to `buffer` and a `base64url` Buffer encoding (summary from the issue)
- [Deno 1.7 Released](https://deno.land/posts/v1.7) — Deno 1.7 makes `deno compile` more efficient, adds cross-compilation and shrinks compiled output by about 60% (summary from the issue)

### Tutorials and stories

- [Practical Aspect Oriented Programming in JavaScript](http://thecodebarbarian.com/practical-aspect-oriented-programming-in-javascript.html) — A short overview of aspect-oriented programming techniques applied in JavaScript (summary from the issue)
- [Capturing Hacker News Mentions with Node and MongoDB](https://www.thepolyglotdeveloper.com/2021/01/capturing-hacker-news-mentions-nodejs-mongodb/) — Builds a Node and MongoDB tracker that records when chosen topics are mentioned on Hacker News (summary from the issue)
- [Testing Sails Applications with Mocha and SuperTest](https://blog.sailscasts.com/testing-sails-applications-with-mocha-and-super-test/) — A guide to testing Sails MVC apps with Mocha and SuperTest (summary from the issue)
- [Migrating Puppeteer to TypeScript](https://developers.google.com/web/updates/2021/01/puppeteer-typescript) — A Google engineer explains how the Puppeteer team moved the codebase to TypeScript (summary from the issue)
- [A Possible LFR and RCE Vulnerability If Using Express with Handlebars via `hbs`?](https://blog.shoebpatel.com/2021/01/23/The-Secret-Parameter-LFR-and-Potential-RCE-in-NodeJS-Apps/) — Describes a possible local file read and code execution path in Express apps that use `hbs`, which the newsletter had not verified (summary from the issue)
- [Docker for Node.js Developers: 5 Things You Need to Know](https://snyk.io/blog/docker-for-node-js-developers-5-things-you-need-to-know/) — Snyk's five practical tips for running Node apps in Docker (summary from the issue)

### Code and tools

- [napi-nim: How to Write Native Node Extensions in Nim](https://github.com/andi23rosca/napi-nim#write-nodejs-native-extensions-in-nim) — An early project for writing Node native extensions in the Nim language (summary from the issue)
- [A Flappy Bird Clone using Raylib](https://github.com/arthurmassanes/flappy) — A Flappy Bird clone running as a native Node game through the C-based Raylib library (summary from the issue)
- [Middy 2.0 Now in Alpha: Node Middleware for AWS Lambda](https://github.com/middyjs/middy/releases/tag/2.0.0-alpha.1) — Alpha release of Middy 2.0, a middleware engine for Lambda handlers, looking for TypeScript help (summary from the issue)
- [string-similarity: Finds Degree of Similarity Between Two Strings](https://github.com/aceakash/string-similarity) — Measures how alike two strings are using the Sørensen–Dice coefficient (summary from the issue)
- [Opus 0.4: Native Opus Bindings for Node](https://github.com/discordjs/opus) — Node bindings for libopus, the Opus audio codec library (summary from the issue)
- [Trilium Notes: A Knowledge Base App Built on Express.js](https://github.com/zadam/trilium) — A hierarchical note-taking app built on Express and packaged with Electron (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 15.7.0 adds buffer.Blob and base64url encoding. · area: runtime
- [Deno](https://deno.land/posts/v1.7) — JavaScript/TypeScript runtime; 1.7 adds cross-compilation and smaller compiled binaries. · area: runtime
- [parse-xml](https://github.com/rgrove/parse-xml) — Fast compliant XML parser; 3.0 released. · area: utilities
- [Cypress](https://www.npmjs.com/package/cypress) — Browser end-to-end testing tool in the speed comparison. · area: testing
- [selenium-webdriver](https://www.npmjs.com/package/selenium-webdriver) — Selenium bindings for Node, compared in the benchmark. · area: testing
- [playwright](https://www.npmjs.com/package/playwright) — Browser automation library that scored well in the benchmark. · area: testing
- [puppeteer](https://www.npmjs.com/package/puppeteer) — Headless Chrome automation, now written in TypeScript. · area: testing
- [Sails](https://www.npmjs.com/package/sails) — MVC web framework tested in the Mocha guide. · area: web-frameworks
- [mocha](https://www.npmjs.com/package/mocha) — Test framework used with Sails. · area: testing
- [supertest](https://www.npmjs.com/package/supertest) — HTTP assertion library for testing servers. · area: testing
- [hbs](https://www.npmjs.com/package/hbs) — Handlebars view engine for Express, subject of a possible LFR report. · area: web-frameworks
- [napi-nim](https://github.com/andi23rosca/napi-nim) — Write Node native extensions in Nim. · area: runtime
- [flappy](https://github.com/arthurmassanes/flappy) — Flappy Bird clone using Raylib from Node. · area: frontend-ui
- [Middy](https://github.com/middyjs/middy/releases/tag/2.0.0-alpha.1) — Middleware engine for AWS Lambda; 2.0 alpha. · area: devops-infra
- [string-similarity](https://github.com/aceakash/string-similarity) — String similarity via Sørensen–Dice. · area: utilities
- [@discordjs/opus](https://github.com/discordjs/opus) — Native Opus codec bindings; 0.4 released. · area: utilities
- [Trilium Notes](https://github.com/zadam/trilium) — Hierarchical knowledge base app on Express. · area: utilities

## Worth learning next

- Wrap AWS Lambda handlers with Middy middleware for validation, error handling and secrets.
- Template injection risks in server-side view engines and how to pass only whitelisted data to `res.render`.
- Playwright for end-to-end tests of a Node web app.

## Source

- Issue on the web: https://nodeweekly.com/issues/373
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17749e035144ceee)
