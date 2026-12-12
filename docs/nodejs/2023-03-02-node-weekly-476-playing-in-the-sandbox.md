---
title: "Node Weekly #476: Playing in the sandbox"
source: "Node Weekly"
date: 2023-03-02
topic: nodejs
tags: [node-weekly, sandboxing, supply-chain-security, serverless, cold-start]
link: "https://nodeweekly.com/issues/476"
gmail_thread: "186a2c38014d4930"
---

## Summary

Sandboxing is the theme: Liran Tal explains why Node's `vm` module is no security boundary, and Andrew Healey describes how Val Town sandboxes user code with vm2 and a V8-isolate approach on Deno. The issue also covers zx 7.2 for shell scripting, the new Node.js Toolbox package directory, a flood of 15,000 phishing packages on npm, Strapi Cloud and experiments on serverless cold starts. Tools include Remult for full-stack TypeScript CRUD, BullMQ 3.9, an Express and MongoDB boilerplate and the MongoDB driver 5.1 with BigInt support.

## Key takeaways

- `node:vm` is not a sandbox for untrusted code (its own docs say so); use isolates or separate processes for real isolation.
- About 15,000 phishing packages hit npm around 20-21 February 2023, another reminder to vet new dependencies.
- Pinging serverless functions to keep them warm on Vercel and Netlify helped less than expected in Punit Sethi's tests.
- zx 7.2 adds `retry` and `spinner` helpers for Node-based shell scripts.
- MongoDB Node.js driver 5.1 converts between BigInt and BSON longs automatically.
- Remult uses TypeScript entities as the single definition for a CRUD API, typed client and ORM.

## Links

- [zx 7.2: A Tool for Writing Better Shell Scripts](https://github.com/google/zx) — Google's tool for writing shell scripts in Node gains retry and spinner helpers. (summary from the issue)
- [zx 7.2.0 release](https://github.com/google/zx/releases/tag/7.2.0) — Release notes for zx 7.2. (summary from the issue)
- [Node.js Toolbox: A New Way to Find Node.js Packages](https://nodejstoolbox.com/) — An early directory, modelled on Ruby Toolbox, that groups Node packages by category. (summary from the issue)
- [Node.js Toolbox: HTTP frameworks](https://nodejstoolbox.com/categories/http-frameworks) — Toolbox category listing HTTP frameworks. (summary from the issue)
- [Node.js Toolbox: browser testing](https://nodejstoolbox.com/categories/browser-testing) — Toolbox category listing browser testing tools. (summary from the issue)
- [Node.js Toolbox: query builders](https://nodejstoolbox.com/categories/query-builders) — Toolbox category listing SQL query builders. (summary from the issue)
- [Sandbox Security Concerns with Node's vm Module](https://snyk.io/blog/security-concerns-javascript-sandbox-node-js-vm-module/) — Liran Tal explains why `node:vm` is risky for sandboxing untrusted code. (summary from the issue)
- [node:vm docs](https://nodejs.org/api/vm.html) — Node's documentation for the vm module, which warns it is not a security mechanism. (summary from the issue)

### In brief

- [npm repository hit with 15,000 phishing packages](https://www.scmagazine.com/analysis/devops/npm-repository-15000-phishing-packages) — Report on a flood of phishing packages published to npm around 20-21 February. (summary from the issue)
- [Add pronouns to your GitHub profile](https://github.blog/changelog/2023-03-01-add-pronouns-to-your-github-profile/) — GitHub now lets users show pronouns on their profile. (summary from the issue)
- [Strapi Cloud is now available](https://strapi.io/blog/strapi-cloud-is-now-available) — The company behind the Node headless CMS launches a hosted cloud offering. (summary from the issue)
- [Experiments in Mitigating Serverless Cold Start Delays](https://punits.dev/blog/mitigating-serverless-cold-start-delays/) — Punit Sethi tests whether pinging functions reduces cold starts on Vercel and Netlify and finds less benefit than expected. (summary from the issue)
- [Sandboxing JavaScript Code](https://healeycodes.com/sandboxing-javascript-code) — Andrew Healey looks at how Val Town sandboxes user code with Node and vm2 and demonstrates a V8 sandbox approach using Deno. (summary from the issue)
- [Val Town](https://www.val.town/) — The service whose sandboxing approach the article discusses. (summary from the issue)
- [A Deep Dive into the Node.js Event Loop](https://www.youtube.com/watch?v=KKM_4-uQpow) — Tyler Hawkins' video explaining how the event loop phases work. (summary from the issue)

### Code and tools

- [Remult: A CRUD Framework for Full-Stack TypeScript](https://remult.dev/) — TypeScript entities drive a zero-boilerplate CRUD API, typed client and ORM, with tutorials for React, Angular, Vue and Next.js. (summary from the issue)
- [Remult getting started](https://github.com/remult/remult#getting-started) — The tutorials section of the Remult repo. (summary from the issue)
- [BullMQ 3.9](https://github.com/taskforcesh/bullmq) — Redis-based distributed queue for Node focused on stability and atomic operations. (summary from the issue)
- [A Boilerplate Express.js + MongoDB Node.js App](https://github.com/watscho/express-mongodb-rest-api-boilerplate) — An Express and MongoDB REST API starter with a lot of setup done. (summary from the issue)
- [Official MongoDB Node.js Driver 5.1](https://github.com/mongodb/node-mongodb-native/releases/tag/v5.1.0) — Adds BigInt support with automatic conversion to and from BSON longs. (summary from the issue)

## Packages and tools

- [zx](https://github.com/google/zx) — Write shell scripts in JavaScript; 7.2 adds retry and spinner. · area: cli-terminal
- [Chalk](https://github.com/chalk/chalk) — Terminal string styling, bundled with zx. · area: cli-terminal
- [Node.js Toolbox](https://nodejstoolbox.com/) — Categorised directory for discovering Node packages. · area: utilities
- [vm2](https://github.com/patriksimek/vm2) — Sandbox library for running untrusted code in Node, used by Val Town. · area: security
- [Strapi](https://github.com/strapi/strapi) — Node headless CMS, now with Strapi Cloud hosting. · area: web-frameworks
- [Remult](https://remult.dev/) — Full-stack TypeScript CRUD framework with typed client and ORM. · area: web-frameworks
- [BullMQ](https://github.com/taskforcesh/bullmq) — Redis-based distributed queue; 3.9 released. · area: messaging-queues
- [express-mongodb-rest-api-boilerplate](https://github.com/watscho/express-mongodb-rest-api-boilerplate) — Starter app for Express and MongoDB REST APIs. · area: web-frameworks
- [mongodb](https://github.com/mongodb/node-mongodb-native) — Official MongoDB driver; 5.1 adds BigInt support. · area: databases-orms
- [Eta](https://github.com/eta-dev/eta) — Embedded template engine for Node, Deno and browsers; 2.0.1 released. · area: web-frameworks
- [Restify](https://github.com/restify/node-restify) — Middleware-driven REST API framework; 11.1 released. · area: web-frameworks
- [csvToJson](https://github.com/iuccio/csvToJson) — Converts CSV files to JSON; 2.0 released. · area: utilities
- [mojo.js](https://github.com/mojolicious/mojo.js) — Real-time web framework for Node; 1.23 released. · area: web-frameworks
- [Slonik](https://github.com/gajus/slonik) — Type-safe Postgres client; 33.1 released. · area: databases-orms
- [pnpm](https://github.com/pnpm/pnpm) — Efficient package manager; 7.28 released. · area: build-tooling

## Worth learning next

- Isolation options for running untrusted code from Node: worker threads, isolated-vm, separate processes and containers.
- How Lambda and edge platforms handle cold starts, and what actually reduces them.

## Source

- Issue on the web: https://nodeweekly.com/issues/476
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/186a2c38014d4930)
