---
title: "Node Weekly #444: Should Node.js support Web Workers?"
source: "Node Weekly"
date: 2022-06-30
topic: nodejs
tags: [node-weekly, web-workers, file-system, security-releases, conference-talks]
link: "https://nodeweekly.com/issues/444"
gmail_thread: "181b4fe3e7b74e21"
---

## Summary

Sindre Sorhus opened a Node issue arguing that Node should support the browser's Web Workers API directly rather than only its own Worker Threads, and Axel Rauschmayer published a deep dive on working with the file system from Node. The issue also rounds up OpenJS World 2022 talks, Prisma 4.0, and security releases due around July 5 for Node 14, 16 and 18.

## Key takeaways

- A Node core issue proposes supporting the standard Web Workers API so worker code can be shared between browsers and Node.
- Security releases for Node 14.x, 16.x and 18.x, fixing five issues, were scheduled for around July 5, 2022.
- Prisma 4.0 is a new major with an upgrade guide.
- Node.js ranked as the most popular web technology in the 2022 Stack Overflow survey, just ahead of React.
- serverless-express 4.9 runs existing Express, Koa or Hapi apps on Lambda or Azure Functions; SQSLite helps integration-test SQS code.

## Links

- [Working with the File System from Node.js](https://2ality.com/2022/06/nodejs-file-system.html) — Deep dive on reading and writing files, streams, buffers and directories in Node. (summary from the issue)
- [Should Node.js Directly Support Web Workers?](https://github.com/nodejs/node/issues/43583) — Sindre Sorhus argues Node should align with the Web Workers standard rather than only Worker Threads. (summary from the issue)
- [Highlights from OpenJS World 2022](https://nodesource.com/blog/takeaways-OpenJSWorld22) — Recap of talks and atmosphere at the Austin conference. (summary from the issue)
- [Debugging Your Way Through a Node.js Upgrade](https://www.youtube.com/watch?v=nd5KJbr_M2Q) — Bethany Griggs' talk with practical tips for debugging a Node upgrade. (summary from the issue)
- [Making Fetch Happen](https://www.youtube.com/watch?v=0hker18pjbM) — Ethan Arrowood's talk on bringing fetch to Node. (summary from the issue)
- [Writing a Compiler in Node.js using Streams](https://www.youtube.com/watch?v=aPHf_-N2yTU) — Jarrod Connolly's talk on building a compiler from streams. (summary from the issue)
- [Rust Native Modules with Node-API](https://www.youtube.com/watch?v=dx7nBAe1bG0) — Jean Burellier's talk on writing native modules in Rust. (summary from the issue)
- [A Fastify Tale of Shapes](https://www.youtube.com/watch?v=g-6Ig8k6Nzc) — Matteo Collina's talk on Fastify. (summary from the issue)
- [Prisma 4.0 Released](https://github.com/prisma/prisma/releases/tag/4.0.0) — Release notes for Prisma 4.0, with a talk and upgrade guide. (summary from the issue)

### Quick bytes

- [July 2022 Security Releases](https://nodejs.org/en/blog/vulnerability/july-2022-security-releases/) — Planned releases for 14.x, 16.x and 18.x around July 5 fixing five issues. (summary from the issue)
- [A proposal for better npm search](https://astoilkov.com/better-npm-search-proposal) — A developer's ideas for improving npm package search. (summary from the issue)
- [Is Mongo as popular in the job world as in tutorials?](https://www.reddit.com/r/node/comments/vn2awc/is_mongo_as_popular_in_the_job_world_as_it_is/) — Reddit discussion among Node developers on MongoDB's real-world popularity. (summary from the issue)
- [State of GraphQL](https://www.stateofgraphql.com/en-us/) — New survey from the team behind State of JavaScript and State of CSS. (summary from the issue)
- [Stack Overflow Developer Survey 2022: web frameworks and technologies](https://survey.stackoverflow.co/2022/#section-most-popular-technologies-web-frameworks-and-technologies) — Results ranking Node.js top among web technologies, just ahead of React. (summary from the issue)

### Code & Tools

- [Serverless-Express 4.9](https://github.com/vendia/serverless-express) — Runs Express, Koa, Hapi and similar apps on AWS Lambda or Azure Functions. (summary from the issue)
- [node-mbus](https://github.com/Apollon77/node-mbus) — Node bindings to libmbus for the meter bus protocol used by utility meters. (summary from the issue)
- [QuickReader](https://github.com/EtherDream/QuickReader) — High-performance stream reader where you declare the fields you need up front. (summary from the issue)
- [DeploySentinel](https://www.deploysentinel.com/) — New, email-gated tool for debugging flaky Cypress tests. (summary from the issue)
- [SQSLite](https://github.com/jennyEckstein/sqslite) — Lightweight module for integration testing code that uses AWS SQS. (summary from the issue)
- [lru-cache 7.12.0](https://github.com/isaacs/node-lru-cache) — Release of the least-recently-used cache for Node. (summary from the issue)

### Brief releases

- [Fastify 4.2](https://github.com/fastify/fastify/releases/tag/v4.2.0) — Release of the low-overhead web framework. (summary from the issue)
- [Kafka.js 2.1](https://github.com/tulios/kafkajs) — Release of the Apache Kafka client. (summary from the issue)
- [pnpm 7.4](https://github.com/pnpm/pnpm) — Release of the space-efficient package manager. (summary from the issue)
- [ioredis 5.1](https://github.com/luin/ioredis) — Release of the performance-focused Redis client. (summary from the issue)
- [Bree 9.1](https://github.com/breejs/bree) — Release of the job scheduler. (summary from the issue)
- [qs 6.11](https://github.com/ljharb/qs) — Release of the query string parser with nesting support. (summary from the issue)
- [cron-parser 4.5](https://github.com/harrisiirak/cron-parser) — Release of the crontab expression parser. (summary from the issue)
- [zx 7.0.4](https://github.com/google/zx) — Release of the JavaScript shell scripting tool. (summary from the issue)
- [Instauto 9.1.9](https://github.com/mifi/instauto) — Release of the Instagram automation library. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; security releases for 14, 16 and 18 due around July 5. · area: runtime
- [prisma](https://github.com/prisma/prisma) — ORM; 4.0 released. · area: databases-orms
- [@vendia/serverless-express](https://github.com/vendia/serverless-express) — Runs existing web frameworks on Lambda or Azure Functions; 4.9. · area: devops-infra
- [mbus](https://github.com/Apollon77/node-mbus) — libmbus bindings for meter bus devices. · area: utilities
- [QuickReader](https://github.com/EtherDream/QuickReader) — Field-declared stream reader. · area: utilities
- [DeploySentinel](https://www.deploysentinel.com/) — Flaky Cypress test debugger. · area: testing
- [sqslite](https://github.com/jennyEckstein/sqslite) — Local SQS for integration tests. · area: testing
- [lru-cache](https://github.com/isaacs/node-lru-cache) — LRU cache; 7.12.0. · area: utilities
- [fastify](https://github.com/fastify/fastify) — Web framework; 4.2. · area: web-frameworks
- [kafkajs](https://github.com/tulios/kafkajs) — Kafka client; 2.1. · area: messaging-queues
- [pnpm](https://github.com/pnpm/pnpm) — Package manager; 7.4. · area: build-tooling
- [ioredis](https://github.com/luin/ioredis) — Redis client; 5.1. · area: databases-orms
- [bree](https://github.com/breejs/bree) — Job scheduler; 9.1. · area: messaging-queues
- [qs](https://github.com/ljharb/qs) — Query string parser; 6.11. · area: http-networking
- [cron-parser](https://github.com/harrisiirak/cron-parser) — Cron parser; 4.5. · area: utilities
- [zx](https://github.com/google/zx) — Shell scripting; 7.0.4. · area: cli-terminal
- [instauto](https://github.com/mifi/instauto) — Instagram automation; 9.1.9. · area: utilities

## Worth learning next

- Worker Threads vs Web Workers APIs and sharing worker code across browser and Node.
- fs/promises patterns for safe file writes and directory walking.

## Source

- Issue on the web: https://nodeweekly.com/issues/444
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/181b4fe3e7b74e21)
