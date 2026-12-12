---
title: "Node Weekly #451: Popular Node.js practices to reconsider"
source: "Node Weekly"
date: 2022-08-25
topic: nodejs
tags: [node-weekly, nodejs-releases, web-scraping, opentelemetry, deno, bun]
link: "https://nodeweekly.com/issues/451"
gmail_thread: "182d6dd23ff5b03e"
---

## Summary

Apify launches Crawlee, an open-source scraping and browser automation library built on Puppeteer and Playwright, and Yoni Goldberg questions nine entrenched Node habits such as Dotenv, Passport.js and NODE_ENV checks. Node 18.8.0 and 16.17.0 LTS are out, Deno announces a push to run most npm packages within three months, and Bun's creator founds Oven with $7m in funding.

## Key takeaways

- Crawlee adds proxy rotation, retries, crawling queues and anti-blocking on top of Puppeteer and Playwright.
- Goldberg's list asks teams to rethink habits like Dotenv for config, Passport.js for auth and branching on NODE_ENV.
- Node 18.8.0 adds options to build and load user-land startup snapshots and ships npm 8.18 with `npm query`.
- Node 16.17.0 LTS backports `util.parseArgs`, experimental ESM loader hooks and the `node:test` runner.
- Deno aims to make the vast majority of npm packages work within three months; Bun's company Oven raised $7m.
- OpenTelemetry tracing for Node can be set up in five steps to debug production errors.

## Links

### Top stories

- [Crawlee: A New Web Scraping / Automation Library](https://blog.apify.com/announcing-crawlee-the-web-scraping-and-browser-automation-library/) — Apify's open-source library built on Puppeteer and Playwright, adding proxies, retries, spidering and bot-block workarounds. (summary from the issue)
- [Crawlee screencast](https://www.youtube.com/watch?v=g1Ll9OlFwEQ) — A video walkthrough of Crawlee. (summary from the issue)
- [Crawlee homepage](https://crawlee.dev/) — Docs and site for the library. (summary from the issue)

### Articles

- [Popular Node.js Patterns and Tools to Reconsider?](https://practica.dev/blog/popular-nodejs-pattern-and-tools-to-reconsider/) — Yoni Goldberg revisits nine entrenched Node habits, including Dotenv, Passport.js and NODE_ENV-based conditionals. (summary from the issue)
- [Node.js Best Practices](https://github.com/goldbergyoni/nodebestpractices) — Goldberg's long-running best-practices repo. (summary from the issue)
- [Node v18.8.0 (Current) Released](https://nodejs.org/en/blog/release/v18.8.0/) — Adds options for creating and loading user-land snapshots and updates npm to 8.18.0 with `npm query`. (summary from the issue)
- [npm dependency selector syntax](https://github.blog/changelog/2022-08-03-introducing-the-new-npm-dependency-selector-syntax/) — GitHub's changelog for `npm query`. (summary from the issue)
- [Node v16.17.0 (LTS) Released](https://nodejs.org/en/blog/release/v16.17.0/) — Brings `util.parseArgs`, experimental ESM loader hooks and the `node:test` runner to Node 16 users. (summary from the issue)
- [Deploying a Node App with AWS Elastic Beanstalk](https://www.honeybadger.io/blog/node-elastic-beanstalk/) — Explains how to deploy a Node app on Elastic Beanstalk. (summary from the issue)
- [How to Use OpenTelemetry to Trace Node.js Applications](https://developers.redhat.com/articles/2022/08/23/how-use-opentelemetry-trace-nodejs-applications) — Red Hat's five-step tutorial on instrumenting an app to troubleshoot production errors. (summary from the issue)

### Quick bits

- [Big Changes Ahead for Deno](https://deno.com/blog/changes) — Deno's announcement of major changes, including a goal of running most npm packages within three months. (summary from the issue)
- [Bun](https://bun.sh/) — The runtime whose creator has now founded a company around it. (summary from the issue)
- [Oven](https://oven.sh/) — The new company behind Bun. (summary from the issue)
- [Oven funding announcement](https://twitter.com/oven_sh/status/1562248121656102914) — The post announcing Oven's $7m in funding. (summary from the issue)
- [devtools.fm episode 37](https://devtools.fm/episode/37) — Podcast episode with Bun's creator. (summary from the issue)

### Quick releases

- [Wild Wild Path 3.1](https://github.com/ehmicky/wild-wild-path) — Wildcard and regexp support for object property paths. (summary from the issue)
- [NATS.js 2.8](https://github.com/nats-io/nats.js) — Node client for the NATS messaging system. (summary from the issue)
- [Slonik 30.3](https://github.com/gajus/slonik) — Postgres client with runtime and build-time type safety. (summary from the issue)
- [mojo.js 1.4](https://github.com/mojolicious/mojo.js) — A real-time web framework inspired by Perl's Mojolicious. (summary from the issue)
- [Undici 5.10](https://github.com/nodejs/undici) — An HTTP/1.1 client for Node. (summary from the issue)
- [cacheable-request 9.0](https://github.com/jaredwray/cacheable-request/releases/tag/v9.0.0) — Wraps native HTTP requests with RFC-compliant caching; now pure ESM. (summary from the issue)
- [Fastify 4.5.2](https://github.com/fastify/fastify) — A patch release of the web framework. (summary from the issue)
- [npm 8.18.0](https://github.com/npm/cli) — A new npm CLI release. (summary from the issue)

### Code and tools

- [file-type 18.0](https://github.com/sindresorhus/file-type) — Detects the file type of binary data using magic numbers. (summary from the issue)
- [Soketi](https://github.com/soketi/soketi) — A fast TypeScript WebSocket server using the Pusher protocol that can run on Cloudflare Workers. (summary from the issue)
- [brotli-wasm](https://github.com/httptoolkit/brotli-wasm) — A WebAssembly Brotli compressor and decompressor for Node and browsers. (summary from the issue)
- [NodeGui](https://docs.nodegui.org/) — An Electron-like desktop app framework that uses Qt for its UI. (summary from the issue)

## Packages and tools

- [crawlee](https://crawlee.dev/) — Web scraping and browser automation library on Puppeteer and Playwright; newly launched. · area: utilities
- [Node.js](https://nodejs.org/) — Runtime; 18.8.0 adds user-land snapshots, 16.17.0 LTS backports parseArgs, loader hooks and node:test. · area: runtime
- [npm](https://github.com/npm/cli) — Package manager; 8.18.0 includes `npm query`. · area: build-tooling
- [OpenTelemetry](https://developers.redhat.com/articles/2022/08/23/how-use-opentelemetry-trace-nodejs-applications) — Tracing standard and SDK used to instrument Node apps. · area: observability
- [AWS Elastic Beanstalk](https://www.honeybadger.io/blog/node-elastic-beanstalk/) — AWS app hosting service for deploying Node apps. · area: devops-infra
- [Deno](https://deno.com/blog/changes) — JavaScript runtime planning broad npm compatibility. · area: runtime
- [Bun](https://bun.sh/) — JavaScriptCore-based runtime, now backed by the company Oven. · area: runtime
- [wild-wild-path](https://github.com/ehmicky/wild-wild-path) — Object property paths with wildcards and regexps; 3.1 released. · area: utilities
- [nats](https://github.com/nats-io/nats.js) — NATS messaging client; 2.8 released. · area: messaging-queues
- [slonik](https://github.com/gajus/slonik) — Type-safe Postgres client; 30.3 released. · area: databases-orms
- [mojo.js](https://github.com/mojolicious/mojo.js) — Real-time web framework; 1.4 released. · area: web-frameworks
- [undici](https://github.com/nodejs/undici) — HTTP/1.1 client; 5.10 released. · area: http-networking
- [cacheable-request](https://github.com/jaredwray/cacheable-request) — RFC-compliant HTTP response caching; 9.0 goes pure ESM. · area: http-networking
- [fastify](https://github.com/fastify/fastify) — Web framework; 4.5.2 released. · area: web-frameworks
- [file-type](https://github.com/sindresorhus/file-type) — Detects file types from buffers; 18.0 released. · area: utilities
- [soketi](https://github.com/soketi/soketi) — Pusher-protocol WebSocket server. · area: http-networking
- [brotli-wasm](https://github.com/httptoolkit/brotli-wasm) — WebAssembly Brotli compression for Node and browsers. · area: utilities
- [NodeGui](https://docs.nodegui.org/) — Qt-based desktop app framework for JavaScript. · area: frontend-ui

## Worth learning next

- Replacing NODE_ENV branching and Dotenv with typed, validated config.
- OpenTelemetry auto-instrumentation for Express and database clients.

## Source

- Issue on the web: https://nodeweekly.com/issues/451
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/182d6dd23ff5b03e)
