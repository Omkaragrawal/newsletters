---
title: "Node Weekly #470: We're going on a memory leak hunt"
source: "Node Weekly"
date: 2023-01-19
topic: nodejs
tags: [node-weekly, memory-leaks, debugging, background-jobs, blue-green]
link: "https://nodeweekly.com/issues/470"
gmail_thread: "185cb2243bf3b477"
---

## Summary

Kent C. Dodds' story of tracking a production memory leak leads this issue, followed by a BullMQ tutorial for background work, Bun 0.5 and Shopify's move of its CLI from Ruby to Node. Other pieces cover blue-green deployments without Kubernetes, the trap of unhandled promise rejections and UDP sends without DNS lookups. The tools section has Glob 8.1, Prisma 4.9 with database views and a long release list including Remix 1.10 and Commander.js 10.

## Key takeaways

- Memory and CPU spikes in production can come from an unexpected source; heap snapshots and careful bisection found the cause in Kent C. Dodds' app.
- BullMQ moves slow work onto a Redis-backed queue with separate workers, keeping request handlers fast.
- Bun 0.5 adds readline, workspaces, a DNS shim and sockets, which lets Node database drivers start working on Bun.
- Shopify rewrote its CLI from Ruby to Node mainly because Node is easier to package and distribute across platforms.
- Blue-green deploys can be done with PM2, Nginx and CI/CD alone; you don't need Kubernetes for zero-downtime switches.
- A promise that rejects before you attach a handler can trigger an unhandled-rejection error, so attach handlers early or collect promises carefully.
- Prisma 4.9 adds initial support for database views and multi-schema on SQL Server.

## Links

- [Fixing a Memory Leak in a Production Node App](https://kentcdodds.com/blog/fixing-a-memory-leak-in-a-production-node-js-app) — Kent C. Dodds traces odd memory and CPU spikes in his Node site to an unexpected root cause. (summary from the issue)
- [How To Handle Asynchronous Tasks with BullMQ](https://www.digitalocean.com/community/tutorials/how-to-handle-asynchronous-tasks-with-node-js-and-bullmq) — A detailed DigitalOcean tutorial on offloading background work to the Redis-based BullMQ queue. (summary from the issue)
- [Bun v0.5 Released](https://bun.sh/blog/bun-v0.5.0) — Bun 0.5 adds readline, workspaces, a DNS shim and socket support that lets Node-style database libraries run. (summary from the issue)
- [From Ruby to Node: Overhauling Shopify's CLI](https://shopify.engineering/overhauling-shopify-cli-for-a-better-developer-experience) — Shopify explains moving its CLI from Ruby to Node, chiefly for simpler cross-platform packaging. (summary from the issue)
- [Blue Green Deployment for Node.js without Kubernetes](https://semaphoreci.com/blog/blue-green-deployment-nodejs) — A guide to blue-green deployments using PM2, Nginx and a CI/CD pipeline. (summary from the issue)
- [The Gotcha of Unhandled Promise Rejections](https://jakearchibald.com/2023/unhandled-rejections/) — Jake Archibald explains a pitfall where promises are flagged as unhandled before you get to them, and how to avoid it. (summary from the issue)
- [Send UDP Messages in Node Without dns.lookup](https://hermanradtke.com/send-udp-messages-in-nodejs-without-dns-lookup/) — Herman J. Radtke III shows how to send UDP packets in Node while skipping the DNS lookup step. (summary from the issue)

### In brief

- [Node.js security progress report](https://openjsf.org/blog/2023/01/18/node-js-security-progress-report-more-successful-december-outcomes/) — The OpenJS Foundation summarises the security work done on Node in December 2022. (summary from the issue)
- [Top 10 Node open source projects to keep an eye on in 2023](https://nodesource.com/blog/2023-NSolid-Awards) — NodeSource picks ten open source Node projects worth watching this year. (summary from the issue)

### Code and tools

- [Glob 8.1](https://github.com/isaacs/node-glob) — Release of the library for matching files with shell-style glob patterns. (summary from the issue)
- [Prisma 4.9 release](https://github.com/prisma/prisma/releases/tag/4.9.0) — Prisma 4.9 adds initial database views and multi-schema support for SQL Server. (summary from the issue)
- [node-html-to-image](https://github.com/frinyvonnick/node-html-to-image) — Generates images from HTML using Puppeteer, with Handlebars templating on top. (summary from the issue)
- [Blockman: Highlight Nested Code Blocks in VS Code](https://marketplace.visualstudio.com/items?itemName=leodevbro.blockman) — A VS Code extension that shades nested code blocks so structure is easier to see than with indent guides. (summary from the issue)
- [Remix 1.10.0 release](https://github.com/remix-run/remix/releases/tag/remix%401.10.0) — A release of the Remix full-stack web framework. (summary from the issue)

## Packages and tools

- [Bun](https://bun.sh/) — JavaScript runtime and toolkit; 0.5 adds readline, workspaces, a DNS shim and sockets. · area: runtime
- [bullmq](https://www.npmjs.com/package/bullmq) — Redis-based message queue for background jobs. · area: messaging-queues
- [pm2](https://www.npmjs.com/package/pm2) — Process manager used for the blue-green deployment setup. · area: devops-infra
- [Glob](https://github.com/isaacs/node-glob) — Shell-style file pattern matching; 8.1 released. · area: utilities
- [Prisma](https://github.com/prisma/prisma) — ORM for Node and TypeScript; 4.9 adds database views and SQL Server multi-schema. · area: databases-orms
- [node-html-to-image](https://github.com/frinyvonnick/node-html-to-image) — Renders HTML to images via Puppeteer with Handlebars templates. · area: utilities
- [puppeteer](https://www.npmjs.com/package/puppeteer) — Headless Chrome automation that node-html-to-image builds on. · area: testing
- [Blockman](https://marketplace.visualstudio.com/items?itemName=leodevbro.blockman) — VS Code extension that highlights nested code blocks. · area: utilities
- [Remix](https://github.com/remix-run/remix) — Full-stack web framework; 1.10.0 released. · area: web-frameworks
- [Commander.js](https://github.com/tj/commander.js) — CLI-building library; 10.0 released. · area: cli-terminal
- [Restify](https://github.com/restify/node-restify) — Framework for REST web services; 11.0 released. · area: web-frameworks
- [Postgraphile](https://github.com/graphile/postgraphile) — Builds a GraphQL API from a Postgres schema; 4.13 released. · area: databases-orms
- [create-dmg](https://github.com/sindresorhus/create-dmg) — Creates macOS DMG installers; 5.5 released. · area: build-tooling
- [file-type](https://github.com/sindresorhus/file-type) — Detects file type from a Buffer; 18.2 adds Apache Parquet. · area: utilities
- [node-mysql2](https://github.com/sidorares/node-mysql2) — Fast MySQL driver; 3.0 major release. · area: databases-orms
- [aws-lambda-fastify](https://github.com/fastify/aws-lambda-fastify) — Runs Fastify apps on AWS Lambda; 3.2 released. · area: devops-infra
- [Axios](https://github.com/axios/axios) — Promise-based HTTP client; 1.2.3 released. · area: http-networking

## Worth learning next

- Heap snapshot workflows for finding leaks in long-running Node services (Chrome DevTools, `--heapsnapshot-signal`).
- Queue design for background jobs: retries, backoff and idempotent workers with BullMQ.

## Source

- Issue on the web: https://nodeweekly.com/issues/470
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/185cb2243bf3b477)
