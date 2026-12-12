---
title: "Node Weekly #459: Node 19 released"
source: "Node Weekly"
date: 2022-10-20
topic: nodejs
tags: [node-weekly, nodejs-releases, docker, watch-mode, grpc]
link: "https://nodeweekly.com/issues/459"
gmail_thread: "183f62921b0bebd7"
---

## Summary

Node.js 19 is released as an odd-numbered, short-lived Current line, bringing experimental watch mode, HTTP keep-alive on by default, V8 10.7 and a stable WebCrypto API. Snyk's Liran Tal looks at which Node Docker base image to pick instead of plain `FROM node`, and the issue covers PowerShell dropping npm script arguments, UDP without DNS lookups and how Wix uses threading to cut Kubernetes pod costs. Tools include Javet for embedding Node and V8 in Java apps and Editly for declarative video editing.

## Key takeaways

- Node 19 stays Current until early 2023 and reaches end of life on June 1, 2023; it is not an LTS line.
- Node 19 enables HTTP(S) keep-alive by default in the global agent, ships V8 10.7 and makes WebCrypto stable (with exceptions).
- `node --watch` (experimental) restarts on file changes, also available in Node 18.11.0, as a built-in alternative to nodemon.
- Don't default to `FROM node`; pick a slimmer, pinned image (such as a Debian slim LTS tag) to reduce size and CVEs.
- PowerShell can silently drop arguments passed through `npm run`; quote or use `--` carefully on Windows.
- Node 18 becomes active LTS the following week.

## Links

### Top story

- [Node.js 19 Released](https://nodejs.org/en/blog/announcements/v19-release-announce/) — Announces Node 19 with experimental watch mode, HTTP keep-alive by default, V8 10.7, stable WebCrypto and npm 8.19.2 and llhttp 8.1.0. (summary from the issue)
- [Node v18.11.0](https://nodejs.org/en/blog/release/v18.11.0/) — The 18.x release that also gained experimental watch mode. (summary from the issue)
- [nodemon](https://github.com/remy/nodemon) — The file-watching restarter that the new watch mode resembles. (summary from the issue)
- [Node.js release schedule](https://github.com/nodejs/release) — The Node release working group's policies and schedule. (summary from the issue)
- [Node.js 19 is now available (OpenJS Foundation)](https://openjsf.org/announcement/2022/10/18/node-js-19-is-now-available/) — The foundation's announcement of the release. (summary from the issue)

### Articles

- [Choosing the Best Node.js Docker Image](https://snyk.io/blog/choosing-the-best-node-js-docker-image/) — Liran Tal argues for considering alternatives to plain `FROM node` in a Dockerfile. (summary from the issue)
- [Effortless End-to-End Type-Safety with Phero](https://www.youtube.com/watch?v=BS8nRuszlqo) — A video demo of a TypeScript library for type-safe frontend-backend communication. (summary from the issue)
- [Phero docs](https://phero.dev/docs/Introduction) — Introduction to Phero. (summary from the issue)
- [Phero GitHub repo](https://github.com/phero-hq/phero) — Source code for Phero. (summary from the issue)
- [PowerShell, NPM Scripts, and Silently Dropped Arguments](https://www.lloydatkinson.net/posts/2022/powershell-npm-scripts-and-silently-dropped-arguments/) — Lloyd Atkinson explains why some arguments get lost when PowerShell users run scripts through `npm run`. (summary from the issue)
- [A Next.js Crash Course](https://www.youtube.com/watch?v=uU80SSxn9_c) — A 2.5-hour, up-to-date beginner introduction to Next.js. (summary from the issue)
- [Web Scraping Google Maps with Puppeteer](https://serpdog.io/blog/web-scraping-google-maps) — Shows how to scrape Google Maps with Puppeteer. (summary from the issue)
- [Sending UDP Messages without DNS Lookups](https://hermanradtke.com/sending-udp-messages-in-nodejs-without-dns-lookups/) — Herman J. Radtke III explains how to send UDP messages in Node without triggering DNS lookups. (summary from the issue)
- [How Wix Uses Threading in Node Apps to Cut Kubernetes Pod Costs](https://thenewstack.io/wix-multithreaded-node-js-to-cut-kubernetes-pod-costs/) — The New Stack reports how Wix uses multithreading in Node to reduce the number of pods it runs. (summary from the issue)

### Code and tools

- [Javet 2.0.0](https://www.caoccao.com/Javet/) — Lets JVM apps embed V8 interpreters or full Node runtimes. (summary from the issue)
- [Javet slides](https://docs.google.com/presentation/d/1lQ8xIHuywuE0ydqm2w6xq8OeQZO_WeTLYXW9bNflQb8/edit#slide=id.p) — A slide presentation about Javet. (summary from the issue)
- [Editly 0.14.0](https://github.com/mifi/editly) — Combines Node and FFmpeg for declarative, programmatic video editing. (summary from the issue)
- [lady-gg](https://github.com/stepci/lady-gg) — A simple TypeScript gRPC client. (summary from the issue)

### Quick bytes

- [Awilix 8.0](https://github.com/jeffijoe/awilix) — Inversion of control container for Node. (summary from the issue)
- [Nx 15.0](https://github.com/nrwl/nx/releases/tag/15.0.0) — Smart, fast, extensible build system. (summary from the issue)
- [Nightwatch 2.4](https://github.com/nightwatchjs/nightwatch/releases/tag/v2.4.0) — End-to-end testing framework with improved component testing. (summary from the issue)
- [lowdb 4.0](https://github.com/typicode/lowdb) — Simple local JSON database. (summary from the issue)
- [Prisma 4.5](https://github.com/prisma/prisma/releases/tag/4.5.0) — ORM release with a lot of new features. (summary from the issue)
- [PSD 0.3](https://github.com/webtoon/psd) — Zero-dependency Photoshop file parser. (summary from the issue)
- [fdir 5.3](https://github.com/thecodrr/fdir) — Fast directory crawler and globbing library. (summary from the issue)
- [google-translate 2.0](https://github.com/iamtraction/google-translate) — Uses Google's Translate API. (summary from the issue)
- [Mercurius 11.1](https://github.com/mercurius-js/mercurius) — GraphQL servers on Fastify. (summary from the issue)
- [Mongoist 2.5.6](https://github.com/mongoist/mongoist) — MongoDB driver built around async/await. (summary from the issue)
- [Mojo.js 1.7](https://github.com/mojolicious/mojo.js) — Web framework inspired by Mojolicious. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 19.0 adds watch mode, keep-alive by default, V8 10.7 and stable WebCrypto. · area: runtime
- [nodemon](https://github.com/remy/nodemon) — Restarts Node on file changes. · area: build-tooling
- [phero](https://github.com/phero-hq/phero) — End-to-end type-safe client-server communication for TypeScript. · area: http-networking
- [puppeteer](https://www.npmjs.com/package/puppeteer) — Headless Chrome automation used for scraping. · area: testing
- [Javet](https://www.caoccao.com/Javet/) — Embeds Node and V8 in Java apps; 2.0.0 released. · area: runtime
- [editly](https://github.com/mifi/editly) — Declarative video editing with FFmpeg; 0.14.0 released. · area: cli-terminal
- [lady-gg](https://github.com/stepci/lady-gg) — TypeScript gRPC client. · area: http-networking
- [awilix](https://github.com/jeffijoe/awilix) — Dependency injection container; 8.0 released. · area: utilities
- [nx](https://github.com/nrwl/nx) — Monorepo build system; 15.0 released. · area: build-tooling
- [nightwatch](https://github.com/nightwatchjs/nightwatch) — End-to-end testing; 2.4 improves component tests. · area: testing
- [lowdb](https://github.com/typicode/lowdb) — Local JSON database; 4.0 released. · area: databases-orms
- [prisma](https://github.com/prisma/prisma) — ORM; 4.5 released. · area: databases-orms
- [@webtoon/psd](https://github.com/webtoon/psd) — Photoshop file parser; 0.3 released. · area: utilities
- [fdir](https://github.com/thecodrr/fdir) — Directory crawler and globber; 5.3 released. · area: utilities
- [google-translate](https://github.com/iamtraction/google-translate) — Google Translate API wrapper; 2.0 released. · area: utilities
- [mercurius](https://github.com/mercurius-js/mercurius) — GraphQL for Fastify; 11.1 released. · area: web-frameworks
- [mongoist](https://github.com/mongoist/mongoist) — Async/await MongoDB driver; 2.5.6 released. · area: databases-orms
- [mojo.js](https://github.com/mojolicious/mojo.js) — Real-time web framework; 1.7 released. · area: web-frameworks

## Worth learning next

- What HTTP keep-alive by default changes for outbound connections and load balancers.
- Picking and pinning a minimal Node base image for production containers.

## Source

- Issue on the web: https://nodeweekly.com/issues/459
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/183f62921b0bebd7)
