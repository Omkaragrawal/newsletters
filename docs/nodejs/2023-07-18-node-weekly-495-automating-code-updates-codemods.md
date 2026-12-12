---
title: "Node Weekly #495: Automating code updates with codemods"
source: "Node Weekly"
date: 2023-07-18
topic: nodejs
tags: [node-weekly, codemods, prisma, package-managers, test-runner, security]
link: "https://nodeweekly.com/issues/495"
gmail_thread: "18969ffbf035c03e"
---

## Summary

The lead story shows how a jscodeshift codemod automated the breaking-change upgrade to TypeORM 0.3, a technique that applies to any large mechanical rewrite. The issue also covers Pacquet, an experimental Rust package manager from a Node core member, the Prisma 5.0 release, Node's June security progress, GitHub's passkey beta, the case for Node's native test runner over Jest, and releases of BullMQ, Knex, Octokit, Fastify and Nest.

## Key takeaways

- jscodeshift codemods can apply repetitive API migrations (like TypeORM 0.3's breaking changes) across a codebase automatically.
- Pacquet is an experimental pnpm-style package manager written in Rust, built mainly as a learning project.
- Prisma 5.0 focuses on performance improvements.
- The Node.js team closed 17 security reports in June 2023, up from 2 in May.
- GitHub started a beta of passkey-based passwordless sign-in.
- Knex 2.5 adds a helper for UUID columns in schemas; nve 16.1 can read the Node version from package.json or .nvmrc.

## Links

- [Upgrading TypeORM with jscodeshift](https://dev.clintonblackburn.com/2023/07/15/upgrading-typeorm-with-jscodeshift.html) — Clinton Blackburn writes a codemod to apply TypeORM 0.3.0's breaking changes automatically, a method useful for other rewrites too (summary from the issue)
- [Pacquet](https://github.com/anonrig/pacquet) — Experimental package manager written in Rust by Node core member Yagiz Nizipli, mostly as a learning exercise (summary from the issue)

### Asides

- [Prisma 5.0 released](https://www.prisma.io/blog/prisma-5-f66prwkjx72s) — Announcement of Prisma 5.0 and its performance-focused changes (summary from the issue)
- [Prisma 5 livestream](https://www.youtube.com/watch?v=6rlKp_eBdZA) — An hour-long video walking through what improved in Prisma 5 (summary from the issue)
- [Prisma 5.0.0 changelog](https://github.com/prisma/prisma/releases/tag/5.0.0) — Full release notes for Prisma 5.0.0 (summary from the issue)
- [Node.js security progress report: 17 reports closed](https://openjsf.org/blog/2023/07/17/node-js-security-progress-report-17-reports-closed/) — OpenJS Foundation update showing the Node team closed 17 security reports in June against 2 in May (summary from the issue)
- [Introducing passwordless authentication on GitHub.com](https://github.blog/2023-07-12-introducing-passwordless-authentication-on-github-com/) — GitHub begins a beta of passkey sign-in (summary from the issue)
- [donut.js](https://github.com/EvanZhouDev/donut-js) — A JavaScript take on the famous obfuscated spinning-donut C program (summary from the issue)

### Articles

- [Deploying a Fastify and Vue 3 Static Site to Heroku](https://www.lirantal.com/blog/deploying-a-fastify-vue-3-static-site-to-heroku) — Liran Tal deploys a static Vue site served by Fastify on Heroku, leaving room to add server logic later (summary from the issue)
- [Useful Functions for a (Deno) HTTP Server](https://jollytoad.deno.dev/blog/http_fns) — A functional style for HTTP services using Deno.serve and the http_fns helpers, with ideas that carry over to Node (summary from the issue)
- [You Might Not Need Jest: The Node.js Native Test Runner Is Great](https://pawelgrzybek.com/you-might-not-need-jest-the-node-js-native-test-runner-is-great/) — Paweł Grzybek makes the case for Node's built-in test runner as a Jest replacement (summary from the issue)

### Code and tools

- [YouTube.js](https://github.com/LuanRT/YouTube.js) — Wrapper around YouTube's private InnerTube API used by official clients; 5.5 released (summary from the issue)
- [fusion.ssg](https://fusionssg.com/) — Minimal static site framework for projects where React would be overkill (summary from the issue)
- [nve](https://github.com/ehmicky/nve) — Runs files, commands or a REPL under chosen Node versions; 16.1 reads the version from package.json or .nvmrc (summary from the issue)
- [modbus-serial](https://github.com/yaacov/node-modbus-serial) — Pure JavaScript Modbus implementation over serial or TCP (summary from the issue)
- [BullMQ](https://github.com/taskforcesh/bullmq) — Fast Redis-based distributed queue focused on stability and atomic operations; 4.5 released (summary from the issue)
- [Knex.js 2.5.0 release](https://github.com/knex/knex/releases/tag/2.5.0) — Query builder release with smaller features, including a UUID schema helper (summary from the issue)
- [Knex PR #5617](https://github.com/knex/knex/pull/5617) — The pull request adding the UUID helper to Knex schemas (summary from the issue)
- [Kanel](https://kristiandupont.github.io/kanel/) — Generates TypeScript types by inspecting a live Postgres database (summary from the issue)
- [Octokit.js](https://github.com/octokit/octokit.js) — Official GitHub SDK for browsers, Node and Deno; 3.0 released (summary from the issue)
- [Fastify](https://github.com/fastify/fastify) — Low-overhead web framework; 4.20 released (summary from the issue)
- [HyperExpress](https://github.com/kartikk221/hyper-express) — High-performance HTTP and WebSocket server; 6.8 released (summary from the issue)
- [Nest](https://github.com/nestjs/nest) — Popular server-side framework; 10.1 released (summary from the issue)
- [Mercurius](https://github.com/mercurius-js/mercurius) — GraphQL adapter for Fastify; 13.1 released (summary from the issue)

## Packages and tools

- [jscodeshift](https://www.npmjs.com/package/jscodeshift) — Codemod toolkit used to automate a TypeORM upgrade. · area: build-tooling
- [typeorm](https://www.npmjs.com/package/typeorm) — ORM whose 0.3.0 breaking changes motivated the codemod. · area: databases-orms
- [pacquet](https://github.com/anonrig/pacquet) — Experimental Rust package manager. · area: build-tooling
- [prisma](https://github.com/prisma/prisma) — ORM; 5.0 released with performance work. · area: databases-orms
- [donut.js](https://github.com/EvanZhouDev/donut-js) — JavaScript port of the spinning donut program. · area: cli-terminal
- [fastify](https://github.com/fastify/fastify) — Web framework; 4.20 released. · area: web-frameworks
- [vue](https://www.npmjs.com/package/vue) — Front-end framework used for the static site deployed to Heroku. · area: frontend-ui
- [youtubei.js](https://github.com/LuanRT/YouTube.js) — YouTube InnerTube API wrapper; 5.5 released. · area: http-networking
- [fusion.ssg](https://fusionssg.com/) — Minimal static site generator. · area: frontend-ui
- [nve](https://github.com/ehmicky/nve) — Run commands with specific Node versions; 16.1 reads version files. · area: cli-terminal
- [modbus-serial](https://github.com/yaacov/node-modbus-serial) — Modbus RTU/TCP implementation. · area: http-networking
- [bullmq](https://github.com/taskforcesh/bullmq) — Redis-based queue; 4.5 released. · area: messaging-queues
- [knex](https://github.com/knex/knex) — SQL query builder; 2.5 adds a UUID helper. · area: databases-orms
- [kanel](https://github.com/kristiandupont/kanel) — Generates TypeScript types from Postgres. · area: databases-orms
- [octokit](https://github.com/octokit/octokit.js) — Official GitHub SDK; 3.0 released. · area: http-networking
- [hyper-express](https://github.com/kartikk221/hyper-express) — Fast HTTP and WebSocket server; 6.8 released. · area: web-frameworks
- [@nestjs/core](https://github.com/nestjs/nest) — NestJS framework; 10.1 released. · area: web-frameworks
- [mercurius](https://github.com/mercurius-js/mercurius) — GraphQL adapter for Fastify; 13.1 released. · area: web-frameworks
- [jest](https://www.npmjs.com/package/jest) — Test framework that the native Node runner may replace. · area: testing

## Worth learning next

- Write a small jscodeshift transform for a recurring refactor in your codebase.
- Compare Prisma 5 query performance against your current ORM setup.
- Set up passkeys for your GitHub account.

## Source

- Issue on the web: https://nodeweekly.com/issues/495
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/18969ffbf035c03e)
