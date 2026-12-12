---
title: "Node Weekly #486: MS's new tool for digging deep into V8"
source: "Node Weekly"
date: 2023-05-16
topic: nodejs
tags: [node-weekly, performance, v8, testing, messaging-queues]
link: "https://nodeweekly.com/issues/486"
gmail_thread: "18824f2749128759"
---

## Summary

Microsoft's Deopt Explorer, a VS Code extension for inspecting V8 trace logs (CPU profiles, inline caches and deoptimizations), leads this issue, alongside a blog served from a Node server on an Android phone and Yagiz Nizipli's work cutting string serialization costs in Node core. In brief: subscribe to npm's status page after an outage, ECMAScript 2023 features, a first print book on Fastify and Chromium's new headless mode. Tools include Garph, the BBC's sqs-consumer, htmlparser2 9.0, Knip and cRonstrue, plus Jasmine 5.0 with parallel runs.

## Key takeaways

- Deopt Explorer visualises V8 data such as inline cache states and deoptimizations, helping explain why hot code is slow.
- Reducing string serialization between C++ and JavaScript made Node's URL parsing noticeably cheaper in benchmarks.
- npm had availability problems on 15 May 2023; status.npmjs.org can be subscribed to for incident updates.
- Jest tests can leak state between each other; using Jest's isolation and reset features properly avoids false results.
- An emoji often has a JavaScript string length of 2 because it is stored as a UTF-16 surrogate pair.
- sqs-consumer lets you process Amazon SQS messages by writing just an async handler.
- Knip finds unused files, dependencies and exports in TypeScript projects.

## Links

- ['This Page is Hosted on My Android Phone'](https://androidblog.a.pinggy.io/) — A blog served from a $180 Android phone running Node, with instructions to build the same setup. (summary from the issue)
- [Hosting a website on Android (mirror)](https://pinggy.io/blog/host_website_on_android/) — The same guide on a regular server. (summary from the issue)
- [Deopt Explorer: A VS Code Extension to Inspect V8 Trace Log Info](https://devblogs.microsoft.com/typescript/introducing-deopt-explorer/) — Microsoft introduces a tool for analysing V8 CPU profiles, inline caches and deoptimizations. (summary from the issue)
- [Deopt Explorer on the VS Code Marketplace](https://marketplace.visualstudio.com/items?itemName=rbuckton.deoptexplorer-vscode) — The extension's install page. (summary from the issue)
- [Reducing the Cost of String Serialization in Node's Core](https://www.yagiz.co/reducing-the-cost-of-string-serialization-in-nodejs-core) — Research, with benchmarks, showing how string serialization in Node's URL parsing can be made much cheaper. (summary from the issue)

### In brief

- [npm status page](https://status.npmjs.org/) — Live npm availability updates you can subscribe to, linked after problems on 15 May. (summary from the issue)
- [The new JavaScript features coming in ECMAScript 2023](https://thenewstack.io/the-new-javascript-features-coming-in-ecmascript-2023/) — An overview of ES2023 features and others planned for later editions. (summary from the issue)
- [Accelerating Server-Side Development with Fastify](https://www.packtpub.com/product/accelerating-server-side-development-with-fastify/9781800563582) — A book co-authored by Manuel Spigolon, due 16 June, thought to be the first print book on Fastify. (summary from the issue)
- [A new approach to headless browsing in Chromium](https://antoinevastel.com/bot%20detection/2023/02/19/new-headless-chrome.html) — A look at Chromium's new headless mode and how it may make bots look more like real browsers. (summary from the issue)

### Articles

- [Your Jest Tests Might Be Wrong](https://jamiemagee.co.uk/blog/your-jest-tests-might-be-wrong/) — Jamie Magee shows how state can leak between tests and how to use Jest to prevent it. (summary from the issue)
- [Regular Expressions in JavaScript](https://www.honeybadger.io/blog/javascript-regular-expressions/) — Adebayo Adams rounds up what regular expressions can do in JavaScript. (summary from the issue)
- [How to Handle Emojis in Node](https://backend.cafe/how-to-handle-emojis-in-nodejs) — Manuel Spigolon explains why emoji report a length of 2 and how they are stored. (summary from the issue)
- [Why the JavaScript Ecosystem is Delightfully Weird](https://fly.io/blog/js-ecosystem-delightfully-wierd/) — Sam Ruby explains how JavaScript's quirks come from adapting to many environments. (summary from the issue)
- [Building a Serverless AWS Lambda Function in Node](https://ibilalkayy.hashnode.dev/building-a-serverless-aws-lambda-function-in-nodejs-a-step-by-step-guide) — Bilal Khan's step-by-step Lambda guide. (summary from the issue)

### Code and tools

- [Garph 0.5: A Fullstack GraphQL Framework for TypeScript](https://garph.dev/) — Step CI's GraphQL framework that gives end-to-end types without code generation. (summary from the issue)
- [sqs-consumer](https://github.com/bbc/sqs-consumer) — The BBC's library for SQS-based apps where you only write an async message handler. (summary from the issue)
- [htmlparser2 9.0](https://github.com/fb55/htmlparser2) — A fast, forgiving HTML and XML parser for Node and browsers that can fire callbacks or build a DOM. (summary from the issue)
- [Knip](https://github.com/webpro/knip) — Finds unused files, dependencies and exports in TypeScript projects. (summary from the issue)
- [eslint-plugin-check-file](https://github.com/DukeLuo/eslint-plugin-check-file) — ESLint rules for consistent file and folder naming. (summary from the issue)
- [cRonstrue](https://github.com/bradymholt/cronstrue) — Turns cron expressions into human-readable descriptions, with no dependencies. (summary from the issue)
- [TestCafe 2.6 release](https://github.com/DevExpress/testcafe/releases/tag/v2.6.0) — Release of the end-to-end web testing tool. (summary from the issue)

## Packages and tools

- [Deopt Explorer](https://marketplace.visualstudio.com/items?itemName=rbuckton.deoptexplorer-vscode) — VS Code extension for analysing V8 trace logs. · area: observability
- [Fastify](https://www.npmjs.com/package/fastify) — Web framework, now with a print book. · area: web-frameworks
- [jest](https://www.npmjs.com/package/jest) — Test framework; article covers avoiding state leaks. · area: testing
- [Garph](https://github.com/stepci/garph) — Fullstack GraphQL framework for TypeScript; 0.5 released. · area: web-frameworks
- [sqs-consumer](https://github.com/bbc/sqs-consumer) — Boilerplate-free Amazon SQS message processing. · area: messaging-queues
- [htmlparser2](https://github.com/fb55/htmlparser2) — Fast HTML and XML parser; 9.0 released. · area: utilities
- [Knip](https://github.com/webpro/knip) — Finds unused files, dependencies and exports. · area: build-tooling
- [eslint-plugin-check-file](https://github.com/DukeLuo/eslint-plugin-check-file) — Enforces file and folder naming conventions. · area: build-tooling
- [cRonstrue](https://github.com/bradymholt/cronstrue) — Converts cron expressions to readable text. · area: utilities
- [Jasmine](https://github.com/jasmine/jasmine) — Testing framework; 5.0 adds parallel execution in Node. · area: testing
- [TestCafe](https://github.com/DevExpress/testcafe) — End-to-end testing; 2.6 released. · area: testing
- [The Lounge](https://github.com/thelounge/thelounge) — Web-based IRC client; 4.4 released. · area: utilities
- [lmdb-js](https://github.com/kriszyp/lmdb-js) — LMDB key-value store wrapper; 2.8 released. · area: databases-orms
- [zip-it-and-ship-it](https://github.com/netlify/zip-it-and-ship-it) — Prepares Node Lambda functions; 9.5 released. · area: devops-infra
- [nodeenv](https://github.com/ekalinin/nodeenv) — Creates isolated Node environments; 1.8 released. · area: cli-terminal
- [exiftool-vendored.js](https://github.com/photostructure/exiftool-vendored.js) — Cross-platform ExifTool access; 22.0 released. · area: utilities
- [mongodb](https://github.com/mongodb/node-mongodb-native) — Official MongoDB driver; 5.5 released. · area: databases-orms

## Worth learning next

- Reading V8 deoptimization and inline cache data to fix slow hot paths in Node services.
- Consumer patterns for SQS in Node: visibility timeouts, batching and idempotent handlers.

## Source

- Issue on the web: https://nodeweekly.com/issues/486
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/18824f2749128759)
