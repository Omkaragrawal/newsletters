---
title: "Node Weekly #352: npm v7 Series now in beta"
source: "Node Weekly"
date: 2020-08-20
topic: nodejs
tags: [node-weekly, npm, typescript, security, api-mocking]
link: "https://nodeweekly.com/issues/352"
gmail_thread: "1740ccd0bfb97d9f"
---

## Summary

npm 7 enters beta with breaking changes and a quick run of five betas in a week, and Airbnb open sources ts-migrate, its codemod-based tool for moving large codebases to TypeScript. The issue also notes a Chromium HTTP/2 bug that hit Node servers, then covers Node security practices, Puppeteer scraping and a Jamstack migration series, with tools like Mock Service Worker, Prisma 2.5 and the Pub/Sub client.

## Key takeaways

- Try npm 7 with `npm i -g npm@next-7`; expect rough edges and breaking changes during beta.
- ts-migrate uses codemods to convert JavaScript projects to compiling TypeScript quickly, leaving `any` and TODOs to clean up later.
- A Chrome HTTP/2 behaviour caused trouble for Node HTTP/2 servers and pushed a fix through the pipeline.
- npm 6.14.8 is a patch release with community fixes.
- Mock Service Worker intercepts requests via the Service Worker API in browsers (and at the request layer in Node) for API mocking.
- Prisma 2.5 continues the type-safe, generated query builder approach.

## Links

- [npm v7 Series Now in Beta](https://blog.npmjs.org/post/626173315965468672/npm-v7-series-beta-release-and-semver-major) — npm announces the v7 beta, how to install it and that breaking changes are expected. (summary from the issue)
- [ts-migrate: A Tool for Migrating to TypeScript at Scale](https://medium.com/airbnb-engineering/ts-migrate-a-tool-for-migrating-to-typescript-at-scale-cd23bfeb5cc) — Airbnb explains how codemods sped up its JavaScript-to-TypeScript migration. (summary from the issue)
- [ts-migrate repo](https://github.com/airbnb/ts-migrate) — Source for Airbnb's migration tool. (summary from the issue)
- [Node.js Project Prodded to Patch Chromium XHR Bug After Developer Refuses to Let Flaw Stand](https://www.theregister.com/2020/08/18/nodejs_chromium_patch/) — The Register on a Chrome HTTP/2 handling quirk that broke Node HTTP/2 servers and the fix in progress. (summary from the issue)
- [npm 6.14.8 Released](https://blog.npmjs.org/post/626732790304686080/release-6148) — v6 patch with community fixes and dependency updates. (summary from the issue)

### Tutorials

- [Some Security Best Practices for Node](https://blog.appsignal.com/2020/08/12/security-best-practices-for-nodejs.html) — Overview of common web app vulnerabilities in Node and fixes, from injection and HSTS to XML entities and XSS. (summary from the issue)
- [Learn How to Create a Stock Trading Bot](https://www.youtube.com/watch?v=BvzTHRX-AT4) — 25-minute screencast on automating trades from Node, with a warning about losing real money. (summary from the issue)
- [How To Scrape a Website Using Node & Puppeteer](https://www.digitalocean.com/community/tutorials/how-to-scrape-a-website-using-node-js-and-puppeteer) — Building a scraper with Puppeteer, with a reminder to scrape ethically. (summary from the issue)
- [Migrating from Node and Express to the Jamstack, Part 1](https://www.raymondcamden.com/2020/08/06/migrating-from-node-and-express-to-the-jamstack-part-1) — Raymond Camden starts converting a server-rendered Express app to Jamstack. (summary from the issue)
- [Migrating from Node and Express to the Jamstack, Part 2](https://www.raymondcamden.com/2020/08/15/migrating-from-node-and-express-to-the-jamstack-part-2) — The series continues, moving features to serverless functions. (summary from the issue)
- [Migrating from Node and Express to the Jamstack, Part 3](https://www.raymondcamden.com/2020/08/16/migrating-from-node-and-express-to-the-jamstack-part-3) — Final part, leaning on third-party services. (summary from the issue)
- [An Overview of Higher Order Functions in JavaScript](https://www.youtube.com/watch?v=uwupKYlCId4) — Ten-minute screencast on higher-order functions. (summary from the issue)
- [Writing a Game Boy Assembler in Node.js](https://medium.com/dailyjs/writing-a-game-boy-assembler-in-node-js-4063162fd931) — Basics of writing an assembler and disassembler for the Game Boy. (summary from the issue)

### Tools, Resources and Libraries

- [Mock Service Worker](https://mswjs.io/) — API mocking library that intercepts requests, with Express-like route handlers. (summary from the issue)
- [BootBot](https://github.com/Charca/bootbot) — Modular framework for Facebook Messenger bots. (summary from the issue)
- [watchr](https://github.com/bevry/watchr) — File system watcher with detailed, accurate events including nested directories. (summary from the issue)
- [Prisma 2.5](https://github.com/prisma/prisma/releases/tag/2.5.0) — Release of the type-safe database toolkit with experimental modelling and GUI tools. (summary from the issue)
- [Node.js Client for Google Cloud Pub/Sub](https://github.com/googleapis/nodejs-pubsub) — Client for Google's managed real-time messaging service. (summary from the issue)
- [elixir-nodejs](https://github.com/revelrylabs/elixir-nodejs) — Elixir API for calling Node.js functions. (summary from the issue)
- [Alibaba Midway Serverless v1.0](https://medium.com/@uplifted_latte_kangaroo_248/alibaba-midway-serverless-v1-0-lets-building-serverless-cloud-ecosystem-with-node-js-8bfa943c4fb7) — Announcement of Midway's serverless framework for Node, supporting Alibaba Cloud and Tencent Cloud. (summary from the issue)

## Packages and tools

- [npm](https://www.npmjs.com/package/npm) — Package manager; v7 in beta, 6.14.8 patch released. · area: build-tooling
- [ts-migrate](https://github.com/airbnb/ts-migrate) — Codemod-based TypeScript migration tool. · area: build-tooling
- [puppeteer](https://www.npmjs.com/package/puppeteer) — Headless Chrome library used for scraping. · area: testing
- [msw](https://github.com/mswjs/msw) — Mock Service Worker API mocking. · area: testing
- [bootbot](https://github.com/Charca/bootbot) — Messenger bot framework. · area: utilities
- [watchr](https://github.com/bevry/watchr) — File system watching. · area: utilities
- [prisma](https://github.com/prisma/prisma) — Type-safe database toolkit; 2.5 released. · area: databases-orms
- [@google-cloud/pubsub](https://github.com/googleapis/nodejs-pubsub) — Google Cloud Pub/Sub client. · area: messaging-queues
- [elixir-nodejs](https://github.com/revelrylabs/elixir-nodejs) — Call Node functions from Elixir. · area: utilities
- [midway](https://github.com/midwayjs/midway) — Node serverless framework; v1.0 released. · area: devops-infra

## Worth learning next

- npm 7 changes: workspaces and automatic peer dependency installs.
- Incremental TypeScript migration strategies for large codebases.

## Source

- Issue on the web: https://nodeweekly.com/issues/352
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1740ccd0bfb97d9f)
