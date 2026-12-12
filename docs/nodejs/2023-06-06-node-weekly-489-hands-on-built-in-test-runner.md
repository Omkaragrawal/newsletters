---
title: "Node Weekly #489: Hands on with Node's new built-in test runner"
source: "Node Weekly"
date: 2023-06-06
topic: nodejs
tags: [node-weekly, test-runner, node-modules, supply-chain-security, opentelemetry]
link: "https://nodeweekly.com/issues/489"
gmail_thread: "18891583a2c02848"
---

## Summary

This issue opens with qnm, a CLI for poking around `node_modules`, and a hands-on guide to Node's built-in test runner (stable since Node 20), plus pieces on writing custom test reporters. In brief: Node turns 14, Node 19 reaches end of life, a research paper on limiting package capabilities at runtime, and Bun bundler macros. Tools include bundlejs, prisma-lint, copy-paste, the Actio backend framework and DTO Classes, with releases of the MongoDB driver, Meilisearch JS, Middy, dnt, TestCafe and Prisma.

## Key takeaways

- Node's built-in test runner (`node:test`) is stable as of Node 20, so small projects can drop a third-party test framework; custom reporters are supported.
- Node.js 19 reached end of life on June 1, 2023 and gets no more updates; move to 18 LTS or 20.
- qnm shows which modules in `node_modules` take the most space, with fuzzy search; npkill helps clear old `node_modules` folders.
- Runtime capability restriction for packages is an active research area for supply-chain defence.
- The Node MongoDB driver 5.6 adds Node 20 support, and Meilisearch JS 0.33 supports Meilisearch 1.2.
- bundlejs shows the bundled, minified and compressed size of npm packages in the browser before you add them.

## Links

- [qnm: A CLI Tool to Look Into node_modules](https://github.com/ranyitz/qnm) — Ran Yitzhaki's CLI for exploring installed modules with fuzzy search and seeing which ones use the most disk space. (summary from the issue)
- [npkill](https://npkill.js.org/) — A tool for finding and deleting old `node_modules` folders to free space. (summary from the issue)
- [Hands On with Node's Built-In Test Runner](https://www.sonarsource.com/blog/node-js-test-runner/) — Phil Nash builds a complete example with the test runner that became stable in Node 20. (summary from the issue)
- [Primer on the built-in Node.js test runner](https://blog.endpts.io/primer-on-the-built-in-node-js-test-runner) — A thorough walk-through of the built-in test runner's features. (summary from the issue)
- [Writing a Node.js test reporter](https://www.nearform.com/blog/writing-a-node-js-test-reporter/) — Rômulo Vitoi of NearForm shows how to build a custom reporter for the Node test runner. (summary from the issue)

### In brief

- [Node.js turns 14](https://twitter.com/nodejs/status/1662130000987062274) — The project marked 14 years since the first release on May 27, 2009. (summary from the issue)
- [Node.js end-of-life releases](https://github.com/nodejs/Release#end-of-life-releases) — The release schedule table showing Node 19 reached end of life on June 1. (summary from the issue)
- [You Can Run But You Can't Hide: Runtime Protection Against Malicious Package Updates for Node.js](https://arxiv.org/abs/2305.19760) — Ohm, Pohl and Boes propose automatically limiting what packages can do at runtime to blunt malicious updates. (summary from the issue)
- [Bun bundler macros](https://bun.sh/blog/bun-macros) — Bun's new bundler gains a macro feature that runs functions at bundle time. (summary from the issue)
- [MDN regular expressions reference updates](https://developer.mozilla.org/en-US/blog/regular-expressions-reference-updates/) — MDN has substantially reworked its JavaScript regular expression reference pages. (summary from the issue)

### Videos

- [How to Deploy a Node App on to AWS Elastic Beanstalk](https://www.youtube.com/watch?v=dWfng4qJYMU) — Digital Cloud's video walk-through of deploying a Node app with Elastic Beanstalk. (summary from the issue)
- [How to Set Up OpenTelemetry for Full-Stack JS Dev](https://newrelic.com/blog/how-to-relic/opentelemetry-full-stack-javascript) — Zameer Fouzan sets up OpenTelemetry across a JavaScript stack and exports the data to New Relic. (summary from the issue)

### Code and tools

- [bundlejs: npm Package Bundle Size Checker](https://bundlejs.com/) — Okiki Ojo's browser tool that bundles, minifies and compresses packages to show their size impact. (summary from the issue)
- [prisma-lint](https://github.com/loop-payments/prisma-lint) — Loop Payments' linter that keeps Prisma schema files consistent and checks for proper indices. (summary from the issue)
- [copy-paste](https://github.com/xavi-/node-copy-paste) — Cross-platform clipboard copy and paste that wraps each OS's clipboard utilities. (summary from the issue)
- [Actio](https://github.com/crufters/actio) — A backend framework that blurs microservices and monoliths, with built-in auth, upload, config and payment services. (summary from the issue)
- [DTO Classes](https://github.com/rsinger86/dto-classes) — Robert Singer's TypeScript library for class-based data transfer object schemas with validation and serialization. (summary from the issue)
- [Node MongoDB driver 5.6.0 release](https://github.com/mongodb/node-mongodb-native/releases/tag/v5.6.0) — Release notes for the MongoDB driver version that adds Node 20 support. (summary from the issue)
- [meilisearch-js 0.33.0 release](https://github.com/meilisearch/meilisearch-js/releases/tag/v0.33.0) — Release notes for the JavaScript client version supporting Meilisearch 1.2. (summary from the issue)

## Packages and tools

- [qnm](https://github.com/ranyitz/qnm) — CLI to inspect `node_modules` with fuzzy search and size info · area: cli-terminal
- [npkill](https://npkill.js.org/) — Finds and removes `node_modules` folders to reclaim disk space · area: cli-terminal
- [bundlejs](https://bundlejs.com/) — Online bundle size checker for npm packages · area: build-tooling
- [prisma-lint](https://github.com/loop-payments/prisma-lint) — Linter for Prisma schema files · area: databases-orms
- [copy-paste](https://github.com/xavi-/node-copy-paste) — Cross-platform clipboard access from Node · area: utilities
- [Actio](https://github.com/crufters/actio) — Backend framework mixing microservice and monolith styles with built-in services · area: web-frameworks
- [dto-classes](https://github.com/rsinger86/dto-classes) — Class-based DTO schemas with validation and serialization for TypeScript · area: data-validation
- [mongodb](https://github.com/mongodb/node-mongodb-native) — Official MongoDB driver; 5.6 adds Node 20 support · area: databases-orms
- [meilisearch](https://github.com/meilisearch/meilisearch-js) — Meilisearch JavaScript client; 0.33 supports Meilisearch 1.2 · area: databases-orms
- [Middy](https://github.com/middyjs/middy) — Middleware engine for AWS Lambda in Node; 4.5 released · area: devops-infra
- [npm-publish](https://github.com/JS-DevTools/npm-publish) — GitHub Action for publishing packages to npm; 2.2 released · area: devops-infra
- [dnt](https://github.com/denoland/dnt) — Deno to Node Transform, builds npm packages from Deno code; 0.37 released · area: build-tooling
- [TestCafe](https://github.com/DevExpress/testcafe) — End-to-end web testing with Node; 2.6.2 released · area: testing
- [Prisma](https://github.com/prisma/prisma) — TypeScript ORM; 4.15 released · area: databases-orms
- [Bun](https://bun.sh/) — JavaScript runtime and bundler; the bundler adds macros · area: runtime

## Worth learning next

- Migrate a small project's tests to `node:test` and write a custom reporter for CI output.
- Look at runtime permission or capability limits (such as Node's permission model) as a supply-chain defence.
- Instrument a Node service with OpenTelemetry end to end.

## Source

- Issue on the web: https://nodeweekly.com/issues/489
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/18891583a2c02848)
