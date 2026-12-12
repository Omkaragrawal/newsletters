---
title: "Node Weekly #519: Adonis v6"
source: "Node Weekly"
date: 2024-01-30
topic: nodejs
tags: [node-weekly, web-frameworks, npm, supply-chain-security, typescript, git-hooks]
link: "https://nodeweekly.com/issues/519"
gmail_thread: "18d5b85676ff13ee"
---

## Summary

AdonisJS v6 leads the issue, moving the TypeScript-first framework to ESM by default with more type safety and a new validator. There is a guide to publishing an npm library the modern way with provenance, TypeScript 5.4 beta, more npm registry abuse (packages storing movies and malware stealing SSH keys), and releases including Husky 9, Payload 2.9, Keyv and Fastify 4.26.

## Key takeaways

- AdonisJS v6 is ESM by default, adds typed routes and middleware, and ships a new validation library.
- Publishing an npm library with provenance can be automated end to end from CI.
- npm abuse continues: 748 packages were found storing movies, and others tried to steal SSH keys.
- Keyv gives one key-value API with in-memory default and backends like Redis, SQLite, Postgres, MySQL, etcd and Mongo, plus a tiered mode.
- Husky 9 simplifies setting up git hooks for linting and tests.
- Puppeteer 21.10 adds experimental `browser.debugInfo`; Ottoman 2.4 adds full-text search for Couchbase.

## Links

- [AdonisJS v6 announcement](https://adonisjs.com/blog/adonisjs-v6-announcement) — Harminder Virk announces v6 of the TypeScript-first framework: ESM by default, more type safety and a new validator. (summary from the issue)
- [Starting and Publishing a Library: The Modern Way](https://advancedweb.hu/modern-javascript-library-starter/) — Tamás Sallai walks through creating, testing, packaging and automatically publishing a library to npm with provenance. (summary from the issue)

### In brief

- [Announcing TypeScript 5.4 Beta](https://devblogs.microsoft.com/typescript/announcing-typescript-5-4-beta/) — The beta release post for TypeScript 5.4. (summary from the issue)
- [npm flooded with 748 packages that store movies](https://blog.sonatype.com/npm-flooded-with-748-packages-that-store-movies) — Sonatype reports hundreds of npm packages being used to host movie files. (summary from the issue)
- [npm registry abused to host SSH key-stealing malware](https://www.scmagazine.com/news/github-npm-registry-abused-to-host-ssh-key-stealing-malware) — Report on malicious npm packages that try to steal SSH keys. (summary from the issue)
- [Eleventy high performance blog](https://github.com/google/eleventy-high-performance-blog) — A Google-backed blog template focused on performance for the Eleventy static site generator. (summary from the issue)
- [Eleventy](https://www.11ty.dev/) — Homepage of the Node-powered static site generator. (summary from the issue)
- [Eleventy v3 canary](https://www.11ty.dev/blog/canary-eleventy-v3/) — Eleventy 3.0 is in canary and the team wants testers. (summary from the issue)

### Articles and videos

- [Deploying Node.js Apps on AWS EC2, step by step](https://www.youtube.com/watch?v=nQdyiK7-VlQ) — Sam Meech-Ward deploys a Node app to EC2 by hand, useful for learning the pieces before automating. (summary from the issue)
- [How TypeScript Can Help in Modelling Business Workflows](https://event-driven.io/en/how_to_have_fun_with_typescript_and_workflow/) — Oskar Dudycz uses TypeScript's type system to model business workflows. (summary from the issue)
- [Inside .git](https://jvns.ca/blog/2024/01/26/inside-git/) — Julia Evans explains what lives inside Git's `.git` directory. (summary from the issue)

### Code and tools

- [Keyv](https://github.com/jaredwray/keyv/blob/main/packages/keyv/README.md) — Simple key-value storage with an in-memory default and pluggable persistent backends. (summary from the issue)
- [Keyv tiered](https://github.com/jaredwray/keyv/tree/main/packages/tiered) — Keyv's tiered storage approach combining several stores. (summary from the issue)
- [Payload CMS](https://payloadcms.com/) — Node headless CMS with a customisable React admin, GraphQL and REST APIs, auth and uploads; now at 2.9. (summary from the issue)
- [Payload on GitHub](https://github.com/payloadcms/payload) — Source repository for Payload. (summary from the issue)
- [Husky 9 release](https://github.com/typicode/husky/releases/tag/v9.0.1) — Husky 9 makes git hooks for linting commits and running tests easier to set up. (summary from the issue)
- [Husky homepage](https://typicode.github.io/husky/) — Docs site for Husky. (summary from the issue)
- [RDB 3.5](https://rdbjs.org/) — Database-agnostic ORM for Node supporting JS, TypeScript, ESM and CJS, now with Oracle support. (summary from the issue)
- [RDB on GitHub](https://github.com/alfateam/rdb) — Source repository for RDB. (summary from the issue)
- [create-dmg 7.0](https://github.com/sindresorhus/create-dmg) — Builds good-looking DMG installers for macOS apps. (summary from the issue)
- [Sindre Sorhus on npm](https://www.npmjs.com/~sindresorhus) — The author's npm profile with over a thousand packages. (summary from the issue)
- [Sindre Sorhus apps](https://sindresorhus.com/apps) — The author's collection of macOS apps. (summary from the issue)

### Releases

- [Puppeteer 21.10.0](https://github.com/puppeteer/puppeteer/releases/tag/puppeteer-core-v21.10.0) — Node API for Chrome, with experimental `browser.debugInfo`. (summary from the issue)
- [Restify 11.2](https://github.com/restify/node-restify) — Framework for RESTful web services. (summary from the issue)
- [aws-lambda-fastify 4.0](https://github.com/fastify/aws-lambda-fastify) — Runs Fastify apps on AWS Lambda. (summary from the issue)
- [Fastify 4.26.0](https://github.com/fastify/fastify/releases/tag/v4.26.0) — Release of the low-overhead web framework. (summary from the issue)
- [Ottoman 2.4](https://github.com/couchbaselabs/node-ottoman) — Couchbase ODM, now with full-text search. (summary from the issue)
- [cookie-session 2.1](https://github.com/expressjs/cookie-session) — Simple cookie-based session middleware. (summary from the issue)
- [Nightwatch.js 3.4](https://github.com/nightwatchjs/nightwatch/releases/tag/v3.4.0) — End-to-end testing framework release. (summary from the issue)
- [Flatbush 4.4](https://github.com/mourner/flatbush) — Fast spatial index for 2D points and rectangles. (summary from the issue)
- [dnt 0.40](https://github.com/denoland/dnt) — Converts Deno code into an npm package. (summary from the issue)
- [Faker 8.4](https://fakerjs.dev/) — Generates fake data on demand. (summary from the issue)
- [Got 14.1](https://github.com/sindresorhus/got) — Human-friendly HTTP request library. (summary from the issue)
- [Undici 6.5](https://github.com/nodejs/undici) — Node's HTTP/1.1 client. (summary from the issue)

## Packages and tools

- [AdonisJS](https://adonisjs.com/blog/adonisjs-v6-announcement) — TypeScript-first web framework; v6 is ESM by default with typed routes and a new validator. · area: web-frameworks
- [TypeScript](https://devblogs.microsoft.com/typescript/announcing-typescript-5-4-beta/) — Typed JavaScript; 5.4 beta released. · area: build-tooling
- [Eleventy](https://www.11ty.dev/) — Static site generator; v3 in canary. · area: frontend-ui
- [keyv](https://github.com/jaredwray/keyv/blob/main/packages/keyv/README.md) — Key-value storage with pluggable backends. · area: databases-orms
- [Payload](https://github.com/payloadcms/payload) — Headless CMS on Node; 2.9 released. · area: web-frameworks
- [husky](https://github.com/typicode/husky/releases/tag/v9.0.1) — Git hooks manager; v9 simplifies setup. · area: build-tooling
- [rdb](https://github.com/alfateam/rdb) — Database-agnostic ORM; 3.5 adds Oracle. · area: databases-orms
- [create-dmg](https://github.com/sindresorhus/create-dmg) — macOS DMG builder; 7.0 released. · area: cli-terminal
- [puppeteer](https://github.com/puppeteer/puppeteer/releases/tag/puppeteer-core-v21.10.0) — Chrome automation; 21.10 adds browser.debugInfo. · area: testing
- [restify](https://github.com/restify/node-restify) — REST API framework; 11.2 released. · area: web-frameworks
- [aws-lambda-fastify](https://github.com/fastify/aws-lambda-fastify) — Fastify on AWS Lambda; 4.0 released. · area: devops-infra
- [fastify](https://github.com/fastify/fastify/releases/tag/v4.26.0) — Web framework; 4.26.0 released. · area: web-frameworks
- [ottoman](https://github.com/couchbaselabs/node-ottoman) — Couchbase ODM; 2.4 adds full-text search. · area: databases-orms
- [cookie-session](https://github.com/expressjs/cookie-session) — Cookie session middleware; 2.1 released. · area: web-frameworks
- [nightwatch](https://github.com/nightwatchjs/nightwatch/releases/tag/v3.4.0) — End-to-end test framework; 3.4 released. · area: testing
- [flatbush](https://github.com/mourner/flatbush) — 2D spatial index; 4.4 released. · area: utilities
- [dnt](https://github.com/denoland/dnt) — Deno-to-npm build tool; 0.40 released. · area: build-tooling
- [Faker](https://fakerjs.dev/) — Fake data generator; 8.4 released. · area: testing
- [got](https://github.com/sindresorhus/got) — HTTP request library; 14.1 released. · area: http-networking
- [undici](https://github.com/nodejs/undici) — HTTP/1.1 client; 6.5 released. · area: http-networking

## Worth learning next

- npm provenance and automated publishing from CI with trusted builds.
- Modelling workflows and state machines with TypeScript's type system.
- How to vet dependencies against registry abuse and typosquatting.

## Source

- Issue on the web: https://nodeweekly.com/issues/519
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/18d5b85676ff13ee)
