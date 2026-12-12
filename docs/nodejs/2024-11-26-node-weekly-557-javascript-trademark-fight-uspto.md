---
title: "Node Weekly #557: Taking the JavaScript trademark fight to the USPTO"
source: "Node Weekly"
date: 2024-11-26
topic: nodejs
tags: [node-weekly, javascript-trademark, aws-lambda, typescript, sqlite, testing]
link: "https://nodeweekly.com/issues/557"
gmail_thread: "19369411050c8588"
---

## Summary

Deno petitioned the USPTO to cancel Oracle's JavaScript trademark, arguing it was obtained fraudulently partly because Oracle used Node.js screenshots as evidence of use. Node 22 is now an official runtime on AWS Lambda and Vercel, TypeScript 5.7 ships with relative path rewriting and V8 compile caching support, and Matteo Collina says the `node:sqlite` API will soon be unflagged. Articles cover Symbols, false positives in tests, documented and authenticated Fastify APIs, macOS code signing for Electron and npm prereleases; tools include Math.js 14, better-sqlite3 11.6, 0x, Crawlee and DOMPurify.

## Key takeaways

- Deno's petition argues Oracle's JavaScript trademark should be cancelled, citing Node.js screenshots submitted as proof of use.
- AWS Lambda and Vercel both support Node 22, the current LTS.
- TypeScript 5.7 adds relative import path rewriting, ES2024 targets and support for Node's V8 compile cache.
- `node:sqlite` is expected to be unflagged soon.
- Common causes of false positive tests are loose equality, overly general assertions and shallow comparisons.
- 0x produces an interactive flamegraph of a Node process with one command.

## Links

- [Deno v. Oracle: Cancelling the JavaScript Trademark](https://deno.com/blog/deno-v-oracle) — Deno's petition to cancel Oracle's trademark on the grounds it was fraudulently obtained. (summary from the issue)
- [JavaScript™ open letter](https://javascript.tm/) — The open letter asking Oracle to release the trademark. (summary from the issue)
- [Node.js 22 Runtime Now Available in AWS Lambda](https://aws.amazon.com/blogs/compute/node-js-22-runtime-now-available-in-aws-lambda/) — Lambda adds official support for the latest Node LTS. (summary from the issue)
- [Node.js 22 LTS is now available on Vercel](https://vercel.com/changelog/node-js-22-lts-is-now-available) — Node 22 can now be used for builds and functions on Vercel. (summary from the issue)

### In brief

- [Node v23.3.0 (Current)](https://nodejs.org/en/blog/release/v23.3.0) — A minor Current release. (summary from the issue)
- [Node v20.18.1 (LTS)](https://nodejs.org/en/blog/release/v20.18.1) — A minor LTS release. (summary from the issue)
- [Announcing TypeScript 5.7](https://devblogs.microsoft.com/typescript/announcing-typescript-5-7/) — The final 5.7 release, with path rewriting and ES2024 targets. (summary from the issue)
- [TypeScript 5.7: path rewriting for relative paths](https://devblogs.microsoft.com/typescript/announcing-typescript-5-7/#path-rewriting-for-relative-paths) — Rewrites `.ts` imports to `.js` on output. (summary from the issue)
- [TypeScript 5.7: V8 compile caching in Node.js](https://devblogs.microsoft.com/typescript/announcing-typescript-5-7/#support-for-v8-compile-caching-in-node.js) — TypeScript uses Node's compile cache to start faster. (summary from the issue)
- [Matteo Collina on the Node.js SQLite API](https://x.com/matteocollina/status/1861093494950871254) — Collina says the SQLite API will be unflagged soon and praises it. (summary from the issue)
- [Node.js SQLite API docs](https://nodejs.org/api/sqlite.html) — Documentation for `node:sqlite`. (summary from the issue)
- [NodeConf EU and Collaborator Summit recap](https://blog.vlt.sh/blog/nodeconf-eu-collab-summit-recap-2024) — Luke Karrys recaps NodeConf EU 2024 and the summit. (summary from the issue)
- [Collab Summit 2024 Dublin summary](https://nodejs.org/en/blog/events/collab-summit-2024-dublin) — Augustin Mauroy's technical summary of the summit and the Node team's next steps. (summary from the issue)

### Articles

- [Exploring JavaScript Symbols](https://www.trevorlasn.com/blog/symbols-in-javascript) — A guide to Symbols, including the likely-deprecated species feature. (summary from the issue)
- [Symbol on MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol) — MDN's Symbol reference. (summary from the issue)
- [Avoiding False Positives in Node.js Tests](https://blog.appsignal.com/2024/11/20/avoiding-false-positives-in-nodejs-tests.html) — Loose equality, broad assertions, shallow equality and misunderstood assertions that let bad code pass. (summary from the issue)
- [From Gatsby to Eleventy](https://steele.blue/gatsby-to-eleventy/) — Moving a site from Gatsby to Eleventy. (summary from the issue)
- [Build Well-Documented and Authenticated APIs in Node with Fastify](https://blog.heroku.com/build-openapi-apis-nodejs-fastify) — Heroku on OpenAPI docs and auth for Fastify APIs. (summary from the issue)
- [How to Code-Sign and Notarize an Electron Application for macOS](https://www.bigbinary.com/blog/code-sign-notorize-mac-desktop-app) — BigBinary's macOS signing and notarization steps for Electron. (summary from the issue)
- [How to Prerelease an npm Package](https://cloudfour.com/thinks/how-to-prerelease-an-npm-package/) — Publishing beta or RC versions of an npm package with dist-tags. (summary from the issue)

### Code and tools

- [Math.js 14.0](https://mathjs.org/) — Math library with complex numbers, fractions, units, matrices and symbolic computation. (summary from the issue)
- [Math.js GitHub repo](https://github.com/josdejong/mathjs) — Source for Math.js. (summary from the issue)
- [country-to-iso](https://github.com/nojacko/node-country-to-iso) — Converts country names and codes to ISO 3166-1 alpha-2 or alpha-3. (summary from the issue)
- [Better SQLite3 11.6](https://github.com/WiseLibs/better-sqlite3) — Updates bundled SQLite to 3.47.1. (summary from the issue)
- [better-sqlite3 API docs](https://github.com/WiseLibs/better-sqlite3/blob/master/docs/api.md) — API reference. (summary from the issue)
- [SQLite 3.47.1 release log](https://www.sqlite.org/releaselog/3_47_1.html) — Changes in the bundled SQLite. (summary from the issue)
- [0x 5.8](https://github.com/davidmarkclements/0x) — Single-command flamegraph profiling for Node. (summary from the issue)
- [Crawlee 3.12](https://crawlee.dev/) — Apify's crawling and browser automation library with human-like behaviour and swappable backends. (summary from the issue)
- [DOMPurify 3.2](https://github.com/cure53/DOMPurify) — Fast XSS sanitizer for HTML, usable in Node with jsdom. (summary from the issue)
- [DOMPurify live demo](https://cure53.de/purify) — Try the sanitizer online. (summary from the issue)

### Releases

- [Middy 6.0 upgrade guide](https://middy.js.org/docs/upgrade/5-6/) — Major release of the Lambda middleware engine, with an upgrade guide. (summary from the issue)
- [WebdriverIO 9.4](https://github.com/webdriverio/webdriverio) — Browser and mobile automation test framework. (summary from the issue)
- [nrm 1.4](https://github.com/Pana/nrm) — Quickly switch between npm registries. (summary from the issue)
- [MongoDB Node.js Driver 6.11](https://github.com/mongodb/node-mongodb-native/releases/tag/v6.11.0) — Latest official MongoDB driver. (summary from the issue)
- [LogTape 0.8](https://github.com/dahlia/logtape) — Logging for all major JS runtimes. (summary from the issue)
- [np 10.1](https://github.com/sindresorhus/np) — A better `npm publish`, now supporting Bun. (summary from the issue)
- [js-bson 6.10](https://github.com/mongodb/js-bson) — MongoDB's BSON parser. (summary from the issue)

## Packages and tools

- [Deno](https://deno.com/blog/deno-v-oracle) — Runtime whose company is challenging the JavaScript trademark. · area: runtime
- [AWS Lambda](https://aws.amazon.com/blogs/compute/node-js-22-runtime-now-available-in-aws-lambda/) — Serverless platform; Node 22 runtime added. · area: devops-infra
- [Vercel](https://vercel.com/changelog/node-js-22-lts-is-now-available) — Hosting platform; Node 22 supported. · area: devops-infra
- [Node.js](https://nodejs.org/api/sqlite.html) — Runtime; 23.3.0 and 20.18.1 released, node:sqlite to be unflagged soon. · area: runtime
- [typescript](https://devblogs.microsoft.com/typescript/announcing-typescript-5-7/) — TypeScript 5.7 released. · area: build-tooling
- [fastify](https://blog.heroku.com/build-openapi-apis-nodejs-fastify) — Web framework used for documented, authenticated APIs. · area: web-frameworks
- [electron](https://www.bigbinary.com/blog/code-sign-notorize-mac-desktop-app) — Desktop framework; macOS signing guide. · area: frontend-ui
- [mathjs](https://github.com/josdejong/mathjs) — Math library; 14.0 released. · area: utilities
- [country-to-iso](https://github.com/nojacko/node-country-to-iso) — Country names to ISO codes. · area: utilities
- [better-sqlite3](https://github.com/WiseLibs/better-sqlite3) — SQLite driver; 11.6 uses SQLite 3.47.1. · area: databases-orms
- [0x](https://github.com/davidmarkclements/0x) — Flamegraph profiler; 5.8 released. · area: observability
- [crawlee](https://crawlee.dev/) — Web scraping and automation; 3.12 released. · area: utilities
- [dompurify](https://github.com/cure53/DOMPurify) — XSS sanitizer; 3.2 released. · area: security
- [@middy/core](https://middy.js.org/docs/upgrade/5-6/) — Lambda middleware; 6.0 released. · area: devops-infra
- [webdriverio](https://github.com/webdriverio/webdriverio) — Automation testing; 9.4 released. · area: testing
- [nrm](https://github.com/Pana/nrm) — npm registry switcher; 1.4 released. · area: build-tooling
- [mongodb](https://github.com/mongodb/node-mongodb-native/releases/tag/v6.11.0) — MongoDB driver; 6.11 released. · area: databases-orms
- [@logtape/logtape](https://github.com/dahlia/logtape) — Cross-runtime logger; 0.8 released. · area: observability
- [np](https://github.com/sindresorhus/np) — Better npm publish; 10.1 supports Bun. · area: build-tooling
- [bson](https://github.com/mongodb/js-bson) — BSON parser; 6.10 released. · area: databases-orms

## Worth learning next

- Upgrading Lambda functions to the Node 22 runtime and checking AWS SDK v3 bundling.
- Profiling a slow Node endpoint with 0x flamegraphs.
- Writing assertions that fail for the right reasons (strict deep equality, specific matchers).

## Source

- Issue on the web: https://nodeweekly.com/issues/557
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19369411050c8588)
