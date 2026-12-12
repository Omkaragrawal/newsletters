---
title: "Node Weekly #472: SQL in your JavaScript"
source: "Node Weekly"
date: 2023-02-02
topic: nodejs
tags: [node-weekly, sql, fastify, typescript, mongodb]
link: "https://nodeweekly.com/issues/472"
gmail_thread: "18612ff90c95cca2"
---

## Summary

AlaSQL.js 3.0, a SQL database that runs in Node and the browser and can query plain JavaScript objects, leads this issue, followed by Lokalise's open-sourced Fastify-based template for enterprise Node services and a look at running TypeScript in Node through SWC. In brief, Netlify acquired Gatsby, and there are pieces on GraphQL's type system, AdminJS and `npm audit`. The tools section brings TestCafe 2.3, pg-promise 11.2, Eta 2.0 and the MongoDB Node driver 5.0, which drops callbacks.

## Key takeaways

- AlaSQL.js 3.0 runs SQL in Node and browsers and can query arrays of JavaScript objects directly.
- Lokalise's node-service-template packages its conventions for production Node services on Fastify, a useful reference layout.
- Compiling TypeScript with SWC at load time gives near-zero compile cost for running TS in Node.
- MongoDB Node.js Driver 5.0 removes callback APIs in favour of promises; a legacy package restores callbacks during migration.
- `npm audit` can be used in several ways (CI gating, fix modes, severity filters) to catch vulnerable dependencies.
- Releases: Eta 2.0 (security-focused), TestCafe 2.3 with `create-testcafe` and experimental ESM, Nest 9.3, Mercurius 12 and Electron 22.2 on Chromium 108.

## Links

- [AlaSQL.js 3.0: Isomorphic JavaScript SQL Database](https://github.com/alasql/alasql) — A SQL database for Node and browsers that can also run queries over JavaScript objects. (summary from the issue)
- [On Building Enterprise-Grade Node Apps](https://www.codeflashbacks.com/announcing-the-enterprise-node-js-service-template/) — Introduces node-service-template, an open source Fastify-based template for production Node services. (summary from the issue)
- [node-service-template repo](https://github.com/lokalise/node-service-template) — Source for the Lokalise service template. (summary from the issue)
- [How Node & SWC Can Make a Lightning Fast TypeScript Runtime](https://featurist.co.uk/blog/running-typescript-in-node-with-near-zero-compilation-cost/) — Artem Avetisyan shows how to run TypeScript in Node using SWC with almost no compilation overhead. (summary from the issue)

### In brief

- [Netlify has acquired Gatsby](https://www.gatsbyjs.com/blog/gatsby-is-joining-netlify/) — The Gatsby team announces it is joining the hosting platform Netlify. (summary from the issue)
- [7 interesting free APIs for Node.js projects](https://maximorlov.com/awesome-apis-for-nodejs-projects/) — Maxim Orlov lists free APIs worth integrating into Node side projects. (summary from the issue)
- [Hacker News: many PHP projects are moving to Node](https://news.ycombinator.com/item?id=34536041) — A Hacker News discussion of the claim that many PHP projects are switching to Node. (summary from the issue)

### Articles

- [Understanding the GraphQL Type System](https://www.taniarascia.com/graphql-type-system/) — Tania Rascia's readable explanation of how GraphQL schemas and types fit together. (summary from the issue)
- [Building a Blog with Next.js, AdminJS, and React](https://medium.com/adminjs/building-a-blog-with-next-js-adminjs-and-react-a-simple-step-by-step-guide-8838f4e594a6) — A step-by-step guide to a blog backed by the AdminJS admin panel for Node. (summary from the issue)
- [Five Ways to Use npm audit to Protect Your Code](https://www.jit.io/blog/npm-audit-to-protect-your-code) — Avichay Attlan covers five practical uses of `npm audit` for dependency security. (summary from the issue)
- [Generate Art with DALL·E 2 and Twilio Serverless via SMS](https://www.twilio.com/blog/generate-art-with-dall-e-2-and-serverless-sms) — Lizzie Siegle builds an SMS app that returns DALL·E 2 images using Twilio serverless functions. (summary from the issue)

### Code and tools

- [TestCafe 2.3 release](https://github.com/DevExpress/testcafe/releases/tag/v2.3.0) — The end-to-end testing tool adds a `create-testcafe` project generator and experimental ESM support. (summary from the issue)
- [pg-promise 11.2](https://github.com/vitaly-t/pg-promise) — A Postgres library that grew from promisified node-postgres into connections, transactions and query generation. (summary from the issue)
- [Eta 2.0](https://eta.js.org/) — A lighter, faster EJS-like template engine for Node, Deno and browsers; 2.0 focuses on security. (summary from the issue)
- [Eta 2.0.0 release](https://github.com/eta-dev/eta/releases/tag/v2.0.0) — Release notes for Eta 2.0. (summary from the issue)
- [MongoDB Node.js Driver 5.0 release](https://github.com/mongodb/node-mongodb-native/releases/tag/v5.0.0) — The official driver drops callback support and goes promise-only. (summary from the issue)
- [nodejs-mongodb-legacy](https://github.com/mongodb-js/nodejs-mongodb-legacy) — A wrapper that restores callback APIs to help migrate to driver 5. (summary from the issue)
- [Electron 22.2 release](https://github.com/electron/electron/releases/tag/v22.2.0) — Electron update moving to Chromium 108. (summary from the issue)
- [Mercurius 12.0 release](https://github.com/mercurius-js/mercurius/releases/tag/v12.0.0) — Major release of the Fastify-based GraphQL server and gateway. (summary from the issue)

### Extra, extra

- [Newswall](https://github.com/pathikrit/newswall) — Pathikrit Bhowmick's project that rotates newspaper front pages on a large e-ink display. (summary from the issue)

## Packages and tools

- [AlaSQL](https://github.com/alasql/alasql) — In-memory SQL database for Node and browsers that queries JS objects; 3.0 released. · area: databases-orms
- [node-service-template](https://github.com/lokalise/node-service-template) — Fastify-based template for enterprise Node services. · area: web-frameworks
- [Fastify](https://www.fastify.io/) — Web framework the service template is built on. · area: web-frameworks
- [@swc/core](https://www.npmjs.com/package/@swc/core) — Rust-based JS/TS compiler used to run TypeScript in Node quickly. · area: build-tooling
- [Gatsby](https://www.npmjs.com/package/gatsby) — React-based site framework, now part of Netlify. · area: frontend-ui
- [AdminJS](https://www.npmjs.com/package/adminjs) — Auto-generated admin panel for Node apps. · area: web-frameworks
- [TestCafe](https://testcafe.io/) — Node-based end-to-end web testing; 2.3 adds create-testcafe and experimental ESM. · area: testing
- [pg-promise](https://github.com/vitaly-t/pg-promise) — Promise-based Postgres interface; 11.2 released. · area: databases-orms
- [node-postgres](https://github.com/brianc/node-postgres) — The pg driver that pg-promise builds on. · area: databases-orms
- [Eta](https://github.com/eta-dev/eta) — Embedded JS template engine for Node, Deno and browsers; 2.0 is security-focused. · area: web-frameworks
- [mongodb](https://github.com/mongodb/node-mongodb-native) — Official MongoDB driver; 5.0 removes callbacks. · area: databases-orms
- [mongodb-legacy](https://github.com/mongodb-js/nodejs-mongodb-legacy) — Restores callback APIs on top of driver 5. · area: databases-orms
- [Electron](https://github.com/electron/electron) — Cross-platform desktop app framework; 22.2 moves to Chromium 108. · area: frontend-ui
- [node-mysql2](https://github.com/sidorares/node-mysql2) — Performance-focused MySQL driver; 3.1 released. · area: databases-orms
- [Nest](https://github.com/nestjs/nest) — Node application framework; 9.3 released. · area: web-frameworks
- [Mercurius](https://github.com/mercurius-js/mercurius) — GraphQL server and gateway for Fastify; 12.0 released. · area: web-frameworks
- [slugify](https://github.com/sindresorhus/slugify) — Slugifies strings for URLs, filenames and IDs; 2.2 released. · area: utilities
- [node-resque](https://github.com/actionhero/node-resque) — Redis-backed delayed and background jobs; 9.3 released. · area: messaging-queues

## Worth learning next

- Structuring a production Fastify service: plugins, config, health checks and testing, using node-service-template as a reference.
- Migrating callback-based MongoDB code to the promise-only driver.

## Source

- Issue on the web: https://nodeweekly.com/issues/472
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/18612ff90c95cca2)
