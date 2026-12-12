---
title: "Node Weekly #497: Opening up the Node.js toolbox"
source: "Node Weekly"
date: 2023-08-01
topic: nodejs
tags: [node-weekly, package-discovery, v8, cli-apps, npm-security, full-stack-frameworks]
link: "https://nodeweekly.com/issues/497"
gmail_thread: "189b1b8d0229c3b0"
---

## Summary

Node.js Toolbox, a categorised directory of Node packages, now compares weekly downloads, and Bloomberg and Igalia engineers explain how they cut V8 heap snapshots that could take over 30 minutes. The issue also covers PythonMonkey (SpiderMonkey inside Python), the Wasp full-stack framework, moving a TypeScript app to Bun, CLI libraries like Enquirer and Ora 7, and news on Vercel dropping Node 14, upcoming August security releases and npm provenance limits.

## Key takeaways

- Node.js Toolbox groups packages by category and compares their weekly download numbers, useful when picking a library.
- V8 heap snapshots that sometimes took more than 30 minutes were sped up after a Bloomberg-led investigation.
- Vercel stops supporting Node 14 within about two weeks; Node 16 users have until February 2024.
- Node.js security releases for August 8, 2023 cover seven issues of varying severity.
- npm provenance can no longer be published from private source repositories on GitHub.
- A social engineering campaign is pushing npm malware at tech employees.

## Links

- [PythonMonkey: JavaScript/WASM interop in Python](https://medium.com/@willkantorpringle/pythonmonkey-javascript-wasm-interop-in-python-using-spidermonkey-bindings-4a8efce2e598) — Alpha project embedding Mozilla's SpiderMonkey engine in the Python VM, with Node and npm compatibility planned (summary from the issue)
- [Node.js Toolbox](https://nodejstoolbox.com/) — Maxim Orlov's curated, categorised package directory, now with weekly download comparisons (summary from the issue)
- [Speeding Up V8 Heap Snapshots](https://v8.dev/blog/speeding-up-v8-heap-snapshots) — How Bloomberg and Igalia tracked down heap snapshots taking over 30 minutes and made them fast (summary from the issue)
- [Wasp](https://wasp-lang.dev/) — Rails-like full-stack framework on React, Node.js and Prisma, with a GPT-powered app generator (summary from the issue)
- [Migrating a TypeScript App from Node to Bun](https://blog.logrocket.com/migrating-typescript-app-node-js-bun/) — John Reilly moves a TypeScript application from Node to Bun and notes what changed (summary from the issue)

### Code and tools

- [Enquirer](https://github.com/enquirer/enquirer) — Lightweight library for CLI prompts such as text input, toggles and passwords (summary from the issue)
- [Ora](https://github.com/sindresorhus/ora) — Terminal spinner for CLI apps; 7.0 is a new major version (summary from the issue)
- [Crawlee](https://crawlee.dev/) — Mature web crawling, scraping and browser automation library from Apify; 3.5 released (summary from the issue)
- [Hackathon Starter](https://github.com/sahat/hackathon-starter) — Boilerplate for quick Node web apps with auth, OAuth, Bootstrap 5 and account management; 8.0 released (summary from the issue)
- [node-tlds](https://github.com/stephenmathieson/node-tlds) — An up-to-date list of every valid domain TLD for use in Node (summary from the issue)
- [YouTube.js](https://github.com/LuanRT/YouTube.js) — Library for YouTube's private API; 5.8 released (summary from the issue)
- [Octokit.js](https://github.com/octokit/octokit.js) — Batteries-included GitHub SDK; 3.1 released (summary from the issue)
- [eta](https://github.com/eta-dev/eta) — Embedded JS template engine; 3.1 adds Bun support (summary from the issue)
- [NestJS Telegraf](https://github.com/evilsprut/nestjs-telegraf) — Build Telegram bots with NestJS; 2.7 released (summary from the issue)
- [Fastify 4.21.0 release](https://github.com/fastify/fastify/releases/tag/v4.21.0) — New minor release of the Fastify web framework (summary from the issue)
- [LDAPts 6.0.0 release](https://github.com/ldapts/ldapts/releases/tag/6.0.0) — Major release of the TypeScript LDAP client (summary from the issue)
- [Derby](https://github.com/derbyjs/derby) — MVC framework; 2.2 released (summary from the issue)
- [MQTT.js](https://github.com/mqttjs/MQTT.js) — MQTT client library; 5.0 released (summary from the issue)

### Asides

- [Node.js 14 and 16 are being deprecated on Vercel](https://vercel.com/changelog/node-js-14-and-16-are-being-deprecated) — Vercel ends Node 14 support in about two weeks and Node 16 next February (summary from the issue)
- [Node.js site moves to Next.js and Vercel](https://twitter.com/nodejs/status/1686121431560585216) — The Node.js project announces that its website now runs on Next.js hosted by Vercel (summary from the issue)
- [August 2023 security releases](https://nodejs.org/en/blog/vulnerability/august-2023-security-releases) — Advance notice of Node security releases on August 8 fixing seven issues (summary from the issue)
- [Social engineering campaign spreading npm malware](https://socket.dev/blog/social-engineering-campaign-npm-malware) — Socket describes a campaign targeting tech employees to get them to run malicious npm packages (summary from the issue)
- [npm provenance from private source repositories no longer supported](https://github.blog/changelog/2023-07-26-publishing-with-npm-provenance-from-private-source-repositories-is-no-longer-supported/) — GitHub changelog: provenance publishing now requires a public source repository (summary from the issue)

## Packages and tools

- [PythonMonkey](https://medium.com/@willkantorpringle/pythonmonkey-javascript-wasm-interop-in-python-using-spidermonkey-bindings-4a8efce2e598) — Runs JavaScript and Wasm inside Python through SpiderMonkey. · area: runtime
- [Node.js Toolbox](https://nodejstoolbox.com/) — Categorised Node package directory with download comparisons. · area: utilities
- [V8](https://v8.dev/blog/speeding-up-v8-heap-snapshots) — JavaScript engine whose heap snapshots got much faster. · area: runtime
- [wasp](https://github.com/wasp-lang/wasp) — Full-stack React, Node and Prisma framework. · area: web-frameworks
- [Bun](https://bun.sh/) — Alternative runtime a TypeScript app was migrated to. · area: runtime
- [enquirer](https://github.com/enquirer/enquirer) — CLI prompt library. · area: cli-terminal
- [ora](https://github.com/sindresorhus/ora) — Terminal spinner; 7.0 released. · area: cli-terminal
- [crawlee](https://crawlee.dev/) — Web scraping and browser automation; 3.5 released. · area: utilities
- [hackathon-starter](https://github.com/sahat/hackathon-starter) — Node web app boilerplate; 8.0 released. · area: web-frameworks
- [tlds](https://github.com/stephenmathieson/node-tlds) — List of valid domain TLDs. · area: utilities
- [youtubei.js](https://github.com/LuanRT/YouTube.js) — YouTube private API wrapper; 5.8 released. · area: http-networking
- [octokit](https://github.com/octokit/octokit.js) — GitHub SDK; 3.1 released. · area: http-networking
- [eta](https://github.com/eta-dev/eta) — Embedded JS templates; 3.1 supports Bun. · area: web-frameworks
- [nestjs-telegraf](https://github.com/evilsprut/nestjs-telegraf) — Telegram bots with NestJS; 2.7 released. · area: web-frameworks
- [fastify](https://github.com/fastify/fastify) — Web framework; 4.21 released. · area: web-frameworks
- [ldapts](https://github.com/ldapts/ldapts) — LDAP client; 6.0 released. · area: http-networking
- [derby](https://github.com/derbyjs/derby) — MVC framework; 2.2 released. · area: web-frameworks
- [mqtt](https://github.com/mqttjs/MQTT.js) — MQTT client; 5.0 released. · area: messaging-queues
- [Vercel](https://vercel.com/changelog/node-js-14-and-16-are-being-deprecated) — Hosting platform dropping Node 14 and 16. · area: devops-infra
- [Socket](https://socket.dev/blog/social-engineering-campaign-npm-malware) — Supply-chain security service that reported an npm malware campaign. · area: security

## Worth learning next

- Learn how to take and read V8 heap snapshots to debug memory issues.
- Set up npm provenance for a public package published from GitHub Actions.
- Check which deployment targets still run Node 14 or 16 and plan upgrades.

## Source

- Issue on the web: https://nodeweekly.com/issues/497
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/189b1b8d0229c3b0)
