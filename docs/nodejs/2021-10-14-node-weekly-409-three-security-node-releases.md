---
title: "Node Weekly #409: Three new security related Node releases"
source: "Node Weekly"
date: 2021-10-14
topic: nodejs
tags: [node-weekly, security-releases, npm-audit, npm, orms]
link: "https://nodeweekly.com/issues/409"
gmail_thread: "17c7f661f1a151e4"
---

## Summary

npm audit now draws on the GitHub Advisory Database, and Node 16.11.1, 14.18.1 and 12.22.7 all fix the same two HTTP request smuggling bugs. npm 8.0 is a low-key release that mostly drops Node 10, AWS Lambda gains an ARM option, the Node Community Committee is retired, and the tools section covers Objection.js, Sequelize, Benny and jsdom 18.

## Key takeaways

- Node 16.11.1, 14.18.1 and 12.22.7 fix two HTTP request smuggling vulnerabilities; upgrade any server exposed behind proxies.
- npm audit results now come from the GitHub Advisory Database.
- npm 8.0 mainly drops Node 10 support and is otherwise a quiet release.
- AWS Lambda now runs functions on ARM-based Graviton2, with better price-performance claimed.
- The Node Community Committee's work moves to the Technical Steering Committee.
- Objection.js is an SQL-friendly ORM on Knex; Benny is a friendlier API over benchmark for sync and async code.

## Links

### Top stories

- [The GitHub Advisory Database Now Powers npm audit](https://github.blog/2021-10-07-github-advisory-database-now-powers-npm-audit/) — npm audit now checks dependencies against GitHub's advisory database. (summary from the issue)
- [October 2021 Security Releases](https://nodejs.org/en/blog/vulnerability/oct-2021-security-releases/) — Node 16.11.1, 14.18.1 and 12.22.7 fix the same two HTTP request smuggling bugs. (summary from the issue)
- [Node v16.11.1](https://nodejs.org/en/blog/release/v16.11.1/) — Release notes for the 16.x security update. (summary from the issue)
- [Node v14.18.1](https://nodejs.org/en/blog/release/v14.18.1/) — Release notes for the 14.x security update. (summary from the issue)
- [Node v12.22.7](https://nodejs.org/en/blog/release/v12.22.7/) — Release notes for the 12.x security update. (summary from the issue)
- [npm CLI upgraded to version 8](https://github.blog/changelog/2021-10-07-npm-cli-upgraded-to-version-8/) — npm 8 is a modest release that mainly drops Node 10 support. (summary from the issue)

### Quick bits

- [npm registry incident](https://status.npmjs.org/incidents/7pqfqvkwvb58) — Status page for a couple of hours of npm registry downtime. (summary from the issue)
- [AWS Lambda functions powered by Graviton2](https://aws.amazon.com/blogs/aws/aws-lambda-functions-powered-by-aws-graviton2-processor-run-your-functions-on-arm-and-get-up-to-34-better-price-performance/) — Lambda adds an ARM-based Graviton2 environment beside x86. (summary from the issue)

### Articles

- [Retiring the Node.js Community Committee](https://nodejs.org/en/blog/announcements/retiring-the-node-js-community-committee/) — The committee's initiatives move to the TSC because fewer people are involved. (summary from the issue)
- [Building a Static-First MadLib Generator with Portable Text and Netlify On-Demand Builder Functions](https://www.smashingmagazine.com/2021/10/static-first-madlib-generator-portable-text-netlify-builder-functions/) — Using on-demand builders to generate pages from user content. (summary from the issue)
- [Is Deno Still a Thing?](https://blog.bitsrc.io/is-deno-still-a-thing-a-look-at-the-status-of-the-node-killer-884d47981d09) — A quick status check on Deno for those who haven't followed it. (summary from the issue)
- [A Complete Guide to Buffers in Node.js](https://ruanmartinelli.com/posts/a-complete-guide-to-buffers) — Ruan Martinelli's guide to Node Buffers. (summary from the issue)

### Code and tools

- [Objection.js](https://vincit.github.io/objection.js/) — SQL-friendly ORM on Knex for SQLite, Postgres and MySQL that keeps full SQL power. (summary from the issue)
- [Objection.js GitHub repo](https://github.com/vincit/objection.js) — Source for Objection.js. (summary from the issue)
- [Benny 3.7.0](https://github.com/caderek/benny) — Benchmarking framework on top of benchmark with a nicer API for sync and async code. (summary from the issue)
- [Sequelize 6.7.0](https://github.com/sequelize/sequelize) — Promise-based ORM for Postgres, MySQL, MariaDB, SQLite and SQL Server. (summary from the issue)
- [Marble.js 4.0](https://github.com/marblejs/marble) — Functional reactive HTTP middleware framework on TypeScript and RxJS. (summary from the issue)
- [crypto-hash 2.0](https://github.com/sindresorhus/crypto-hash) — One hashing API that uses native crypto in Node and the browser. (summary from the issue)
- [jsdom 18.0](https://github.com/jsdom/jsdom) — Pure JavaScript implementation of web standards for Node. (summary from the issue)
- [Tedious 14.0](https://github.com/tediousjs/tedious) — TDS module for connecting to SQL Server. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 16.11.1, 14.18.1 and 12.22.7 fix HTTP request smuggling. · area: runtime
- [npm](https://www.npmjs.com/package/npm) — Package manager; 8.0 drops Node 10 and audit uses GitHub advisories. · area: build-tooling
- [AWS Lambda](https://aws.amazon.com/blogs/aws/aws-lambda-functions-powered-by-aws-graviton2-processor-run-your-functions-on-arm-and-get-up-to-34-better-price-performance/) — Serverless functions, now on Graviton2 ARM. · area: devops-infra
- [Deno](https://blog.bitsrc.io/is-deno-still-a-thing-a-look-at-the-status-of-the-node-killer-884d47981d09) — Alternative JavaScript runtime, status reviewed. · area: runtime
- [objection](https://github.com/vincit/objection.js) — SQL-friendly ORM on Knex. · area: databases-orms
- [benny](https://github.com/caderek/benny) — Benchmarking framework; 3.7.0. · area: testing
- [sequelize](https://github.com/sequelize/sequelize) — Multi-dialect ORM; 6.7.0. · area: databases-orms
- [@marblejs/core](https://github.com/marblejs/marble) — Reactive HTTP framework; 4.0. · area: web-frameworks
- [crypto-hash](https://github.com/sindresorhus/crypto-hash) — Native crypto hashing; 2.0. · area: security
- [jsdom](https://github.com/jsdom/jsdom) — Web standards in pure JS; 18.0. · area: testing
- [tedious](https://github.com/tediousjs/tedious) — SQL Server driver; 14.0. · area: databases-orms

## Worth learning next

- How HTTP request smuggling works between proxies and Node servers.
- Buffers, encodings and binary data handling in Node.
- Choosing between Knex-based Objection.js and Sequelize for SQL work.

## Source

- Issue on the web: https://nodeweekly.com/issues/409
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17c7f661f1a151e4)
