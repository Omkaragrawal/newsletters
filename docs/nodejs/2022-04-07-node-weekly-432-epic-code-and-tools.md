---
title: "Node Weekly #432: The one with the epic code and tools section"
source: "Node Weekly"
date: 2022-04-07
topic: nodejs
tags: [node-weekly, testing, nodejs-releases, orms, serverless]
link: "https://nodeweekly.com/issues/432"
gmail_thread: "18003ec8742f3f3e"
---

## Summary

Yoni Goldberg's JavaScript and Node testing best practices guide got a 2022 update with fifty practices, and Node 12.22.12 shipped as the final release before Node 12's end of life on April 30. Quick bytes previewed Node 18's built-in test runner and Lambda function URLs, and a long tools section covered ioredis 5, KafkaJS, Knex-style clients, pkg and Fastify.

## Key takeaways

- Node 12 reaches end of life on April 30, 2022; 12.22.12 is its last release, so move services to Node 14 or 16.
- Node 18 nightlies include a built-in test runner (node:test).
- AWS Lambda function URLs give a function its own HTTPS endpoint without API Gateway.
- Use localeCompare or Intl.Collator for locale-aware string sorting instead of the default sort.
- ioredis 5 is a major release with an upgrade guide from v4; MongoDB driver 4.5.0 adds a comment option to trace operations in logs.
- EdgeDB's benchmark argues that JavaScript and Python ORMs are slow and getting slower.

## Links

- [JavaScript and Node Testing Best Practices: 2022 Edition](https://github.com/goldbergyoni/javascript-testing-best-practices#readme) — Fifty testing practices for backend and frontend with examples, updated for 2022 and translated into seven languages. (summary from the issue)
- [Locale Aware Sorting in JavaScript](https://elijahmanor.com/byte/js-locale-sort) — Using localeCompare and Intl.Collator to sort strings correctly for a locale, in browsers and Node. (summary from the issue)
- [Node v12.22.12 (LTS) Released: It's the Final Node 12](https://nodejs.org/en/blog/release/v12.22.12/) — The last Node 12 release ahead of end of life on April 30. (summary from the issue)

### Quick bytes

- [Node 18 test runner nightly docs](https://nodejs.org/download/nightly/v18.0.0-nightly20220403561885152e/docs/api/test.html) — Early documentation for the built-in test runner coming in Node 18. (summary from the issue)
- [Node testing comes to core](https://fusebit.io/blog/node-testing-comes-to-core/) — Explains the new core testing module and how to use it. (summary from the issue)
- [Announcing AWS Lambda Function URLs](https://aws.amazon.com/blogs/aws/announcing-aws-lambda-function-urls-built-in-https-endpoints-for-single-function-microservices/) — Lambda now offers built-in HTTPS endpoints for single functions, skipping API Gateway. (summary from the issue)
- [Build Talking Apps for Alexa](https://pragprog.com/titles/cwalexa/build-talking-apps-for-alexa/) — Pragmatic Bookshelf book on building Alexa skills with Node. (summary from the issue)
- [Why ORMs are slow (and getting slower)](https://www.edgedb.com/blog/why-orms-are-slow-and-getting-slower) — EdgeDB benchmarks JS and Python ORMs with IMDBench and argues they are slow and worsening. (summary from the issue)

### Articles

- [Basic Principles of Object-Oriented Programming in TypeScript](https://blog.appsignal.com/2022/04/06/principles-of-object-oriented-programming-in-typescript.html) — Introduces encapsulation, inheritance and polymorphism in TypeScript. (summary from the issue)
- [Using Google Cloud Run's 'Always-On' CPU Allocation for Background Work](https://cloud.google.com/blog/topics/developers-practitioners/use-cloud-run-always-cpu-allocation-background-work) — Running Node background jobs on Cloud Run with always-allocated CPU. (summary from the issue)

### Code & Tools

- [JSZip 3.9](https://stuk.github.io/jszip/) — Library to create, read and edit zip archives, with a live demo. (summary from the issue)
- [JSZip on GitHub](https://github.com/Stuk/jszip) — Source repository for JSZip. (summary from the issue)
- [ssh2-sftp-client 8.0](https://github.com/theophilusx/ssh2-sftp-client) — SFTP client for listing, uploading and downloading files; this release has breaking changes. (summary from the issue)
- [ioredis 5](https://github.com/luin/ioredis) — Performance-focused Redis client with clustering, pipelining and Lua scripting; upgrading from v4 needs a guide. (summary from the issue)
- [ini 3.0](https://github.com/npm/ini) — Parser and serializer for INI configuration files. (summary from the issue)
- [Instauto 9.0](https://github.com/mifi/instauto) — Puppeteer-based Instagram automation library. (summary from the issue)
- [cron-parser 4.3](https://github.com/harrisiirak/cron-parser) — Parses cron expressions for recurring schedules. (summary from the issue)
- [Nightwatch.js 2.1](https://nightwatchjs.org/) — End-to-end browser testing from Node using the W3C WebDriver API. (summary from the issue)
- [Nightwatch on GitHub](https://github.com/nightwatchjs/nightwatch) — Source repository for Nightwatch. (summary from the issue)
- [MongoDB Node.js Driver v4.5.0](https://github.com/mongodb/node-mongodb-native) — Adds a comment argument to operations to help trace activity in MongoDB logs. (summary from the issue)
- [AutoMapper 8.1](https://automapperts.netlify.app/) — Object-to-object mapper for TypeScript. (summary from the issue)
- [AutoMapper on GitHub](https://github.com/nartc/mapper) — Source repository for AutoMapper TS. (summary from the issue)
- [Kafka.js 1.16.0](https://github.com/tulios/kafkajs) — Production-ready Apache Kafka client supporting Kafka 0.10 and later. (summary from the issue)
- [node-mssql 8.1](https://github.com/tediousjs/node-mssql) — Cross-platform SQL Server client with pure JS and native drivers. (summary from the issue)
- [isBinaryFile](https://github.com/gjtorikian/isBinaryFile) — Detects whether a file is binary or text. (summary from the issue)
- [pkg 5.6.0](https://github.com/vercel/pkg) — Packages a Node project into a standalone executable. (summary from the issue)
- [Fastify 3.28.0](https://github.com/fastify/fastify) — Fast, low-overhead Node web framework. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 12.22.12 is the final Node 12 and Node 18 brings a test runner. · area: runtime
- [AWS Lambda function URLs](https://aws.amazon.com/blogs/aws/announcing-aws-lambda-function-urls-built-in-https-endpoints-for-single-function-microservices/) — Built-in HTTPS endpoints for Lambda functions. · area: devops-infra
- [jszip](https://github.com/Stuk/jszip) — Zip archive library; 3.9 released. · area: utilities
- [ssh2-sftp-client](https://github.com/theophilusx/ssh2-sftp-client) — SFTP client; 8.0 has breaking changes. · area: http-networking
- [ioredis](https://github.com/luin/ioredis) — Redis client; 5.0 is a new major. · area: databases-orms
- [ini](https://github.com/npm/ini) — INI parser and serializer; 3.0 released. · area: utilities
- [instauto](https://github.com/mifi/instauto) — Instagram automation; 9.0 released. · area: utilities
- [cron-parser](https://github.com/harrisiirak/cron-parser) — Cron expression parser; 4.3 released. · area: utilities
- [nightwatch](https://github.com/nightwatchjs/nightwatch) — End-to-end testing framework; 2.1 released. · area: testing
- [mongodb](https://github.com/mongodb/node-mongodb-native) — Official MongoDB driver; 4.5.0 adds operation comments. · area: databases-orms
- [@automapper/core](https://github.com/nartc/mapper) — Object mapper for TypeScript; 8.1 released. · area: utilities
- [kafkajs](https://github.com/tulios/kafkajs) — Apache Kafka client; 1.16.0 released. · area: messaging-queues
- [mssql](https://github.com/tediousjs/node-mssql) — SQL Server client; 8.1 released. · area: databases-orms
- [isbinaryfile](https://github.com/gjtorikian/isBinaryFile) — Binary vs text file detection. · area: utilities
- [pkg](https://github.com/vercel/pkg) — Single-executable packager; 5.6.0 released. · area: build-tooling
- [fastify](https://github.com/fastify/fastify) — Web framework; 3.28.0 released. · area: web-frameworks

## Worth learning next

- Planning Node major upgrades around the LTS end-of-life calendar.
- Writing tests with the node:test runner vs Jest or Mocha.
- Kafka consumer groups and error handling with KafkaJS.

## Source

- Issue on the web: https://nodeweekly.com/issues/432
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/18003ec8742f3f3e)
