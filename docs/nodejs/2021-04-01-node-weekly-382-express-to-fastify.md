---
title: "Node Weekly #382: Catching the Express to Fastify?"
source: "Node Weekly"
date: 2021-04-01
topic: nodejs
tags: [node-weekly, fastify, express, aws-lambda, nodejs-releases, security]
link: "https://nodeweekly.com/issues/382"
gmail_thread: "1788e6ae4e8e5098"
---

## Summary

Simon Plenderleith shows how to migrate an Express app to Fastify, and the Node.js project pre-announces high-severity security releases for every active line. Middy 2.0 lands for AWS Lambda, Node 15.13.0 adds `btoa`/`atob` to Buffer, and Node 12.22.0 LTS makes ES modules stable; other items cover a `netmask` octal-parsing vulnerability, Husky 6, Node Redis 3.1 and graphile-worker.

## Key takeaways

- Fastify offers a migration path from Express, with schema-based validation and faster serialization.
- Node 12.22.0 LTS marks ES modules stable, deprecates the legacy HTTP parser and moves node-api to version 8.
- Node 15.13.0 bundles npm 7.7.6 and adds `btoa` and `atob`.
- The `netmask` package misread IP addresses with leading zeros as decimal instead of octal, which could enable SSRF and similar attacks; upgrade it.
- Middy 2.0 drops Node 10, deprecates some middleware and adds CloudWatch and S3 middleware.
- Husky 6 returns to the MIT license, drops dependencies and works better with npm 7 and Yarn 2.

## Links

- [How to Migrate Your App from Express to Fastify](https://www.sitepoint.com/express-to-fastify-migrate/) — Simon Plenderleith explains what Fastify offers and walks through migrating an Express app (summary from the issue)
- [From Express to Fastify in Node.js](https://pawelgrzybek.com/from-express-to-fastify-in-node-js/) — Pawel Grzybek's post on reasons for moving from Express to Fastify (summary from the issue)
- [April 2021 Security Releases Coming Next Week](https://nodejs.org/en/blog/vulnerability/april-2021-security-releases/) — Advance notice of releases fixing high-severity issues in the 10.x, 12.x, 14.x and 15.x lines (summary from the issue)
- [Middy 2.0: Node Middleware Engine for AWS Lambda](https://middy.js.org/) — Site for Middy 2.0, which drops Node 10, deprecates some middleware and adds CloudWatch and S3 middleware (summary from the issue)
- [Middy 2.0.0 release notes](https://github.com/middyjs/middy/releases/tag/2.0.0) — Detailed changes in the 2.0 release (summary from the issue)
- [Node v15.13.0 (Current) Released](https://nodejs.org/en/blog/release/v15.13.0/) — Release notes: npm 7.7.6 plus `btoa` and `atob` in Buffer (summary from the issue)
- [Node v12.22.0 (LTS) Released](https://nodejs.org/en/blog/release/v12.22.0/) — LTS update with backports, stable ES modules, the legacy HTTP parser deprecated and node-api v8 (summary from the issue)

### Tutorials and stories

- [A Deep Dive into the Eleventy Static Site Generator](https://www.smashingmagazine.com/2021/03/eleventy-static-site-generator/) — An in-depth tour of the Node-based Eleventy static site generator (summary from the issue)
- [Examples of Go(lang) Compared to Node.js](https://github.com/miguelmota/golang-for-nodejs-developers) — A side-by-side reference showing Node idioms and their Go equivalents (summary from the issue)
- [How the Popular `netmask` Package Was Vulnerable to Octal Input Data](https://sick.codes/universal-netmask-npm-package-used-by-270000-projects-vulnerable-to-octal-input-data-server-side-request-forgery-remote-file-inclusion-local-file-inclusion-and-more-cve-2021-28918/) — Write-up of CVE-2021-28918, where netmask mishandled octal-notated IP addresses (summary from the issue)
- [Managing Multiple Threads In Node](https://dev.to/johnjardincodes/managing-multiple-threads-in-node-js-3mpc) — Using multiple threads to improve Node app performance, with a video version (summary from the issue)
- [How To Deploy Your Node App on AWS with NGINX and SSL](https://dev.to/shadid12/how-to-deploy-your-node-js-app-on-aws-with-nginx-and-ssl-3p5l) — A basic manual deployment of a Node app on AWS behind NGINX with SSL (summary from the issue)
- [What's New in Mongoose 5.12: Populate Transform](http://thecodebarbarian.com/whats-new-in-mongoose-5-12-populate-transform.html) — Mongoose 5.12 can run a function on every populated document (summary from the issue)

### Code and tools

- [eslint-plugin-clean-regex: ESLint Plugin for Better Regular Expressions](https://github.com/RunDevelopment/eslint-plugin-clean-regex) — Flags redundant regex patterns and can optimize character classes (summary from the issue)
- [Faker.js 5.5: Generate Realistic Fake Data in Node and Browser](https://github.com/Marak/Faker.js) — The fake data library is maintained again, with a paid API to fund it (summary from the issue)
- [Husky 6.0: Git Hooks Made Easier](https://github.com/typicode/husky) — Husky 6 goes back to MIT, drops dependencies and works better with npm 7 and Yarn 2 (summary from the issue)
- [Node Redis 3.1.0: A High Performance Redis Client Library](https://github.com/NodeRedis/node-redis) — Release with improved Redis 6 support (summary from the issue)
- [Prray: A 'Promisified' Array](https://github.com/Bin-Huang/prray) — An Array-compatible class with async versions of methods like map and filter (summary from the issue)
- [Worker 0.10.0: A High Performance Node + Postgres Job Queue](https://github.com/graphile/worker) — A Postgres-backed job queue that can also run jobs queued from Postgres triggers or functions (summary from the issue)

## Packages and tools

- [fastify](https://www.npmjs.com/package/fastify) — Fast web framework; migration path from Express. · area: web-frameworks
- [express](https://www.npmjs.com/package/express) — Web framework being migrated away from. · area: web-frameworks
- [Node.js](https://nodejs.org/) — Runtime; 15.13.0 adds btoa/atob and 12.22.0 LTS makes ESM stable. · area: runtime
- [middy](https://middy.js.org/) — Middleware engine for AWS Lambda; 2.0 released. · area: devops-infra
- [Eleventy](https://www.npmjs.com/package/@11ty/eleventy) — Node static site generator. · area: build-tooling
- [netmask](https://www.npmjs.com/package/netmask) — IP subnet parsing library with an octal-input vulnerability (CVE-2021-28918). · area: security
- [mongoose](https://www.npmjs.com/package/mongoose) — MongoDB ODM; 5.12 adds populate transform. · area: databases-orms
- [eslint-plugin-clean-regex](https://github.com/RunDevelopment/eslint-plugin-clean-regex) — ESLint rules for cleaner regexes. · area: build-tooling
- [faker](https://github.com/Marak/Faker.js) — Fake data generator; 5.5 released. · area: testing
- [husky](https://github.com/typicode/husky) — Git hooks; 6.0 back to MIT with no deps. · area: build-tooling
- [redis](https://github.com/NodeRedis/node-redis) — Node Redis client; 3.1.0 improves Redis 6 support. · area: databases-orms
- [prray](https://github.com/Bin-Huang/prray) — Promisified Array with async methods. · area: utilities
- [graphile-worker](https://github.com/graphile/worker) — Postgres-backed job queue; 0.10.0 released. · area: messaging-queues

## Worth learning next

- Fastify's schema-based validation and serialization, and how hooks compare to Express middleware.
- Input validation pitfalls for IP addresses and URLs that lead to SSRF.
- Postgres job queues with graphile-worker and LISTEN/NOTIFY.

## Source

- Issue on the web: https://nodeweekly.com/issues/382
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1788e6ae4e8e5098)
