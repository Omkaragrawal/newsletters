---
title: "Node Weekly #368: Spelunking Node's event loop"
source: "Node Weekly"
date: 2020-12-10
topic: nodejs
tags: [node-weekly, event-loop, nodejs-releases, validation, browser-automation]
link: "https://nodeweekly.com/issues/368"
gmail_thread: "1764d9876cfeb31a"
---

## Summary

Trevor Norris explains event loop utilization, a metric for how busy the event loop really is, and Node 15.4.0 adds abort signals for child processes and readable streams plus an experimental BroadcastChannel. npm 7.1.0 adds `npm set-script`. Tutorials cover Express request validation, OpenFaaS, Puppeteer vs Selenium vs Playwright speed and Docker, and tools include cfonts, NodeSource arm64 builds, htmlparser2 6.0, node-oracledb 5.1 and pg-listen.

## Key takeaways

- Event loop utilization (ELU) measures the share of time the loop is active, a better load signal than lag alone.
- Node 15.4.0 adds AbortSignal support to `child_process` and readable streams and a very experimental BroadcastChannel for worker threads.
- npm 7.1.0 adds `npm set-script` and an interactive subshell for `npm exec`.
- Puppeteer, Selenium and Playwright differ in microbenchmarks but perform about the same on real-world tasks.
- NodeSource now ships arm64 Node binaries for CentOS, RHEL, Fedora, Amazon Linux and CloudLinux.
- pg-listen turns Postgres LISTEN/NOTIFY into a lightweight message broker for Node.

## Links

- [An Introduction to Event Loop Utilization](https://nodesource.com/blog/event-loop-utilization-nodejs) — Trevor Norris's technical look at measuring what the event loop does. (summary from the issue)
- [Node v15.4.0 (Current) Released](https://nodejs.org/en/blog/release/v15.4.0/) — Abort signals for child_process and readable streams, an ICU update and experimental BroadcastChannel. (summary from the issue)
- [How to Handle Request Validation in Your Express API](https://simonplend.com/how-to-handle-request-validation-in-your-express-api/) — Simon Plenderleith on choosing a validation approach for Express and avoiding messy custom code. (summary from the issue)
- [npm v7.1.0 Released with Two Small New Features](https://blog.npmjs.org/post/636604708661886976/release-v710) — Adds `npm set-script` and an interactive `npm exec` subshell. (summary from the issue)

### Tutorials and Stories

- [Serverless Node.js You Can Run Anywhere](https://www.openfaas.com/blog/serverless-nodejs/) — Alex Ellis runs Node functions and Express apps on self-hostable OpenFaaS. (summary from the issue)
- [Automatically Generating Social Share Images Serverlessly](https://www.ryanfiller.com/blog/automatic-social-share-images/) — Generating share images with Netlify Functions. (summary from the issue)
- [Puppeteer vs Selenium vs Playwright, A Browser Automation Speed Comparison](https://blog.checklyhq.com/puppeteer-vs-selenium-vs-playwright-speed-comparison/) — Checkly's benchmarks find real-world speeds roughly equal. (summary from the issue)
- [How to Make Your Code Reviewer 'Fall in Love with You'](https://mtlynch.io/code-review-love/) — Michael Lynch's advice for making code reviews go well. (summary from the issue)
- [What's New in Mongoose 5.11: Custom Casting for Paths](http://thecodebarbarian.com/whats-new-in-mongoose-5-11-custom-casting-for-paths.html) — Valeri Karpov on per-path custom casting. (summary from the issue)
- [10 git Aliases for a Faster Workflow](https://snyk.io/blog/10-git-aliases-for-faster-and-productive-git-workflow/) — Ten aliases for everyday git work. (summary from the issue)
- [How to Use Docker with Node, A Step-by-Step Tutorial](https://geshan.com.np/blog/2020/11/nodejs-with-docker/) — Containerising a Node app step by step. (summary from the issue)

### Code and Tools

- [cfonts](https://github.com/dominikwilkowski/cfonts) — Large, striking text banners in the terminal. (summary from the issue)
- [NodeSource Brings arm64 Support to its Node Binary Distributions](https://nodesource.com/blog/arm64-support-Node.js-binary-distributions) — arm64 Node builds for several Linux distributions. (summary from the issue)
- [htmlparser2 6.0.0](https://github.com/fb55/htmlparser2) — Forgiving, callback-based HTML and XML parser that can also build a DOM. (summary from the issue)
- [htmlparser2 live demo](https://astexplorer.net/#/2AmVrGuGVJ) — AST Explorer demo of htmlparser2 output. (summary from the issue)
- [node-oracledb 5.1](https://blogs.oracle.com/opal/faster-json-with-node-oracledb-51-and-oracle-database-21s-new-oson-storage-format) — Oracle on node-oracledb 5.1 and faster JSON with Oracle 21c's OSON format. (summary from the issue)
- [pg-listen](https://github.com/andywer/pg-listen) — Postgres LISTEN and NOTIFY for Node apps. (summary from the issue)
- [Rollpkg](https://github.com/rafgraph/rollpkg) — Builds packages with Rollup and TypeScript. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 15.4.0 adds abort signals and experimental BroadcastChannel. · area: runtime
- [npm](https://www.npmjs.com/package/npm) — Package manager; 7.1.0 adds set-script. · area: build-tooling
- [express](https://www.npmjs.com/package/express) — Web framework; request validation patterns. · area: web-frameworks
- [OpenFaaS](https://www.openfaas.com/blog/serverless-nodejs/) — Self-hostable functions platform. · area: devops-infra
- [puppeteer](https://www.npmjs.com/package/puppeteer) — Headless Chrome automation, benchmarked. · area: testing
- [selenium-webdriver](https://www.npmjs.com/package/selenium-webdriver) — Selenium bindings, benchmarked. · area: testing
- [playwright](https://www.npmjs.com/package/playwright) — Cross-browser automation, benchmarked. · area: testing
- [mongoose](https://www.npmjs.com/package/mongoose) — MongoDB ODM; 5.11 adds custom casting for paths. · area: databases-orms
- [cfonts](https://github.com/dominikwilkowski/cfonts) — Terminal text banners. · area: cli-terminal
- [NodeSource distributions](https://nodesource.com/blog/arm64-support-Node.js-binary-distributions) — Node binary packages; now arm64. · area: devops-infra
- [htmlparser2](https://github.com/fb55/htmlparser2) — HTML and XML parser; 6.0.0. · area: utilities
- [oracledb](https://github.com/oracle/node-oracledb) — Oracle driver; 5.1 adds OSON JSON support. · area: databases-orms
- [pg-listen](https://github.com/andywer/pg-listen) — Postgres notifications. · area: messaging-queues
- [rollpkg](https://github.com/rafgraph/rollpkg) — Rollup and TypeScript package builder. · area: build-tooling

## Worth learning next

- Using `performance.eventLoopUtilization()` for autoscaling and health checks.
- Schema-based request validation in Express with JSON Schema or zod-style libraries.

## Source

- Issue on the web: https://nodeweekly.com/issues/368
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1764d9876cfeb31a)
