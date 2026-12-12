---
title: "Node Weekly #367: Modern alternatives to Express.js"
source: "Node Weekly"
date: 2020-12-03
topic: nodejs
tags: [node-weekly, web-frameworks, serverless, npm, supply-chain-security]
link: "https://nodeweekly.com/issues/367"
gmail_thread: "17629b79d534cdbd"
---

## Summary

AWS Lambda now runs container images and bills per millisecond, and the issue rounds up rising Express alternatives: tinyhttp 1.0, Foal TS and pure-http, while noting Express is still fine. It praises npm 7's workspaces and peer dependency handling, reports malicious npm packages that installed a remote access trojan, and covers Fargate deploys and git aliases from shell history. Tools include csv-parser 3.0, DuckDB's new Node API, pg-mem and serverless-pg.

## Key takeaways

- Lambda accepts container images (shown with a Node example) and bills in 1 ms increments with a 1 ms minimum.
- Express alternatives: tinyhttp 1.0 (TypeScript, modern features), Foal TS (batteries included: auth, CLI, scheduling), pure-http (zero-dependency, Express-like).
- The npm packages jdb.js and db-json.js installed the njRAT trojan; vet new dependencies and lockfile changes.
- DuckDB, an embeddable analytics SQL database, gained a Node.js API.
- pg-mem emulates Postgres in memory for tests but is not exact; serverless-pg manages Postgres connections at serverless scale without RDS Proxy.

## Links

- [AWS Lambda Adds Container Image Support](https://aws.amazon.com/blogs/aws/new-for-aws-lambda-container-image-support/) — AWS announces container images for Lambda, demonstrated with Node. (summary from the issue)
- [csv-parser 3.0](https://github.com/mafintosh/csv-parser) — Streaming CSV-to-JSON parser aiming to be the fastest. (summary from the issue)
- [npm 7: This Is What I Call An Update!](https://blog.bitsrc.io/npm-7-this-is-what-i-call-an-update-de17a34ab787) — Praise for npm 7's workspaces and peer dependency management. (summary from the issue)

### Rising alternatives to Express

- [Tinyhttp 1.0](https://thecarrots.io/blog/tinyhttp-1.0-replacement-of-express) — A minimal, TypeScript-based Express replacement using modern language features. (summary from the issue)
- [Foal TS](https://foalts.org/) — TypeScript web framework with auth, a CLI and job scheduling, past 1,000 GitHub stars. (summary from the issue)
- [pure-http](https://github.com/htdangkhoa/pure-http) — Dependency-free, Express-like framework claimed to be faster. (summary from the issue)
- [Express.js](https://expressjs.com/) — The issue's reminder that Express remains a fine choice. (summary from the issue)

### Tutorials and Stories

- [Measuring Web Page Performance with Puppeteer or Playwright](https://theheadless.dev/posts/basics-performance/) — Using web performance APIs with headless browsers to measure pages automatically. (summary from the issue)
- [Mining Your CLI History for Good git Aliases](https://httptoolkit.tech/blog/find-best-git-aliases/) — Tim Perry uses shell history to find the git aliases worth adding. (summary from the issue)
- [How to Deploy a Node App to AWS Fargate with Auto-Scaling](https://matthewkindzerske.com/2020/11/19/node-js-web-app-deployed-to-aws-fargate-w-auto-scaling/) — Running a Node web app on Fargate with auto-scaling. (summary from the issue)
- [How to Understand the reduce Function in Five Examples](http://thecodebarbarian.com/javascript-reduce-in-5-examples.html) — Summing, searching and chaining with `reduce`. (summary from the issue)
- [Malicious npm Packages Caught Installing Remote Access Trojans](https://www.zdnet.com/article/malicious-npm-packages-caught-installing-remote-access-trojans/) — ZDNet on jdb.js and db-json.js installing njRAT. (summary from the issue)
- [What You Need To Know About npm Workspaces](https://hyperfoo.io/posts/npm-7-workspaces-1) — Overview of workspaces in npm 7. (summary from the issue)

### Code and Tools

- [DuckDB Gets a Node.js API](https://github.com/cwida/duckdb/pull/1112) — The PR adding a Node API to the embeddable analytics database. (summary from the issue)
- [auth.js 3.0](https://github.com/octokit/auth.js) — GitHub's official authentication library supporting four strategies. (summary from the issue)
- [pg-mem](https://github.com/oguimbal/pg-mem) — Experimental in-memory Postgres for tests with its own SQL parser. (summary from the issue)
- [Serverless-Postgres](https://github.com/MatteoGioioso/serverless-pg) — Connection management for node-pg based libraries at serverless scale. (summary from the issue)
- [npm v7.0.15 Released](https://blog.npmjs.org/post/635957977230213120/release-v7015) — A very minor npm release. (summary from the issue)
- [easy-soap-request](https://github.com/circa10a/easy-soap-request) — Small library to simplify SOAP requests. (summary from the issue)
- [Couchnode 3.1.0](https://github.com/couchbase/couchnode) — The official Couchbase Node.js client. (summary from the issue)

### Elsewhere

- [StatusCode Weekly, Issue 295](https://weekly.statuscode.com/issues/295) — The companion newsletter covering AWS re:Invent news, Advent of Code and a Homebrew release. (summary from the issue)

## Packages and tools

- [AWS Lambda](https://aws.amazon.com/blogs/aws/new-for-aws-lambda-container-image-support/) — Serverless compute; now accepts container images and 1 ms billing. · area: devops-infra
- [csv-parser](https://github.com/mafintosh/csv-parser) — Streaming CSV parser; 3.0 released. · area: utilities
- [neat-csv](https://www.npmjs.com/package/neat-csv) — Promise wrapper around csv-parser. · area: utilities
- [npm](https://www.npmjs.com/package/npm) — Package manager; 7.0.15. · area: build-tooling
- [tinyhttp](https://thecarrots.io/blog/tinyhttp-1.0-replacement-of-express) — Express alternative; 1.0 released. · area: web-frameworks
- [Foal TS](https://foalts.org/) — TypeScript web framework. · area: web-frameworks
- [pure-http](https://github.com/htdangkhoa/pure-http) — Lightweight Express-like framework. · area: web-frameworks
- [express](https://expressjs.com/) — The baseline web framework. · area: web-frameworks
- [playwright](https://www.npmjs.com/package/playwright) — Browser automation for performance measurement. · area: testing
- [duckdb](https://github.com/cwida/duckdb/pull/1112) — Embeddable analytics database with a new Node API. · area: databases-orms
- [@octokit/auth](https://github.com/octokit/auth.js) — GitHub API auth; 3.0 released. · area: security
- [pg-mem](https://github.com/oguimbal/pg-mem) — In-memory Postgres for tests. · area: testing
- [serverless-postgres](https://github.com/MatteoGioioso/serverless-pg) — Serverless Postgres connection management. · area: databases-orms
- [easy-soap-request](https://github.com/circa10a/easy-soap-request) — SOAP request helper. · area: http-networking
- [couchbase](https://github.com/couchbase/couchnode) — Couchbase client; 3.1.0. · area: databases-orms

## Worth learning next

- Packaging Node Lambdas as container images versus zip bundles.
- Handling Postgres connection limits from serverless functions.
- Detecting malicious packages with install-script audits and lockfile linting.

## Source

- Issue on the web: https://nodeweekly.com/issues/367
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17629b79d534cdbd)
