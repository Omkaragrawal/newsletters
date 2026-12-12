---
title: "Node Weekly #372: Google Cloud Functions adds Node 14 support"
source: "Node Weekly"
date: 2021-01-21
topic: nodejs
tags: [node-weekly, nodejs-releases, serverless, crypto, security]
link: "https://nodeweekly.com/issues/372"
gmail_thread: "17725c2d9d8d465a"
---

## Summary

Node 15.6.0 adds AbortSignal support to `fork`, a basic secure heap, an X509Certificate API and `crypto.randomUUID()`, while Google Cloud Functions puts Node 14 into public preview. The rest of the issue mixes a crypto module tutorial, 15 tips for securing GitHub projects, an Ethereum-backed Node API, and releases of Sequelize, AutoCannon, Gluegun and npm 7.4.2.

## Key takeaways

- Node 15.6.0: `child_process.fork` accepts an AbortSignal, `crypto.randomUUID()` arrives, plus a secure heap option and an X509Certificate class.
- Google Cloud Functions offers Node 14 in public preview, but without ES module support at launch.
- `fs.mkdir` with `{ recursive: true }` creates nested directories without extra packages, sync or async.
- AutoCannon 7.0 benchmarks HTTP/1.1 servers with pipelining and HTTPS support.
- Sequelize 6.4 supports Postgres, MySQL, MariaDB, SQLite and SQL Server behind one promise API.

## Links

- [Node v15.6.0 (Current) Released](https://nodejs.org/en/blog/release/v15.6.0/) — Release notes for 15.6.0, adding AbortSignal to `fork`, a basic secure heap, an X509Certificate API and `randomUUID` (summary from the issue)
- [PR: crypto.randomUUID()](https://github.com/nodejs/node/pull/36729) — The pull request that added the `randomUUID` function to Node's crypto module (summary from the issue)
- [Google Cloud Functions Adds Node.js 14 Support](https://cloud.google.com/functions/docs/concepts/nodejs-runtime#nodejs_14_public_preview) — Google's runtime docs announce Node 14 in public preview, without ES module support (summary from the issue)
- [An Introduction to Node's `crypto` Module](https://blog.logrocket.com/node-js-crypto-module-a-tutorial/) — A tutorial with basic examples of hashing, encryption and other uses of the built-in crypto module (summary from the issue)
- [Securing Your GitHub Project](https://marcinhoppe.com/securing-your-github-project/) — Fifteen practical tips for hardening the security of a project hosted on GitHub (summary from the issue)
- [How to Build a Node API for the Ethereum Blockchain](https://www.smashingmagazine.com/2021/01/nodejs-api-ethereum-blockchain/) — Builds the backend for a decentralized music store using Ethereum and IPFS (summary from the issue)

### Tutorials and stories

- [How to Control Hue Lights with JavaScript](https://auth0.com/blog/how-to-control-hue-lights-with-javascript/) — A tutorial on driving Philips Hue smart lights from JavaScript (summary from the issue)
- [Some Language-Agnostic Guidelines on Naming Variables](https://github.com/kettanaito/naming-cheatsheet) — A naming cheatsheet with JavaScript examples that applies to most languages (summary from the issue)
- [Using Polymorphic Data Validation with Nest.js and Mongoose](https://medium.com/javascript-in-plain-english/leverage-polymorphic-data-validation-with-nest-js-and-mongoose-10ae1dcbcf6d) — How to validate arrays holding several data models in MongoDB through Mongoose and NestJS (summary from the issue)
- [How to Recursively Create Directories from Node](https://joshtronic.com/2021/01/17/recursively-create-directories-with-nodejs/) — Creating nested directories in plain Node, both synchronously and asynchronously (summary from the issue)
- [How To Migrate From WordPress To The Eleventy Static Site Generator](https://www.smashingmagazine.com/2020/12/wordpress-eleventy-static-site-generator/) — A step-by-step move of a WordPress site to a Markdown-based Eleventy site (summary from the issue)

### Code and tools

- [Gluegun 4.6.0: A Toolkit for Building Node-Powered CLIs](https://github.com/infinitered/gluegun) — A CLI toolkit bundling templating, argument parsing and other helpers (summary from the issue)
- [Sequelize 6.4.0: Easy-to-Use Multi SQL Dialect ORM](https://github.com/sequelize/sequelize) — Promise-based ORM for Postgres, MySQL, MariaDB, SQLite and SQL Server (summary from the issue)
- [JZZ 1.2.0: A MIDI Library for Node and the Browser](https://github.com/jazz-soft/JZZ) — Brings the Web MIDI API to Node for sending, receiving and playing MIDI on Linux, macOS and Windows (summary from the issue)
- [AutoCannon 7.0: A Fast HTTP/1.1 Benchmarking Tool](https://github.com/mcollina/autocannon) — An HTTP benchmarking tool with pipelining and HTTPS support (summary from the issue)
- [npm 7.4.2 Released](https://github.com/npm/cli/releases/tag/v7.4.2) — Release page for npm CLI 7.4.2 (summary from the issue)
- [Spotter: An Alfred/Spotlight-Style Launcher App](https://spotter-application.github.io/getspotterapp/) — A keyboard launcher in the style of Alfred and Spotlight, built on React Native (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 15.6.0 adds AbortSignal for fork, secure heap, X509Certificate and crypto.randomUUID. · area: runtime
- [Google Cloud Functions](https://cloud.google.com/functions/docs/concepts/nodejs-runtime#nodejs_14_public_preview) — Serverless platform; Node 14 runtime in public preview. · area: devops-infra
- [mongoose](https://www.npmjs.com/package/mongoose) — MongoDB ODM used for polymorphic validation with NestJS. · area: databases-orms
- [Eleventy](https://www.npmjs.com/package/@11ty/eleventy) — Static site generator targeted in the WordPress migration guide. · area: build-tooling
- [gluegun](https://github.com/infinitered/gluegun) — Toolkit for building CLIs; 4.6.0 released. · area: cli-terminal
- [sequelize](https://github.com/sequelize/sequelize) — Multi-dialect SQL ORM; 6.4.0 released. · area: databases-orms
- [JZZ](https://github.com/jazz-soft/JZZ) — MIDI library for Node and browsers; 1.2.0 released. · area: utilities
- [autocannon](https://github.com/mcollina/autocannon) — HTTP/1.1 benchmarking tool; 7.0 released. · area: testing
- [npm](https://github.com/npm/cli/releases/tag/v7.4.2) — Package manager CLI; 7.4.2 released. · area: build-tooling
- [Spotter](https://github.com/spotter-application/spotter) — Alfred/Spotlight-style launcher app, GPL licensed. · area: frontend-ui

## Worth learning next

- Generate IDs with `crypto.randomUUID()` and cancel child processes with AbortController in a Node service.
- Load-test an Express or Fastify API with AutoCannon and read the latency percentiles.
- Repository security hygiene: branch protection, Dependabot and secret scanning.

## Source

- Issue on the web: https://nodeweekly.com/issues/372
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17725c2d9d8d465a)
