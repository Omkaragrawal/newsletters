---
title: "Node Weekly #384: Should Yarn get included with Node?"
source: "Node Weekly"
date: 2021-04-15
topic: nodejs
tags: [node-weekly, yarn, esm, deno, aws-lambda]
link: "https://nodeweekly.com/issues/384"
gmail_thread: "178d6358d9a0cefc"
---

## Summary

A controversial pull request proposes bundling Yarn 1.x with Node.js and heads to the TSC for a decision, while Kent C. Dodds offers a simple start to ES modules and Deno 1.9 adds a native HTTP/2 web server. Tutorials cover Node DevOps with Docker, a Nuxt and Express video streaming app, Playwright scraping and Postgres transactions with Knex and Objection, and the issue ends with a Q&A with Middy's creators.

## Key takeaways

- The proposal to ship Yarn 1.x with Node was contentious enough to need a TSC decision.
- Kent C. Dodds shows the minimum needed to try ES modules in Node (`"type": "module"` or `.mjs`).
- Deno 1.9 adds a native HTTP/2-capable web server and blob and data URL support.
- Knex and Objection handle Postgres transactions by passing a transaction object through your queries.
- tslog 3.2 is a typed logger that captures stack traces via V8 and prints code frames.
- Middy simplifies AWS Lambda handlers by moving cross-cutting concerns into middleware.

## Links

- [A Simple Start to ES Modules in Node.js](https://kentcdodds.com/blog/super-simple-start-to-es-modules-in-node-js) — Kent C. Dodds's minimal walkthrough for developers who haven't tried ES modules yet (summary from the issue)
- [What About Bundling Yarn 1.x with Node.js? Maybe!](https://github.com/nodejs/node/pull/37277) — The pull request proposing to bundle Yarn 1.x with Node, sent to the TSC for a decision (summary from the issue)
- [Deno 1.9 Released](https://deno.com/blog/v1.9) — Deno 1.9 adds a native HTTP/2-compliant web server and blob and data URL support (summary from the issue)

### Tutorials and stories

- [5 Hours on Node DevOps with Docker](https://www.youtube.com/watch?v=jotpVtFwYBk) — A five-hour video on Docker, Docker Compose, MongoDB and deploying a Node app (summary from the issue)
- [Building a Video Streaming App with Nuxt.js, Node and Express](https://www.smashingmagazine.com/2021/04/building-video-streaming-app-nuxtjs-node-express/) — A Node server that streams video, generates thumbnails and serves captions (summary from the issue)
- [How to Send Tweets with a JavaScript GitHub Action](https://hibbard.eu/tweet-javascript-github-action/) — Builds a GitHub Action that tweets when a pull request is merged (summary from the issue)
- [Scraping the Web with Playwright from Node](https://www.scrapingbee.com/blog/playwright-web-scraping/) — A guide to web scraping with Playwright (summary from the issue)
- [Mastering Postgres Transactions with Knex.js and Objection.js](https://gregberge.com/blog/knex-transactions) — How to run Postgres transactions correctly with Knex and Objection (summary from the issue)

### Code and tools

- [WikiJs: A Wikipedia Interface for Node.js](https://github.com/dijs/wiki) — An API for searching Wikipedia and other MediaWiki sites, fetching content and scraping links (summary from the issue)
- [fast-folder-size 1.2.0: Calculate the Total Size of a Directory](https://github.com/simoneb/fast-folder-size) — Computes a directory's total size, as a CLI or a module (summary from the issue)
- [Electron Boilerplate 9.0: A Boilerplate for Building Electron Apps](https://github.com/szwacz/electron-boilerplate) — An updated starter for Electron apps with current dependencies and structure (summary from the issue)
- [tslog 3.2: 'Beautiful' Logging for Node with TypeScript Support](https://tslog.js.org/) — A fully typed logger with V8-based stack traces and code frames (summary from the issue)
- [JS-YAML: A Fast YAML 1.2 Parser and Dumper](https://github.com/nodeca/js-yaml) — Parses and writes YAML 1.2 in JavaScript (summary from the issue)

### Q&A

- [A Q&A with Will Farrell & Luciano Mammino](https://superhighway.dev/middy-node-interview) — Interview with the creators of Middy, the middleware engine that simplifies AWS Lambda code in Node (summary from the issue)

## Packages and tools

- [yarn](https://www.npmjs.com/package/yarn) — Package manager proposed for bundling with Node. · area: build-tooling
- [Deno](https://deno.com/blog/v1.9) — Runtime; 1.9 adds a native HTTP/2 server. · area: runtime
- [nuxt](https://www.npmjs.com/package/nuxt) — Vue framework used for the streaming app frontend. · area: web-frameworks
- [playwright](https://www.npmjs.com/package/playwright) — Browser automation used for scraping. · area: testing
- [knex](https://www.npmjs.com/package/knex) — SQL query builder with transaction support. · area: databases-orms
- [objection](https://www.npmjs.com/package/objection) — ORM built on Knex. · area: databases-orms
- [wikijs](https://github.com/dijs/wiki) — Wikipedia and MediaWiki interface. · area: utilities
- [fast-folder-size](https://github.com/simoneb/fast-folder-size) — Directory size calculation; 1.2.0. · area: cli-terminal
- [electron-boilerplate](https://github.com/szwacz/electron-boilerplate) — Electron app starter; 9.0. · area: frontend-ui
- [tslog](https://tslog.js.org/) — Typed logger for TypeScript; 3.2. · area: observability
- [js-yaml](https://github.com/nodeca/js-yaml) — YAML 1.2 parser and dumper. · area: utilities
- [middy](https://middy.js.org/) — AWS Lambda middleware engine. · area: devops-infra

## Worth learning next

- Transaction handling patterns in Node with Postgres: passing a transaction through repositories and avoiding leaked connections.
- Corepack and how Node later handled shipping Yarn and pnpm.
- Lambda middleware for input validation, error handling and secrets loading.

## Source

- Issue on the web: https://nodeweekly.com/issues/384
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/178d6358d9a0cefc)
