---
title: "Node Weekly #549: Principles for doing Node right at scale"
source: "Node Weekly"
date: 2024-09-24
topic: nodejs
tags: [node-weekly, best-practices, express, fastify, deno, typescript]
link: "https://nodeweekly.com/issues/549"
gmail_thread: "192247f9375e12b7"
---

## Summary

Platformatic and others published the Nine Node Pillars, a checklist of principles for running Node well in large organisations, and Node v22.9.0 adds an API for the current stack trace while disabling V8's Maglev JIT over reliability problems. Express 5.0 gets deeper write-ups, Fastify v5 is officially out with a migration guide, Bun can now compile and run C from JavaScript, and Deno 2.0 reached release candidate. Articles cover Node addons, Deezer's heap issues upgrading to Node 20 on Kubernetes, Testcontainers and a Cypress-to-Playwright switch; tools include ts-blank-space, ts-remove-unused, libpg-query-node and Piscina.

## Key takeaways

- The Nine Node Pillars give enterprise teams a checklist to find gaps in their Node practices.
- Node 22.9.0 disables V8's Maglev compiler because of upstream reliability issues, and Node 22 LTS will stay on V8 12.4.
- Express 5 is mostly incremental with a few breaking changes; Fastify v5 ships with a full migration guide.
- Deezer hit unexpected heap problems after upgrading to Node 20 on Kubernetes, a reminder to check memory limits on upgrades.
- ts-blank-space strips TypeScript types by replacing them with whitespace, about 5.6x faster than `tsc` and with no source maps needed.
- Deno 2.0 RC removes `window`, adds Node's `process`, and improves npm, CommonJS and Node API support.

## Links

- [The Nine Node Pillars: Principles for Doing Node Right in the Enterprise](https://www.platformatichq.com/node-principles) — A checklist of principles for finding gaps in Node practices at scale. (summary from the issue)
- [Node v22.9.0 (Current) Released](https://nodejs.org/en/blog/release/v22.9.0) — Adds an API to get the current stack trace and disables V8's Maglev JIT; Node 22 LTS stays on V8 12.4. (summary from the issue)
- [Maglev](https://v8.dev/blog/maglev) — V8's blog post on its mid-tier optimizing compiler. (summary from the issue)
- [What's New in Express.js 5.0](https://www.trevorlasn.com/blog/whats-new-in-express-5) — Trevor Lasn walks through Express 5's features and the few breaking changes behind the major bump. (summary from the issue)
- [Express v5 is Here](https://www.youtube.com/watch?v=kY1EHa0dCss) — Coding Garden's live video walkthrough of Express 5. (summary from the issue)

### In brief

- [Fastify's growth and success](https://openjsf.org/blog/fastifys-growth-and-success) — OpenJS Foundation post marking the official Fastify v5 release. (summary from the issue)
- [Fastify v5 migration guide](https://fastify.dev/docs/v5.0.x/Guides/Migration-Guide-V5/) — The complete guide to upgrading to Fastify 5. (summary from the issue)
- [NodeConf EU 2024](https://ti.to/nearform/nodeconf-eu-24) — NodeConf EU returns to Ireland on November 3 to 6. (summary from the issue)

### Articles

- [Now You Can Compile and Run C in JavaScript](https://bun.sh/blog/compile-and-run-c-in-js) — Bun 1.1.28 adds experimental support for compiling C and calling its functions from JavaScript. (summary from the issue)
- [Bun v1.1.28](https://bun.sh/blog/bun-v1.1.28) — The Bun release notes. (summary from the issue)
- [A Comprehensive Guide to Node.js Addons](https://mertcan.vercel.app/comprehensive-guide-to-nodejs-addons) — Mert Can Altin on writing C/C++ addons for Node. (summary from the issue)
- [Node 20 Upgrade: A Journey Through Unexpected Heap Issues with Kubernetes](https://deezer.io/node-js-20-upgrade-a-journey-through-unexpected-heap-issues-with-kubernetes-27ae3d325646) — Deezer's account of heap problems after moving to Node 20 on Kubernetes. (summary from the issue)
- [Getting Started with Testcontainers for Node.js](https://collabnix.com/getting-started-with-testcontainers-for-node-js/) — Introduction to running real dependencies in containers for Node tests. (summary from the issue)
- [Why We Switched from Cypress to Playwright](https://www.bigbinary.com/blog/why-we-switched-from-cypress-to-playwright) — BigBinary explains its move to Playwright. (summary from the issue)

### Code and tools

- [Deno 2.0 Release Candidate](https://deno.com/blog/v2.0-release-candidate) — Removes `window`, adds `process`, improves dependency management, stabilizes APIs like WebGPU and improves Node and CommonJS support. (summary from the issue)
- [ts-remove-unused](https://github.com/line/ts-remove-unused) — LINE's tool that removes unused exports and deletes unreferenced modules in TypeScript projects. (summary from the issue)
- [Knip](https://knip.dev/) — An established tool for finding removable code. (summary from the issue)
- [ts-blank-space](https://bloomberg.github.io/ts-blank-space/) — Bloomberg's type-stripping TS-to-JS compiler, 5.6x faster than `tsc`, replacing types with whitespace. (summary from the issue)
- [libpg-query-node](https://github.com/launchql/libpg-query-node) — Node access to Postgres's own SQL parser via libpg_query. (summary from the issue)
- [pgsql-parser](https://github.com/launchql/pgsql-parser) — Higher-level library to parse and serialize SQL to and from ASTs. (summary from the issue)
- [Piscina 4.7](https://piscinajs.github.io/piscina/) — A worker thread pool for running CPU-heavy tasks in parallel. (summary from the issue)
- [Piscina GitHub repo](https://github.com/piscinajs/piscina) — Source for Piscina. (summary from the issue)
- [WebdriverIO 9.1](https://webdriver.io/) — Browser and mobile automation test framework. (summary from the issue)
- [aws-lambda-fastify 5.0](https://github.com/fastify/aws-lambda-fastify) — Runs Fastify v5 apps on AWS Lambda. (summary from the issue)
- [Verdaccio 6.0](https://github.com/verdaccio/verdaccio) — Lightweight private npm proxy registry. (summary from the issue)
- [pnpm 9.11](https://github.com/pnpm/pnpm/releases/tag/v9.11.0) — Package manager release. (summary from the issue)
- [zx 8.1.8](https://github.com/google/zx) — Google's Node shell scripting tool. (summary from the issue)
- [NodeBB 3.9](https://github.com/NodeBB/NodeBB) — Node-powered forum software. (summary from the issue)
- [Strapi 5.0](https://github.com/strapi/strapi/releases/tag/v5.0.0) — Major release of the Node headless CMS. (summary from the issue)
- [OpenAI Node API Library v4.63.0](https://github.com/openai/openai-node/releases/tag/v4.63.0) — Release of the official OpenAI client. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/en/blog/release/v22.9.0) — Runtime; 22.9.0 adds a stack trace API and disables Maglev. · area: runtime
- [express](https://www.trevorlasn.com/blog/whats-new-in-express-5) — Web framework; 5.0 features explained. · area: web-frameworks
- [fastify](https://fastify.dev/docs/v5.0.x/Guides/Migration-Guide-V5/) — Web framework; v5 officially released. · area: web-frameworks
- [Bun](https://bun.sh/blog/bun-v1.1.28) — Runtime; 1.1.28 compiles and runs C from JS. · area: runtime
- [testcontainers](https://www.npmjs.com/package/testcontainers) — Throwaway Docker containers for integration tests. · area: testing
- [playwright](https://www.npmjs.com/package/playwright) — Browser testing tool BigBinary moved to. · area: testing
- [cypress](https://www.npmjs.com/package/cypress) — Browser testing tool BigBinary moved away from. · area: testing
- [Deno](https://deno.com/blog/v2.0-release-candidate) — Runtime; 2.0 release candidate. · area: runtime
- [ts-remove-unused](https://github.com/line/ts-remove-unused) — Removes unused TypeScript code. · area: build-tooling
- [knip](https://knip.dev/) — Finds unused files, exports and dependencies. · area: build-tooling
- [ts-blank-space](https://bloomberg.github.io/ts-blank-space/) — Fast type-stripping compiler. · area: build-tooling
- [libpg-query](https://github.com/launchql/libpg-query-node) — Postgres SQL parser bindings. · area: databases-orms
- [pgsql-parser](https://github.com/launchql/pgsql-parser) — SQL to AST and back. · area: databases-orms
- [piscina](https://github.com/piscinajs/piscina) — Worker thread pool; 4.7 released. · area: runtime
- [webdriverio](https://webdriver.io/) — Browser and mobile automation; 9.1 released. · area: testing
- [@fastify/aws-lambda](https://github.com/fastify/aws-lambda-fastify) — Fastify on Lambda; 5.0 released. · area: devops-infra
- [verdaccio](https://github.com/verdaccio/verdaccio) — Private npm registry; 6.0 released. · area: build-tooling
- [pnpm](https://github.com/pnpm/pnpm/releases/tag/v9.11.0) — Package manager; 9.11 released. · area: build-tooling
- [zx](https://github.com/google/zx) — Shell scripting; 8.1.8 released. · area: cli-terminal
- [nodebb](https://github.com/NodeBB/NodeBB) — Forum software; 3.9 released. · area: web-frameworks
- [@strapi/strapi](https://github.com/strapi/strapi/releases/tag/v5.0.0) — Headless CMS; 5.0 released. · area: web-frameworks
- [openai](https://github.com/openai/openai-node/releases/tag/v4.63.0) — OpenAI client; 4.63.0 released. · area: ai-llm

## Worth learning next

- Container memory limits and V8 heap sizing for Node services on Kubernetes.
- Integration tests with Testcontainers for Postgres, Kafka and Redis.
- Offloading CPU-bound work to worker threads with Piscina.

## Source

- Issue on the web: https://nodeweekly.com/issues/549
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/192247f9375e12b7)
