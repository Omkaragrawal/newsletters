---
title: "Node Weekly #350: The difference between CommonJS and ES modules with Node"
source: "Node Weekly"
date: 2020-08-06
topic: nodejs
tags: [node-weekly, es-modules, commonjs, debugging, dynamodb]
link: "https://nodeweekly.com/issues/350"
gmail_thread: "173c47d8a44934a6"
---

## Summary

The lead piece explains why CommonJS and ES Modules clash in Node and how to live with both, and a core commit unflags top-level await for module files ahead of Node 14.8. Tutorials cover launching child processes and debugging beyond console.log, and the tools list includes Dynamoose, fdir, c8, a Node port of Liquid and Airtable.js.

## Key takeaways

- CommonJS loads synchronously and ES Modules asynchronously, which is why `require()` cannot load ESM and interop needs care.
- Top-level await is unflagged for Node 14.8, but only in ES module files such as `.mjs`.
- The Node core team got Apple Developer Transition Kits to prepare for Apple silicon.
- Debugging options beyond console.log include Node Inspect, ndb and llnode.
- c8 produces coverage from V8's built-in coverage and works with Istanbul reporters.

## Links

- [Node Modules at 'War': Why CommonJS and ES Modules Can't Get Along](https://redfin.engineering/node-modules-at-war-why-commonjs-and-es-modules-cant-get-along-9617135eeca1) — Dan Fabulich explains the differences between the two module systems, why they matter and how to support both. (summary from the issue)
- [Top-Level await Being Unflagged](https://github.com/nodejs/node/commit/54746bb763ebea0dc7e99d88ff4b379bcd680964) — The core commit that enables top-level await without a flag in module files for Node 14.8. (summary from the issue)
- [How To Launch Child Processes from Node](https://www.digitalocean.com/community/tutorials/how-to-launch-child-processes-in-node-js) — DigitalOcean tutorial on the ways to start and work with external processes. (summary from the issue)
- [Let's Debug a Node Application](https://blog.heroku.com/debug-node-applications) — Julián Duque surveys debugging beyond console.log with Node Inspect, ndb, llnode and more. (summary from the issue)

### Quick bytes

- [Valeri Karpov interview](https://superhighway.dev/valeri-karpov-interview) — Last week's full interview on Mongoose and when to choose MongoDB. (summary from the issue)
- [Node core team gets Apple Developer Transition Kits](https://twitter.com/nodejs/status/1286733920457969664) — Post noting the team now has two transition kits to prepare for Apple's architecture switch. (summary from the issue)
- [Apple silicon documentation](https://developer.apple.com/documentation/apple_silicon) — Apple's developer docs for porting to Apple silicon. (summary from the issue)

### Tools, Resources and Libraries

- [Dynamoose](https://github.com/dynamoose/dynamoose) — Mongoose-style modelling tool for Amazon DynamoDB. (summary from the issue)
- [Rando.js 2.0](https://github.com/nastyox/Rando.js) — Helpers for random numbers, picking items and shuffle-like sequences. (summary from the issue)
- [fdir 4.1](https://github.com/thecodrr/fdir) — Fast async or sync directory crawler. (summary from the issue)
- [WordSafety](http://wordsafety.com/) — Web tool that checks a name for unwanted meanings in other languages. (summary from the issue)
- [GOMP (Git COMPare)](https://github.com/MarkForged/GOMP) — Python tool for comparing Git branches and visualising tricky histories. (summary from the issue)
- [Liquid](https://github.com/docs/liquid) — Node port of Shopify's Ruby Liquid template engine. (summary from the issue)
- [c8](https://github.com/bcoe/c8) — Coverage reports from Node's built-in coverage, compatible with Istanbul reporters. (summary from the issue)
- [Airtable.js](https://github.com/Airtable/airtable.js) — Official JavaScript client for Airtable. (summary from the issue)
- [Node-Chromium](https://github.com/dtolstyi/node-chromium) — Package that downloads and provides Chromium for a project. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; top-level await unflagged for module files in 14.8. · area: runtime
- [ndb](https://www.npmjs.com/package/ndb) — Chrome DevTools-based debugger for Node. · area: observability
- [llnode](https://www.npmjs.com/package/llnode) — lldb plugin for inspecting Node core dumps. · area: observability
- [dynamoose](https://github.com/dynamoose/dynamoose) — DynamoDB modelling tool. · area: databases-orms
- [rando.js](https://github.com/nastyox/Rando.js) — Randomness helpers; 2.0 released. · area: utilities
- [fdir](https://github.com/thecodrr/fdir) — Fast directory crawler; 4.1 released. · area: utilities
- [WordSafety](http://wordsafety.com/) — Name checker for unwanted meanings. · area: utilities
- [GOMP](https://github.com/MarkForged/GOMP) — Git branch comparison tool. · area: devops-infra
- [liquid](https://github.com/docs/liquid) — Liquid template engine port for Node. · area: frontend-ui
- [c8](https://github.com/bcoe/c8) — Native V8 code coverage. · area: testing
- [airtable](https://github.com/Airtable/airtable.js) — Airtable JavaScript client. · area: databases-orms
- [chromium](https://github.com/dtolstyi/node-chromium) — Downloads Chromium for a project. · area: testing

## Worth learning next

- Dual-publishing packages for CommonJS and ESM with the `exports` field.
- Diagnosing crashes from core dumps with llnode.

## Source

- Issue on the web: https://nodeweekly.com/issues/350
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/173c47d8a44934a6)
