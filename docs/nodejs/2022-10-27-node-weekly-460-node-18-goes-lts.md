---
title: "Node Weekly #460: Node 18 goes LTS"
source: "Node Weekly"
date: 2022-10-27
topic: nodejs
tags: [node-weekly, nodejs-releases, npm, logging, supply-chain-security]
link: "https://nodeweekly.com/issues/460"
gmail_thread: "1841a3e3ab9fb8c3"
---

## Summary

Node 18 ("Hydrogen") becomes active LTS with v18.12.0, supported until October 2023 in active status. npm 9.0.0 ships as a cleanup release, Next.js 13 introduces the app directory with React Server Components, and Snyk covers secure URL validation. Tools include route-list for printing an app's routes, npkill for clearing old node_modules folders, patch-package and a review of five logging libraries.

## Key takeaways

- Node 18.12.0 moves the 18.x line to active LTS (codename Hydrogen), so it is the safe production target.
- npm 9.0.0 standardises defaults and removes legacy config rather than adding big features.
- Next.js 13 adds an `app` directory built on React Server Components to ship less client JavaScript.
- Validate URLs with the WHATWG URL parser and check protocol and host explicitly rather than relying on regexes.
- Socket describes "bin script confusion", where a malicious package can overwrite another package's bin.
- Logging options compared: Winston, Pino, Bunyan, loglevel and npmlog.

## Links

### Top stories

- [route-list](https://github.com/VladimirMikulic/route-list) — A CLI that lists every endpoint of an Express, Koa, Hapi or Fastify app. (summary from the issue)
- [Node 18 Becomes Active LTS with v18.12.0](https://nodejs.org/en/blog/release/v18.12.0/) — Node 18 moves from Current to active LTS, codenamed Hydrogen. (summary from the issue)
- [Secure JavaScript URL Validation](https://snyk.io/blog/secure-javascript-url-validation/) — Considerations for rejecting malformed or dangerous URLs in an app. (summary from the issue)
- [Next.js 13](https://nextjs.org/blog/next-13) — Introduces an `app` directory and React Server Components to reduce client-side JavaScript. (summary from the issue)
- [npm 9.0.0 Released](https://github.blog/changelog/2022-10-24-npm-v9-0-0-released/) — A release focused on standardising defaults and cleaning up legacy configuration. (summary from the issue)

### In brief

- [Strapi](https://strapi.io/) — The headless CMS homepage. (summary from the issue)
- [Announcing Strapi Cloud beta](https://strapi.io/blog/announcing-strapi-cloud-beta) — Strapi seeks existing users to beta test its hosted offering. (summary from the issue)
- [npm bin script confusion](https://socket.dev/blog/npm-bin-script-confusion) — Socket describes another npm attack vector malicious packages could use. (summary from the issue)
- [How to Use the Node Docker Official Image](https://www.docker.com/blog/how-to-use-the-node-docker-official-image/) — Docker explains how to use the official Node image. (summary from the issue)

### Code and tools

- [npkill](https://github.com/voidcosmos/npkill) — Lists node_modules folders with their sizes so you can pick which to delete; a new version is out. (summary from the issue)
- [patch-package 6.5](https://github.com/ds300/patch-package) — Applies and keeps patches to dependencies your app relies on. (summary from the issue)
- [Five Node.js Logging Libraries to Consider](https://www.highlight.io/blog/nodejs-logging-libraries) — A brief review of Winston, Pino, Bunyan, loglevel and npmlog. (summary from the issue)
- [Unfurl 6.0](https://github.com/jacktuck/unfurl) — Scrapes metadata from oEmbed, Twitter cards and Open Graph tags. (summary from the issue)
- [Opus 0.9](https://github.com/discordjs/opus) — Native bindings for the libopus audio codec. (summary from the issue)

### Quick bytes

- [SVGO 3.0](https://github.com/svg/svgo) — A tool for optimising SVG files. (summary from the issue)
- [Slonik 32.0](https://github.com/gajus/slonik) — A type-safe Postgres client with composable queries. (summary from the issue)
- [ws 8.10](https://github.com/websockets/ws) — WebSocket client and server library. (summary from the issue)
- [Wild Wild Path 3.3](https://github.com/ehmicky/wild-wild-path) — Object property paths with wildcards and regexps. (summary from the issue)
- [Mercurius 11.2](https://github.com/mercurius-js/mercurius) — GraphQL servers on Fastify. (summary from the issue)
- [node-geo-tz 7.0.3](https://github.com/evansiroky/node-geo-tz) — Finds the time zone for GPS coordinates. (summary from the issue)

## Packages and tools

- [route-list](https://github.com/VladimirMikulic/route-list) — CLI listing routes of Express, Koa, Hapi and Fastify apps. · area: cli-terminal
- [Node.js](https://nodejs.org/) — Runtime; 18.12.0 makes 18.x active LTS. · area: runtime
- [next](https://nextjs.org/blog/next-13) — React framework; 13 adds the app directory and Server Components. · area: web-frameworks
- [npm](https://github.com/npm/cli) — Package manager; 9.0.0 cleans up defaults and legacy config. · area: build-tooling
- [strapi](https://strapi.io/) — Headless CMS; Strapi Cloud enters beta. · area: web-frameworks
- [Socket](https://socket.dev/blog/npm-bin-script-confusion) — Supply-chain security scanner for npm packages. · area: security
- [npkill](https://github.com/voidcosmos/npkill) — Finds and deletes old node_modules folders. · area: cli-terminal
- [patch-package](https://github.com/ds300/patch-package) — Patches dependencies in place; 6.5 released. · area: build-tooling
- [winston](https://www.npmjs.com/package/winston) — Multi-transport logger. · area: observability
- [pino](https://www.npmjs.com/package/pino) — Fast JSON logger. · area: observability
- [bunyan](https://www.npmjs.com/package/bunyan) — JSON logging library. · area: observability
- [loglevel](https://www.npmjs.com/package/loglevel) — Minimal level-based logger. · area: observability
- [npmlog](https://www.npmjs.com/package/npmlog) — The logger npm uses. · area: observability
- [unfurl.js](https://github.com/jacktuck/unfurl) — Metadata scraper for oEmbed, Twitter cards and Open Graph; 6.0 released. · area: utilities
- [@discordjs/opus](https://github.com/discordjs/opus) — Native libopus bindings; 0.9 released. · area: utilities
- [svgo](https://github.com/svg/svgo) — SVG optimiser; 3.0 released. · area: frontend-ui
- [slonik](https://github.com/gajus/slonik) — Postgres client; 32.0 released. · area: databases-orms
- [ws](https://github.com/websockets/ws) — WebSocket library; 8.10 released. · area: http-networking
- [wild-wild-path](https://github.com/ehmicky/wild-wild-path) — Wildcard object paths; 3.3 released. · area: utilities
- [mercurius](https://github.com/mercurius-js/mercurius) — GraphQL for Fastify; 11.2 released. · area: web-frameworks
- [geo-tz](https://github.com/evansiroky/node-geo-tz) — Time zone lookup from coordinates; 7.0.3 released. · area: utilities

## Worth learning next

- Planning upgrades onto Node 18 LTS (fetch, test runner, OpenSSL 3 changes).
- Structured JSON logging with Pino and shipping logs to a central store.

## Source

- Issue on the web: https://nodeweekly.com/issues/460
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1841a3e3ab9fb8c3)
