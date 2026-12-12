---
title: "Node Weekly #457: Digging into dependencies with npm query"
source: "Node Weekly"
date: 2022-10-06
topic: nodejs
tags: [node-weekly, npm, supply-chain-security, docker, postgres]
link: "https://nodeweekly.com/issues/457"
gmail_thread: "183ae58755a980a2"
---

## Summary

Phylum reports an active typosquatting campaign on npm, and Axios finally reaches 1.0 with mostly minor changes. Elijah Manor shows how to combine `npm query` with jq to inspect dependencies, David Herron introduces Node's built-in test runner, and TypeScript 4.9 beta adds the `satisfies` operator. The rest covers Docker best practices for Node, routing Postgres queries between primary and replicas, and zx 7.1.

## Key takeaways

- Typosquatted npm packages keep appearing; double-check package names before installing.
- Axios 1.0 is mostly a version-number milestone with minor changes.
- `npm query` output is JSON, so piping it to jq makes ad-hoc dependency audits easy.
- Node's built-in test runner (Node 18.8+) needs no external dependencies.
- TypeScript 4.9's `satisfies` checks a value against a type without widening its inferred type.
- Containerising Node: use small, pinned base images, run as non-root, handle signals properly and use multi-stage builds.

## Links

### Top stories

- [An Active Typosquatting Campaign Targeting npm Users](https://blog.phylum.io/phylum-detects-active-typosquatting-campaign-targeting-npm-developers) — Phylum found a campaign of look-alike npm package names, since removed from the registry. (summary from the issue)
- [Axios 1.0](https://github.com/axios/axios/releases/tag/v1.0.0) — The popular HTTP client reaches 1.0 with mostly minor changes. (summary from the issue)
- [Axios homepage](https://axios-http.com/) — Official site and docs for Axios. (summary from the issue)
- [Using npm query and jq to Dig Into Your Dependencies](https://www.youtube.com/watch?v=h_ZpixOgKDY) — Elijah Manor's five-minute video on querying dependencies with `npm query` and when it helps. (summary from the issue)
- [npm dependency selector syntax](https://github.blog/changelog/2022-08-03-introducing-the-new-npm-dependency-selector-syntax/) — GitHub's changelog introducing `npm query`. (summary from the issue)
- [The New Test Framework Built-In to Node.js 18.8.0](https://techsparx.com/nodejs/testing/node-test.html) — David Herron's guided introduction to Node's built-in test runner, which needs no extra dependencies. (summary from the issue)
- [Announcing TypeScript 4.9 Beta](https://devblogs.microsoft.com/typescript/announcing-typescript-4-9-beta/) — Adds the `satisfies` operator and better narrowing with unlisted properties. (summary from the issue)

### Articles

- [On Quality Code: Node.js Design Patterns and Performance](https://sprkl.dev/quality-code-node-js-design-patterns-and-performance/) — An interview with Luciano Mammino covering serverless, design patterns and streams. (summary from the issue)
- [Ten Best Practices to Containerize Node Apps with Docker](https://snyk.io/blog/10-best-practices-to-containerize-nodejs-web-applications-with-docker/) — Production advice for building optimised, secure Node Docker images. (summary from the issue)
- [Node.js Docker cheat sheet (PDF)](https://snyk.io/wp-content/uploads/NodeJS-CheatSheet.pdf) — A printable summary of the same practices. (summary from the issue)
- [Routing Postgres Queries Between Read-Write and Read-Only Instances](https://contra.com/p/3oqY62QO-routing-postgresgl-queries-between-read-write-read-only-instances) — How to send Postgres queries to the primary or to read replicas. (summary from the issue)
- [Hosting a Ghost 5 Site on Fly.io's Free Tier in Two Minutes](https://www.autodidacts.io/host-ghost-mysql8-on-fly-io-free-tier/) — Running a Ghost 5 blog on Fly.io's free tier. (summary from the issue)

### Code and tools

- [zx 7.1](https://github.com/google/zx/releases/tag/7.1.0) — Google's JavaScript scripting tool adds an `--install` option that installs a script's imported packages. (summary from the issue)
- [zx README](https://github.com/google/zx#-zx) — Overview and usage docs for zx. (summary from the issue)
- [Serverless-Postgres 2.0](https://github.com/MatteoGioioso/serverless-pg) — Manages Postgres connections at serverless scale on top of node-pg, as an alternative to connection proxies. (summary from the issue)
- [Sharing 1.0](https://github.com/parvardegr/sharing) — Shares a directory over HTTP and shows a QR code so phones on the same network can open it. (summary from the issue)

### Releases

- [Middy 3.5](https://github.com/middyjs/middy) — Middleware framework for AWS Lambda. (summary from the issue)
- [Fastify 4.7](https://github.com/fastify/fastify) — A quick, lightweight web framework. (summary from the issue)
- [SuperTest 6.3](https://github.com/visionmedia/supertest) — HTTP API testing library built on superagent. (summary from the issue)
- [Ow 1.1](https://github.com/sindresorhus/ow) — Chainable function argument validation. (summary from the issue)
- [nodejs-speech 5.1](https://github.com/googleapis/nodejs-speech) — Google Cloud Speech client with early Speech v2 API support. (summary from the issue)
- [Sequelize 6.24](https://github.com/sequelize/sequelize) — ORM for many SQL databases. (summary from the issue)
- [Bull 4.10](https://github.com/OptimalBits/bull) — Redis-based job queue focused on reliability. (summary from the issue)
- [Happy DOM 7.0](https://github.com/capricorn86/happy-dom) — A headless browser DOM implementation in JavaScript. (summary from the issue)
- [meilisearch-js 0.28](https://github.com/meilisearch/meilisearch-js) — JavaScript client for the Meilisearch search engine. (summary from the issue)

## Packages and tools

- [axios](https://github.com/axios/axios) — HTTP client; 1.0 released with mostly minor changes. · area: http-networking
- [npm](https://github.com/npm/cli) — Package manager; `npm query` selects dependencies with CSS-like selectors. · area: build-tooling
- [node:test](https://techsparx.com/nodejs/testing/node-test.html) — Node's built-in test runner. · area: testing
- [typescript](https://devblogs.microsoft.com/typescript/announcing-typescript-4-9-beta/) — Typed JavaScript; 4.9 beta adds `satisfies`. · area: build-tooling
- [Ghost](https://www.autodidacts.io/host-ghost-mysql8-on-fly-io-free-tier/) — Node blogging platform hosted on Fly.io. · area: web-frameworks
- [zx](https://github.com/google/zx) — Scripting with JavaScript; 7.1 adds `--install`. · area: cli-terminal
- [serverless-postgres](https://github.com/MatteoGioioso/serverless-pg) — Serverless Postgres connection manager; 2.0 released. · area: databases-orms
- [sharing](https://github.com/parvardegr/sharing) — Shares directories to phones via QR code; 1.0 released. · area: cli-terminal
- [middy](https://github.com/middyjs/middy) — Lambda middleware; 3.5 released. · area: devops-infra
- [fastify](https://github.com/fastify/fastify) — Web framework; 4.7 released. · area: web-frameworks
- [supertest](https://github.com/visionmedia/supertest) — HTTP API testing; 6.3 released. · area: testing
- [ow](https://github.com/sindresorhus/ow) — Argument validation; 1.1 released. · area: data-validation
- [@google-cloud/speech](https://github.com/googleapis/nodejs-speech) — Cloud Speech client; 5.1 adds early v2 API support. · area: ai-llm
- [sequelize](https://github.com/sequelize/sequelize) — SQL ORM; 6.24 released. · area: databases-orms
- [bull](https://github.com/OptimalBits/bull) — Redis job queue; 4.10 released. · area: messaging-queues
- [happy-dom](https://github.com/capricorn86/happy-dom) — Headless DOM for tests; 7.0 released. · area: testing
- [meilisearch](https://github.com/meilisearch/meilisearch-js) — Meilisearch client; 0.28 released. · area: databases-orms

## Worth learning next

- Routing reads to Postgres replicas and dealing with replication lag.
- Hardening Node Docker images (non-root user, dumb-init, multi-stage builds).

## Source

- Issue on the web: https://nodeweekly.com/issues/457
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/183ae58755a980a2)
