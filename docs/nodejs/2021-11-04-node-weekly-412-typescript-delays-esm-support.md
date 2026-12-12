---
title: "Node Weekly #412: TypeScript delays ES module support for Node"
source: "Node Weekly"
date: 2021-11-04
topic: nodejs
tags: [node-weekly, error-handling, typescript-esm, logging, cli-tools]
link: "https://nodeweekly.com/issues/412"
gmail_thread: "17cec44b729a5d72"
---

## Summary

A comprehensive guide to error handling in Node opens this issue, alongside news that TypeScript 4.5 deferred its new Node ESM module settings to a later release. Other pieces cover npm security auditing, error-message and logging design, file uploads to Express and bundling Express with esbuild, and tools include Heroku's oclif CLI framework and Prisma 3.4.0.

## Key takeaways

- Node errors arrive through several channels (thrown exceptions, rejected promises, callbacks, emitters), and each needs its own handling.
- TypeScript 4.5 reached RC without the new Node ESM module settings, which were pushed to a later release.
- Design error messages and a logging strategy together so logs are actionable.
- For uploads, send multipart/form-data with FormData from Node and parse it in Express with Multer.
- oclif, Heroku's CLI framework, is a mature base for multi-command CLIs.
- Prisma 3.4.0 adds PostgreSQL 14 support; p-map maps over promises with a concurrency limit, unlike Promise.all.

## Links

### Top stories

- [A Comprehensive Guide to Error Handling in Node](https://www.honeybadger.io/blog/errors-nodejs/) — Surveys how errors and exceptions arise in Node and how to handle each. (summary from the issue)
- [TypeScript Delays ESM Support for Node](https://www.infoworld.com/article/3637149/typescript-delays-esm-support-for-nodejs.html) — TypeScript 4.5 RC ships without the new Node module settings, deferred to a later version. (summary from the issue)
- [Read the source, Luke](https://twitter.com/matteocollina/status/1455581471859744770) — Matteo Collina encourages developers to read the source of the tools they rely on. (summary from the issue)

### Articles

- [How To Build an Amazon Product Scraper with Node](https://www.smashingmagazine.com/2021/10/building-amazon-product-scraper-nodejs/) — A scraping tutorial, noting that Amazon offers APIs for this too. (summary from the issue)
- [How Do You Audit the Security of Software That Uses npm Packages?](https://news.ycombinator.com/item?id=29078836) — Hacker News discussion on monitoring the security of npm-dependent software. (summary from the issue)
- [A Deep Dive Into Serverless UI with TypeScript](https://www.smashingmagazine.com/2021/11/deep-dive-into-serverless-ui-typescript/) — Explores the Serverless UI CLI for deploying Node serverless apps to AWS Lambda. (summary from the issue)
- [Serverless UI GitHub repo](https://github.com/JakePartusch/serverlessui) — Source for Serverless UI. (summary from the issue)
- [Designing Error Messages and a Logging Strategy in Node.js](https://blog.appsignal.com/2021/11/03/designing-error-messages-and-a-logging-strategy-in-nodejs.html) — Fernando Doglio on writing useful error messages and planning logs. (summary from the issue)
- [Building an Amazon S3 Object Difference Checker with AWS Lambda](https://aws.amazon.com/blogs/compute/building-a-difference-checker-with-amazon-s3-and-aws-lambda/) — A Lambda function that logs differences between versions of an S3 object. (summary from the issue)
- [How to Fix 'Unable to Load Node-API Library' with Cypress on macOS](https://spin.atomicobject.com/2021/11/01/fixing-unable-load-node-api-library/) — A fix for a hard-to-diagnose Cypress error on macOS. (summary from the issue)
- [How to Handle File Uploads from Node.js to Express](https://www.twilio.com/blog/handle-file-uploads-node-express) — Posting multipart/form-data from Node to Express with FormData and Multer. (summary from the issue)
- [Consuming Pino Logs with Red Hat OpenShift's Logging System](https://developers.redhat.com/articles/2021/10/28/consume-pino-logs-nodejs-applications) — How OpenShift's logging stack ingests Pino's JSON logs. (summary from the issue)
- [Bundling Your Express App with esbuild](https://devtails.medium.com/bundling-your-node-js-express-app-with-esbuild-5aecc36c5047) — A guide to bundling an Express app with esbuild. (summary from the issue)

### Code and tools

- [Oclif](https://oclif.io/) — Heroku's open CLI framework for Node, drawn from its own CLI work. (summary from the issue)
- [Oclif GitHub repo](https://github.com/oclif/oclif) — Source for oclif. (summary from the issue)
- [Prisma 3.4.0](https://github.com/prisma/prisma/releases/tag/3.4.0) — Adds PostgreSQL 14 support and orderBy on aggregate groups for MongoDB. (summary from the issue)
- [p-map 5.3](https://github.com/sindresorhus/p-map) — Map over promises with a concurrency limit and optional stop-on-error. (summary from the issue)
- [PDFKit](http://pdfkit.org/) — PDF generation for Node and the browser, with a live demo. (summary from the issue)
- [PDFKit GitHub repo](https://github.com/foliojs/pdfkit) — Source for PDFKit. (summary from the issue)
- [node-dev 7.1](https://github.com/fgnass/node-dev) — Restarts the process only when required files change. (summary from the issue)
- [node-dark-mode](https://github.com/sindresorhus/node-dark-mode) — Controls macOS Dark Mode from Node. (summary from the issue)

## Packages and tools

- [typescript](https://www.npmjs.com/package/typescript) — 4.5 RC defers Node ESM module settings. · area: build-tooling
- [undici](https://www.npmjs.com/package/undici) — HTTP client created by Matteo Collina. · area: http-networking
- [serverlessui](https://github.com/JakePartusch/serverlessui) — CLI to deploy serverless apps to AWS Lambda. · area: devops-infra
- [cypress](https://www.npmjs.com/package/cypress) — End-to-end testing tool. · area: testing
- [multer](https://www.npmjs.com/package/multer) — Multipart upload middleware for Express. · area: web-frameworks
- [form-data](https://www.npmjs.com/package/form-data) — Builds multipart bodies in Node. · area: http-networking
- [pino](https://www.npmjs.com/package/pino) — JSON logger. · area: observability
- [esbuild](https://www.npmjs.com/package/esbuild) — Fast bundler, used for Express apps. · area: build-tooling
- [oclif](https://github.com/oclif/oclif) — CLI framework from Heroku. · area: cli-terminal
- [prisma](https://github.com/prisma/prisma) — ORM and toolkit; 3.4.0 adds Postgres 14. · area: databases-orms
- [p-map](https://github.com/sindresorhus/p-map) — Concurrent promise mapping; 5.3. · area: utilities
- [pdfkit](https://github.com/foliojs/pdfkit) — PDF generation. · area: utilities
- [node-dev](https://github.com/fgnass/node-dev) — Auto-restart in development; 7.1. · area: cli-terminal
- [dark-mode](https://github.com/sindresorhus/node-dark-mode) — macOS Dark Mode control. · area: utilities

## Worth learning next

- A consistent error model: operational versus programmer errors, and central handlers.
- Bounded concurrency for batch work with p-map or a worker pool.

## Source

- Issue on the web: https://nodeweekly.com/issues/412
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17cec44b729a5d72)
