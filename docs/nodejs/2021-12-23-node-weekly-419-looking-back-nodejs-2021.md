---
title: "Node Weekly #419: Looking back at Node.js in 2021"
source: "Node Weekly"
date: 2021-12-23
topic: nodejs
tags: [node-weekly, year-in-review, testing, error-handling, worker-threads]
link: "https://nodeweekly.com/issues/419"
gmail_thread: "17de70537c52e3c2"
---

## Summary

The final issue of 2021 collects the most popular items of the year, from the Hacker News debate on why Node is disliked and framework-choice guidelines to testing principles, error handling and logging guides. It also revisits Corepack in Node 16.9.0, garbage collection, Deno's status, Rust integration and worker threads, before a break until January 13, 2022.

## Key takeaways

- Testing was a big theme: Yoni Goldberg's BASIC principles and the 40+ integration-test best practices repo were among the year's most read.
- Error handling and logging guides (Honeybadger and AppSignal) are worth keeping as references.
- Node 16.9.0's Corepack, for managing Yarn and pnpm versions, was a headline feature of the year.
- Choose frameworks by asking the right questions rather than following popularity.
- Worker threads and Rust add-ons are the two main routes for CPU-heavy work in Node.
- Node Weekly returned on January 13, 2022.

## Links

### The best of Node Weekly in 2021

- [Ask HN: Why is Node.js 'Hated' So Much?](https://news.ycombinator.com/item?id=28728591) — October's Hacker News thread on criticism of Node. (summary from the issue)
- [Guidelines for Choosing a Node.js Framework](https://simonplend.com/guidelines-for-choosing-a-node-js-framework/) — Simon Plenderleith's factors to weigh when choosing a framework. (summary from the issue)
- [Writing Clean JavaScript Tests with the BASIC Principles](https://yonigoldberg.medium.com/fighting-javascript-tests-complexity-with-the-basic-principles-87b7622eac9a) — Five principles for simpler JavaScript and Node test suites. (summary from the issue)
- [NestJS Explained in 100 Seconds](https://www.youtube.com/watch?v=0M8AYU_hPas) — Fireship's short overview of Nest's concepts. (summary from the issue)
- [A Comprehensive Guide to Error Handling in Node](https://www.honeybadger.io/blog/errors-nodejs/) — How errors and exceptions arise in Node and how to handle them. (summary from the issue)
- [40+ Node.js Integration Test Best Practices](https://github.com/testjavascript/nodejs-integration-tests-best-practices) — Component and integration test patterns with a demo app. (summary from the issue)
- [Using Google Drive as a CMS](https://css-tricks.com/using-google-drive-as-a-cms/) — Storing site content in Google Drive and rendering it with Node. (summary from the issue)
- [Tasuku: A Minimal Task Runner for Node](https://github.com/privatenumber/tasuku) — Runs small tasks in order with terminal progress. (summary from the issue)
- [Node v16.9.0 (Current) Released](https://nodejs.org/en/blog/release/v16.9.0/) — The release that introduced experimental Corepack. (summary from the issue)
- [Best Practices for Logging in Node](https://blog.appsignal.com/2021/09/01/best-practices-for-logging-in-nodejs.html) — Tips on sensitive data, clear messages and log levels. (summary from the issue)
- [Common npm Mistakes Every Developer Should Avoid](https://blog.bitsrc.io/common-npm-mistakes-every-developer-should-avoid-60ab0642d8f9) — Pitfalls in dependency management and publishing. (summary from the issue)
- [Node.js Garbage Collection Explained](https://blog.risingstack.com/node-js-at-scale-node-js-garbage-collection/) — Illustrated guide to GC and memory management in Node. (summary from the issue)
- [Is Deno Still a Thing?](https://blog.bitsrc.io/is-deno-still-a-thing-a-look-at-the-status-of-the-node-killer-884d47981d09) — A light look at Deno's status and growth in 2021. (summary from the issue)
- [Supercharging Node with Rust](https://yieldcode.blog/supercharge-nodejs-with-rust/) — A basic introduction to calling Rust from Node. (summary from the issue)
- [Running CPU-Bound Tasks in Node with Worker Threads](https://yarin.dev/nodejs-cpu-bound-tasks-worker-threads/) — Moving CPU-heavy work off the main thread with worker threads. (summary from the issue)

## Packages and tools

- [@nestjs/core](https://www.npmjs.com/package/@nestjs/core) — Nest server framework. · area: web-frameworks
- [jest](https://www.npmjs.com/package/jest) — Test runner used in the integration-test examples. · area: testing
- [tasuku](https://github.com/privatenumber/tasuku) — Minimal task runner. · area: cli-terminal
- [Node.js](https://nodejs.org/) — Runtime; 16.9.0 introduced Corepack. · area: runtime
- [corepack](https://www.npmjs.com/package/corepack) — Package manager version manager. · area: build-tooling
- [Deno](https://blog.bitsrc.io/is-deno-still-a-thing-a-look-at-the-status-of-the-node-killer-884d47981d09) — Alternative JavaScript runtime. · area: runtime
- [neon-cli](https://www.npmjs.com/package/neon-cli) — Rust native modules for Node. · area: runtime

## Worth learning next

- Revisit the integration-testing best practices and apply a few to an existing service.
- Pick one CPU-bound path in a service and benchmark worker threads against a Rust add-on.

## Source

- Issue on the web: https://nodeweekly.com/issues/419
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17de70537c52e3c2)
