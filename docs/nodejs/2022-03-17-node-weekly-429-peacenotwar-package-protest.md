---
title: "Node Weekly #429: Damage caused by package-based protest"
source: "Node Weekly"
date: 2022-03-17
topic: nodejs
tags: [node-weekly, supply-chain-security, protestware, security-releases, logging]
link: "https://nodeweekly.com/issues/429"
gmail_thread: "17f9948127f86d78"
---

## Summary

The node-ipc package was changed by its maintainer to corrupt files on systems geolocated to Russia and Belarus, pulling in the peacenotwar protest module, and Snyk explains the fallout. Node announced imminent security releases for an OpenSSL issue, the community-run Faker 6.0 shipped with ESM support, and the tools section includes Taiko, Pino 7.9 and Awilix 7.

## Key takeaways

- node-ipc versions were sabotaged to overwrite files on Russian and Belarusian IPs and to drop the peacenotwar message; pin dependency versions and review updates of widely used packages.
- Node security releases were scheduled to pull in OpenSSL patches for a high-severity issue.
- Faker 6.0 is the first major from the new community team and adds ESM support, with a v5-to-v6 migration guide.
- Node 17.7.1 fixes a url.resolve() regression with URLs containing @.
- Use parameterised queries to avoid SQL injection in Node, and serve HTTPS locally so dev matches production.
- npm-check-updates can update dependencies all at once, selectively or incrementally.

## Links

- [peacenotwar: How an npm Package Protested Russia's Invasion of Ukraine](https://snyk.io/blog/peacenotwar-malicious-npm-node-ipc-package-vulnerability/) — Snyk details how node-ipc began corrupting files on Russia- and Belarus-geolocated systems and spread protest messages via peacenotwar. (summary from the issue)
- [Node.js Security Releases Due Imminently](https://nodejs.org/en/blog/vulnerability/mar-2022-security-releases/) — Notice of upcoming security releases pulling in OpenSSL patches for a high-severity bug. (summary from the issue)
- [Faker 6.0](https://github.com/faker-js/faker) — First major release from the community team now running Faker, adding ESM support. (summary from the issue)

### In brief

- [Node 17.7.1](https://nodejs.org/en/blog/release/v17.7.1/) — Fixes a url.resolve() regression for URLs containing @. (summary from the issue)
- [N|Solid SaaS is now free](https://nodesource.com/blog/NSolid-SaaS-is-now-free) — NodeSource adds a free tier of its hosted Node metrics and process monitoring. (summary from the issue)
- [DevOps.js](https://devopsjsconf.com/) — Virtual conference on building, deploying and monitoring JS apps, March 24-25. (summary from the issue)

### Articles

- [Why and How to Use HTTPS in Your Local Development Environment](https://auth0.com/blog/using-https-in-your-development-environment/) — Explains why HTTPS matters in development and sets it up, including for a simple Node server. (summary from the issue)
- [Updating Node Dependencies Automatically, Selectively, or Incrementally](https://elijahmanor.com/byte/update-node-deps) — Tour of npm-check-updates and its different update modes. (summary from the issue)
- [How to Build a File Upload Service with Vanilla JavaScript](https://blog.logrocket.com/how-to-build-file-upload-service-vanilla-javascript/) — Builds a file upload service using only Node's standard library. (summary from the issue)
- [How Remix Helps Bridge the Network Chasm](https://changelog.com/jsparty/215) — JS Party episode with Kent C. Dodds on what Remix does and where it's going. (summary from the issue)
- [How to Avoid SQL Injection Attacks in Node](https://planetscale.com/blog/how-to-prevent-sql-injection-attacks-in-node-js) — Covers preventing SQL injection in Node applications. (summary from the issue)
- [Google Search Console API from Node](https://fusebit.io/blog/google-search-console-nodejs/) — Shows how to call the Google Search Console API from Node. (summary from the issue)
- [Lessons Learned From Switching to AWS SDK v3 in Node.js Lambda Functions](https://www.readysetcloud.io/blog/allen.helton/lessons-learned-from-switching-to-aws-sdk-v3/) — Practical lessons from migrating Lambda functions to the modular AWS SDK v3. (summary from the issue)

### Code & Tools

- [Taiko](https://github.com/getgauge/taiko) — Higher-level browser automation library with a REPL, aimed at testing with visible browsers. (summary from the issue)
- [Pino 7.9.0](https://github.com/pinojs/pino) — Very low overhead JSON logger, with samples for Fastify, Express, Hapi, Koa and more. (summary from the issue)
- [node-json-db](https://github.com/Belphemur/node-json-db) — Simple file-based JSON data store for when a database is overkill. (summary from the issue)
- [Mongoosastic 5.0](https://github.com/mongoosastic/mongoosastic) — Automatically indexes Mongoose models into Elasticsearch. (summary from the issue)
- [Awilix 7.0](https://github.com/jeffijoe/awilix) — Inversion of Control container for Node. (summary from the issue)
- [Hexo 6.1](https://hexo.io/) — Node-powered static blog framework. (summary from the issue)

## Packages and tools

- [node-ipc](https://www.npmjs.com/package/node-ipc) — IPC library whose maintainer added file-corrupting protestware. · area: security
- [peacenotwar](https://www.npmjs.com/package/peacenotwar) — Protest module pulled in by sabotaged node-ipc versions. · area: security
- [Node.js](https://nodejs.org/) — Runtime; 17.7.1 fix and upcoming OpenSSL security releases. · area: runtime
- [@faker-js/faker](https://github.com/faker-js/faker) — Fake data generator; 6.0 adds ESM. · area: testing
- [N|Solid](https://nodesource.com/blog/NSolid-SaaS-is-now-free) — NodeSource monitoring platform, now with a free SaaS tier. · area: observability
- [npm-check-updates](https://www.npmjs.com/package/npm-check-updates) — Upgrades package.json dependencies to newer versions. · area: build-tooling
- [taiko](https://github.com/getgauge/taiko) — Browser automation library with a REPL. · area: testing
- [pino](https://github.com/pinojs/pino) — Low-overhead JSON logger; 7.9.0 released. · area: observability
- [node-json-db](https://github.com/Belphemur/node-json-db) — File-based JSON data store. · area: databases-orms
- [mongoosastic](https://github.com/mongoosastic/mongoosastic) — Mongoose-to-Elasticsearch indexing; 5.0. · area: databases-orms
- [awilix](https://github.com/jeffijoe/awilix) — IoC container; 7.0 released. · area: utilities
- [hexo](https://hexo.io/) — Static blog framework; 6.1 released. · area: build-tooling

## Worth learning next

- Lockfiles, version pinning and update review as defences against protestware.
- Dependency injection in Node with Awilix.
- Structured logging with Pino and shipping logs from containers.

## Source

- Issue on the web: https://nodeweekly.com/issues/429
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17f9948127f86d78)
