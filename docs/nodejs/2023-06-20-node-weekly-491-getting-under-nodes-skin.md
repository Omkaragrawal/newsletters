---
title: "Node Weekly #491: Getting under Node's skin"
source: "Node Weekly"
date: 2023-06-20
topic: nodejs
tags: [node-weekly, security-releases, event-loop, supply-chain-security, worker-threads]
link: "https://nodeweekly.com/issues/491"
gmail_thread: "188d8c6fd57e74be"
---

## Summary

Erick Wendel's talk on recreating a JavaScript runtime to understand how Node works leads the issue, with security releases for Node 16, 18 and 20 announced for June 20 and the OpenJS security progress report. Other stories cover expired S3 buckets used to poison npm packages, a browser playground for Mongoose, packaging a Node app for sale, production-ready Lambdas and a visual guide to the event loop. Tools include Piscina 4.0, chardet, the MariaDB connector, node-emoji and Toad Scheduler, with releases of Nest 10, Commander.js 11 and lru-cache 10.

## Key takeaways

- Node 16.x, 18.x and 20.x security releases on June 20, 2023 fix medium and high severity issues plus OpenSSL problems; upgrade all supported lines.
- The Node security team's first response time for reports is now about 8 hours, against a 48-hour target.
- Attackers took over expired S3 buckets that npm packages downloaded binaries from, injecting malware into otherwise legitimate packages; watch install scripts that fetch remote files.
- Piscina 4.0 is a worker thread pool for CPU-heavy work in Node.
- Toad Scheduler adds structured in-memory job scheduling (including cron) beyond raw `setTimeout`/`setInterval`.
- Major releases: NestJS 10.0, Commander.js 11.0 and lru-cache 10.0.

## Links

- [Recreating a JS Runtime to Understand Node's Magic](https://www.youtube.com/watch?v=UdTdBknk23A) — Erick Wendel's 20-minute talk building a small JavaScript runtime to explain the core ideas behind Node. (summary from the issue)
- [Node.js June 2023 security releases](https://nodejs.org/en/blog/vulnerability/june-2023-security-releases) — Rafael Gonzaga's announcement of fixes for Node 16, 18 and 20 covering medium and high severity issues and OpenSSL. (summary from the issue)

### In brief

- [Node.js security progress report](https://openjsf.org/blog/2023/06/16/node-js-security-progress-report-first-response-time-down-to-8-hours-new-security-release-announced/) — OpenJS reports first response to security reports down to 8 hours and announces the new release. (summary from the issue)
- [npm packages poisoned via expired S3 buckets](https://www.theregister.com/2023/06/19/npm_s3_buckets_malware/) — The Register on attackers reclaiming abandoned S3 buckets to serve malicious code to npm packages. (summary from the issue)
- [Mongoose playground](https://playground.mongoosejs.io/) — An early browser playground for Mongoose running on an in-memory driver. (summary from the issue)

### Articles

- [Packaging and Selling a Node.js App](https://docs.emailengine.app/packaging-and-selling-a-node-js-app/) — Andris Reinman on how EmailEngine, built with Hapi, BullMQ and Nodemailer, is packaged as a commercial product. (summary from the issue)
- [Production-Ready Lambdas with Node.js](https://www.youtube.com/watch?v=_OBBwuplpBY) — Luciano Mammino's 40-minute talk on practices for running Node on AWS Lambda in production. (summary from the issue)
- [A Visual Guide to the Node.js Event Loop](https://www.builder.io/blog/visual-guide-to-nodejs-event-loop) — Vishwas Gopinath explains the event loop's queues and phases with diagrams. (summary from the issue)
- [Where to Host Your Remix App in 2023](https://www.jacobparis.com/content/where-to-host-remix) — Jacob Paris compares hosting options for Remix apps. (summary from the issue)

### Code and tools

- [Piscina](https://github.com/piscinajs/piscina) — A fast worker thread pool for tracking and controlling Node workers; 4.0 released. (summary from the issue)
- [chardet](https://github.com/runk/node-chardet) — Dmitry Shirokov's library that guesses a buffer's or file's character encoding from about 30 candidates. (summary from the issue)
- [MariaDB Node.js Connector](https://github.com/mariadb-corporation/mariadb-connector-nodejs) — The official async MariaDB/MySQL client with insert streaming, pipelining and Ed25519 auth. (summary from the issue)
- [node-emoji](https://github.com/omnidan/node-emoji) — Functions like emojify, unemojify and find, now rewritten in TypeScript with ESM support. (summary from the issue)
- [Toad Scheduler](https://github.com/kibertoad/toad-scheduler) — Igor Savin's in-memory job scheduler for Node and browsers with cron support. (summary from the issue)
- [openGraphScraper](https://github.com/jshemas/openGraphScraper) — Josh Shemas's scraper for Open Graph and Twitter Card metadata. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; security releases for 16.x, 18.x and 20.x · area: runtime
- [Mongoose](https://github.com/Automattic/mongoose) — MongoDB ODM; 7.3 released and a browser playground appears · area: databases-orms
- [piscina](https://github.com/piscinajs/piscina) — Worker thread pool; 4.0 released · area: utilities
- [chardet](https://github.com/runk/node-chardet) — Character encoding detection · area: utilities
- [mariadb](https://github.com/mariadb-corporation/mariadb-connector-nodejs) — Official MariaDB/MySQL client for Node · area: databases-orms
- [node-emoji](https://github.com/omnidan/node-emoji) — Emoji helper functions with a TypeScript rewrite · area: utilities
- [toad-scheduler](https://github.com/kibertoad/toad-scheduler) — In-memory job scheduler with cron support · area: utilities
- [open-graph-scraper](https://github.com/jshemas/openGraphScraper) — Open Graph and Twitter Card metadata scraper · area: http-networking
- [NestJS](https://github.com/nestjs/nest) — Server framework; 10.0 released · area: web-frameworks
- [sqs-consumer](https://github.com/bbc/sqs-consumer) — BBC's AWS SQS consumer library; 7.2 released · area: messaging-queues
- [Commander.js](https://github.com/tj/commander.js) — Command-line argument parsing; 11.0 released · area: cli-terminal
- [limdu](https://github.com/erelsgl/limdu) — Machine learning framework for Node; 1.0 released · area: ai-llm
- [lru-cache](https://github.com/isaacs/node-lru-cache) — Least-recently-used cache; 10.0 released · area: utilities
- [ssh2](https://github.com/mscdex/ssh2) — SSH2 client and server for Node; 1.14 released · area: http-networking
- [ics](https://github.com/adamgibbons/ics) — Generates iCalendar files; 3.2 released · area: utilities
- [EmailEngine](https://docs.emailengine.app/) — Email automation app built with Hapi, BullMQ and Nodemailer · area: utilities

## Worth learning next

- Read how libuv, V8 and Node's bindings fit together, using Erick Wendel's runtime talk as a starting point.
- Offload CPU-bound work to a worker pool like Piscina and measure the effect.
- Check dependencies whose install scripts download remote binaries.

## Source

- Issue on the web: https://nodeweekly.com/issues/491
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/188d8c6fd57e74be)
