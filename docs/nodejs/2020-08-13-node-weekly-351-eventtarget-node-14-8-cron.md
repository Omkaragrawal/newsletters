---
title: "Node Weekly #351: EventTarget in Node, Node 14.8, and node-cron"
source: "Node Weekly"
date: 2020-08-13
topic: nodejs
tags: [node-weekly, nodejs-releases, top-level-await, web-apis, serverless]
link: "https://nodeweekly.com/issues/351"
gmail_thread: "173e8e59ba074d38"
---

## Summary

Anna Henningsen explains the friction of bringing the browser's EventTarget into Node, and Node 14.8.0 ships top-level await without a flag. The Node team asks for input on unhandled promise rejection behaviour and help with a site redesign. Tutorials cover node-cron, debugging segfaults, streaming downloads with Got and async iteration, and tools include Postgraphile 4.8, Kleur 4.1, Middy 1.2 and MQTT.js.

## Key takeaways

- Node 14.8.0 enables top-level await in ES modules by default.
- The core team surveyed users before changing the warning for unhandled promise rejections (this led to the later throw-by-default change).
- Node keeps adopting web-standard APIs (WHATWG URL, EventTarget), but matching browser semantics is harder than it looks.
- Got's stream API makes file downloads memory-friendly; async generators let you consume streams with `for await`.
- Kleur 4.1 respects the NO_COLOR convention; Postgraphile 4.8 adds enum tables and Postgres geometric types.

## Links

- [Node and the Struggles of Being an EventTarget](https://www.nearform.com/blog/node-js-and-the-struggles-of-being-an-eventtarget/) — Anna Henningsen on why Node adopts browser APIs like WHATWG URL and EventTarget and the problems that brings. (summary from the issue)
- [Node v14.8.0 (Current) Released](https://nodejs.org/en/blog/release/v14.8.0/) — Release with top-level await support unflagged. (summary from the issue)
- [Take the Node.js Promise Reject Use Case Survey](https://medium.com/@nodejs/node-js-promise-reject-use-case-survey-98e3328340c9) — The Node team asks how people handle unhandled rejections before changing the deprecation warning. (summary from the issue)
- [Scheduling Cron Jobs with node-cron](https://blog.sabinthedev.com/scheduling-cron-jobs-in-nodejs-with-node-cron-ckdpewp3p014bkbs1fekfhxlp) — Creating and managing cron-style tasks inside a Node app. (summary from the issue)

### Quick bytes

- [Node.js site redesign thread](https://twitter.com/bitandbang/status/1292922232658894850) — Thread on the redesign of nodejs.org with a call for contributors. (summary from the issue)

### Tutorials

- [How to Debug Node Segmentation Faults](https://httptoolkit.tech/blog/how-to-debug-node-segfaults) — Tim Perry's starting points for diagnosing segfaults in Node. (summary from the issue)
- [How to Stream File Downloads with Got](https://philna.sh/blog/2020/08/06/how-to-stream-file-downloads-in-Node-js-with-got/) — Phil Nash uses Got's stream API to download files. (summary from the issue)
- [Using Node Modules in Deno](https://medium.com/samsung-internet-dev/using-node-modules-in-deno-2885600ed7a9) — Ada Rose Cannon on loading Node modules in Deno, which she calls bad practice but sometimes necessary. (summary from the issue)
- [Shifting from Express.js to Azure Functions](https://docs.microsoft.com/en-us/azure/azure-functions/shift-expressjs) — Microsoft guide to refactoring Express endpoints into Azure Functions. (summary from the issue)
- [Async Generators and Async Iteration in Node.js](https://alanstorm.com/async-generators-and-async-iteration-in-node-js/) — Alan Storm explains async generators and `for await` loops. (summary from the issue)

### Tools, Resources and Libraries

- [Postgraphile](https://github.com/graphile/postgraphile) — Instant GraphQL API for Postgres; 4.8 adds enum tables and geometric types while v5 is in progress. (summary from the issue)
- [Kleur 4.1](https://github.com/lukeed/kleur) — Fast terminal colour library, now honouring NO_COLOR. (summary from the issue)
- [Middy 1.2](https://github.com/middyjs/middy) — Express-style middleware engine for AWS Lambda. (summary from the issue)
- [Hackathon Starter](https://github.com/sahat/hackathon-starter) — Boilerplate with most pieces needed to build a Node web app fast. (summary from the issue)
- [setup-node](https://github.com/actions/setup-node) — GitHub Action for running workflows on specific Node versions. (summary from the issue)
- [MQTT.js](https://github.com/mqttjs/MQTT.js) — MQTT client for Node and the browser, common in IoT. (summary from the issue)
- [crypto-hash](https://github.com/sindresorhus/crypto-hash) — One hashing API using Node's crypto or the browser's Web Crypto. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 14.8.0 unflags top-level await. · area: runtime
- [node-cron](https://www.npmjs.com/package/node-cron) — Cron-style task scheduler. · area: utilities
- [got](https://www.npmjs.com/package/got) — HTTP client with a stream API. · area: http-networking
- [postgraphile](https://github.com/graphile/postgraphile) — GraphQL API from Postgres; 4.8 released. · area: databases-orms
- [kleur](https://github.com/lukeed/kleur) — Terminal colours; 4.1 adds NO_COLOR. · area: cli-terminal
- [middy](https://github.com/middyjs/middy) — Lambda middleware engine; 1.2 released. · area: devops-infra
- [hackathon-starter](https://github.com/sahat/hackathon-starter) — Node web app boilerplate. · area: web-frameworks
- [setup-node](https://github.com/actions/setup-node) — GitHub Action for Node versions. · area: devops-infra
- [mqtt](https://github.com/mqttjs/MQTT.js) — MQTT client. · area: messaging-queues
- [crypto-hash](https://github.com/sindresorhus/crypto-hash) — Cross-environment hashing. · area: security

## Worth learning next

- Unhandled promise rejection modes in Node and the move to throwing by default.
- Async iteration over streams and backpressure.

## Source

- Issue on the web: https://nodeweekly.com/issues/351
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/173e8e59ba074d38)
