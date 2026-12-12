---
title: "Node Weekly #353: Guides to learning Puppeteer and Playwright for Web automation"
source: "Node Weekly"
date: 2020-08-27
topic: nodejs
tags: [node-weekly, browser-automation, docker, electron, mongoose]
link: "https://nodeweekly.com/issues/353"
gmail_thread: "17430cb27ea7fec1"
---

## Summary

The Headless Dev launches as a set of example-rich guides to Puppeteer and Playwright, and a long community write-up collects Docker best practices for Node. Electron 10 moves to Chromium 85 and V8 8.5, and npm 7 reaches beta 7. Tutorials cover headless Chromium on Azure Functions, Mongoose 5.10 transactions and Kubernetes deployments, with tools including light-date, Pelias Placeholder and fastest-levenshtein.

## Key takeaways

- Puppeteer and Playwright both give high-level browser control from Node for testing, automation and scraping; The Headless Dev teaches both.
- Docker advice for Node covers memory limits, whether to use a process manager, and running Node directly as PID 1 rather than through npm.
- Electron 10.0.0 ships Chromium 85 and V8 8.5 as an incremental release.
- Headless Chromium can now run on Azure Functions' Linux Consumption plan.
- Mongoose 5.10 improves transaction support.

## Links

- [The Headless Dev: Guides to Learning Puppeteer and Playwright](https://theheadless.dev/) — Guides with many code examples for browser automation in Node with Puppeteer and Playwright. (summary from the issue)
- [Docker Best Practices with Node.js](https://dev.to/nodepractices/docker-best-practices-with-node-js-4ln4) — Collected patterns for containerising Node apps, from basics to memory limits and process handling. (summary from the issue)
- [Electron 10.0.0 Released](https://www.electronjs.org/blog/electron-10-0) — Release post for Electron 10 with Chromium 85 and V8 8.5. (summary from the issue)
- [npm v7.0.0 Beta 7 Released](https://blog.npmjs.org/post/627451891844055040/release-v700-beta7) — The seventh npm 7 beta, with a request for testers. (summary from the issue)

### Tutorials

- [Running Headless Chromium on Azure Functions with Puppeteer and Playwright](https://dev.to/azure/running-headless-chromium-in-azure-functions-with-puppeteer-and-playwright-2fgk) — Anthony Chu shows serverless browser automation on the Linux Consumption plan. (summary from the issue)
- [Creating a Discord Bot With Node.js](https://www.youtube.com/watch?v=BmKXBVdEV0g) — Hour-plus video building a bot with discord.js. (summary from the issue)
- [How to Customize the Color of VS Code's Error Underline Squiggles](https://daveceddia.com/vscode-change-error-squiggles-color/) — A few settings.json lines to recolour error, warning and info squiggles. (summary from the issue)
- [What's New in Mongoose 5.10: Improved Transactions](http://thecodebarbarian.com/whats-new-in-mongoose-5-10-improved-transactions.html) — Valeri Karpov on Mongoose 5.10's transaction improvements. (summary from the issue)
- [How To Deploy a Resilient Node App on Kubernetes from Scratch](https://www.digitalocean.com/community/tech_talks/how-to-deploy-a-resilient-node-js-application-on-kubernetes-from-scratch) — DigitalOcean tech talk on deploying a resilient Node app to Kubernetes. (summary from the issue)

### Tools, Resources and Libraries

- [Light Date](https://github.com/xxczaki/light-date) — Tiny, well-tested TypeScript date formatter for Node and browsers. (summary from the issue)
- [Pelias Placeholder](https://github.com/pelias/placeholder) — Stand-alone coarse geocoder converting place names to coordinates and back. (summary from the issue)
- [ePaper.js](https://github.com/samsonmking/epaper.js) — Renders HTML onto a Waveshare ePaper display on a Raspberry Pi. (summary from the issue)
- [fastest-levenshtein](https://github.com/ka-weihe/fastest-levenshtein) — Performance-focused Levenshtein distance implementation. (summary from the issue)
- [@hydre/rgraph](https://github.com/HydreIO/rgraph) — High-performance client for the RedisGraph graph database. (summary from the issue)
- [make-synchronous](https://github.com/sindresorhus/make-synchronous) — Makes an async function synchronous, for rare cases where that is really needed. (summary from the issue)
- [graphql-api-monitor](https://gitlab.com/dee-see/graphql-api-monitor) — Watches GraphQL APIs for schema changes. (summary from the issue)

### ICYMI

- [How to setup a local Node dev environment using Docker](https://www.docker.com/blog/how-to-setup-your-local-node-js-development-environment-using-docker/) — Docker's guide to a containerised local Node setup. (summary from the issue)
- [Understanding memory leaks in Node.js apps](https://blog.logrocket.com/understanding-memory-leaks-node-js-apps/) — How to find and prevent memory leaks. (summary from the issue)
- [Why use Node.js: seven examples of popular apps](https://tsh.io/blog/why-use-nodejs/) — Netflix, PayPal, Uber and others that run on Node. (summary from the issue)
- [Streaming data using Node](https://dzone.com/articles/streaming-data-using-nodejs) — Introduction to working with streaming data in Node. (summary from the issue)

## Packages and tools

- [puppeteer](https://www.npmjs.com/package/puppeteer) — Headless Chrome automation. · area: testing
- [playwright](https://www.npmjs.com/package/playwright) — Cross-browser automation library. · area: testing
- [electron](https://www.electronjs.org/blog/electron-10-0) — Desktop app framework; 10.0.0 with Chromium 85 and V8 8.5. · area: frontend-ui
- [npm](https://www.npmjs.com/package/npm) — Package manager; v7 beta 7. · area: build-tooling
- [discord.js](https://www.npmjs.com/package/discord.js) — Discord bot library. · area: utilities
- [mongoose](https://www.npmjs.com/package/mongoose) — MongoDB ODM; 5.10 improves transactions. · area: databases-orms
- [light-date](https://github.com/xxczaki/light-date) — Lightweight date formatting. · area: utilities
- [pelias placeholder](https://github.com/pelias/placeholder) — Coarse geocoder. · area: utilities
- [epaper.js](https://github.com/samsonmking/epaper.js) — ePaper display rendering on Raspberry Pi. · area: utilities
- [fastest-levenshtein](https://github.com/ka-weihe/fastest-levenshtein) — Levenshtein distance. · area: utilities
- [@hydre/rgraph](https://github.com/HydreIO/rgraph) — RedisGraph client. · area: databases-orms
- [make-synchronous](https://github.com/sindresorhus/make-synchronous) — Run async functions synchronously. · area: utilities
- [graphql-api-monitor](https://gitlab.com/dee-see/graphql-api-monitor) — GraphQL change monitoring. · area: observability

## Worth learning next

- Graceful shutdown and signal handling for Node in containers.
- Choosing between Puppeteer and Playwright for end-to-end tests.

## Source

- Issue on the web: https://nodeweekly.com/issues/353
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17430cb27ea7fec1)
