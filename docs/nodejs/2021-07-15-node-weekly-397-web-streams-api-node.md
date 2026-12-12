---
title: "Node Weekly #397: The Web Streams API comes to Node"
source: "Node Weekly"
date: 2021-07-15
topic: nodejs
tags: [node-weekly, web-streams, mongodb, express, api-mocking]
link: "https://nodeweekly.com/issues/397"
gmail_thread: "17aaae48dca59be9"
---

## Summary

Node 16.5.0 adds experimental support for the Web Streams API through stream/web, the headline of this issue. It also features a TypeScript Express starter generator, a look at how Node loads its built-in modules, and the MongoDB Node driver 4.0, which completes its move to TypeScript.

## Key takeaways

- Node 16.5.0 ships experimental Web Streams (`stream/web`), npm 7.19.1 and a V8 update.
- node.new opens a StackBlitz sandbox with a Node app in the browser, useful for quick experiments.
- MongoDB's official Node driver 4.0 is written in TypeScript and supports MongoDB 5.0 features; check the change log before upgrading.
- Mock Service Worker intercepts outgoing requests in both browser and Node, with Express-style route handlers for mocks.
- Joyee Cheung explains how Node finds and loads its JavaScript internals, and how to modify them.
- fzstd decompresses Zstandard in pure JavaScript; fuzzball does fuzzy string matching (GPL licensed).

## Links

### Top stories

- [A TypeScript Express Starter App](https://github.com/ljlm0402/typescript-express-starter) — A generator for REST API boilerplate with sub-templates for several ORMs and query builders. (summary from the issue)
- [Node v16.5.0 (Current) Released](https://nodejs.org/en/blog/release/v16.5.0/) — Adds experimental Web Streams API support via stream/web, plus npm 7.19.1 and a V8 bump. (summary from the issue)

### In brief

- [node.new](https://node.new/) — Typing this address opens a StackBlitz sandbox for building a simple Node app in the browser. (summary from the issue)
- [Next.js passes 70,000 GitHub stars](https://twitter.com/vercel/status/1415049087922184196) — Vercel's announcement that Next.js reached 70k stars. (summary from the issue)
- [Managing Node.js Docker Images in GitHub Packages with GitHub Actions](https://snyk.io/blog/managing-node-js-docker-images-in-github-packages-using-github-actions/) — Liran Tal shows how to publish Node projects as Docker images to the GitHub container registry from CI. (summary from the issue)
- [How Does Node Load Its Built-In/Native Modules?](https://joyeecheung.github.io/blog/2021/07/06/how-does-node-js-load-its-builtins-native-modules/) — Joyee Cheung explains how Node locates and loads its JavaScript internals and how you can edit them. (summary from the issue)
- [Using Redis with Node.js](https://www.sitepoint.com/using-redis-node-js/) — An introduction to using Redis from Node for caching and messaging. (summary from the issue)

### Code and tools

- [Fuzzball: Fuzzy String Matching Library](https://github.com/nol13/fuzzball.js) — Matches typed input against indexed strings when they don't match exactly; GPL licensed, with a web demo. (summary from the issue)
- [The Official MongoDB Node.js Driver v4.0](https://github.com/mongodb/node-mongodb-native/blob/4.0/docs/CHANGES_4.0.0.md) — Change log for the major driver release that completes the TypeScript rewrite and adds MongoDB 5.0 features. (summary from the issue)
- [Mock Service Worker](https://mswjs.io/) — API mocking library for browser and Node that intercepts requests using Express-like routes. (summary from the issue)
- [new-tailwind-app](https://github.com/msaaddev/new-tailwind-app) — CLI that generates Tailwind starter projects, optionally on Next.js, React, Gatsby or Vue, with Prettier set up. (summary from the issue)
- [fzstd](https://github.com/101arrowz/fzstd) — High-performance Zstandard decompression in pure JavaScript. (summary from the issue)
- [node-html-parser 4.1.0](https://github.com/taoqf/node-html-parser) — Fast HTML parser that adds basic element querying. (summary from the issue)
- [Johnny Five 2.1](https://github.com/rwaldron/johnny-five) — JavaScript framework for robotics and IoT hardware, now at 2.1. (summary from the issue)
- [lily](https://github.com/jcubic/lily) — A small command-line options parser modelled on yargs. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 16.5.0 adds experimental Web Streams via stream/web. · area: runtime
- [typescript-express-starter](https://github.com/ljlm0402/typescript-express-starter) — Generator for TypeScript Express REST APIs. · area: web-frameworks
- [node.new](https://node.new/) — StackBlitz shortcut for an in-browser Node sandbox. · area: devops-infra
- [Next.js](https://www.npmjs.com/package/next) — React framework that passed 70k GitHub stars. · area: frontend-ui
- [GitHub Actions](https://github.com/features/actions) — CI used to publish Node Docker images to GitHub Packages. · area: devops-infra
- [redis](https://www.npmjs.com/package/redis) — Redis client for Node. · area: databases-orms
- [fuzzball](https://github.com/nol13/fuzzball.js) — Fuzzy string matching. · area: utilities
- [mongodb](https://github.com/mongodb/node-mongodb-native) — Official MongoDB driver; 4.0 is a TypeScript rewrite with MongoDB 5.0 support. · area: databases-orms
- [msw](https://mswjs.io/) — Mock Service Worker for API mocking in browser and Node. · area: testing
- [new-tailwind-app](https://github.com/msaaddev/new-tailwind-app) — Tailwind project generator CLI. · area: frontend-ui
- [fzstd](https://github.com/101arrowz/fzstd) — Pure-JS Zstandard decompression. · area: utilities
- [node-html-parser](https://github.com/taoqf/node-html-parser) — Fast HTML parser; 4.1.0 adds element queries. · area: utilities
- [johnny-five](https://github.com/rwaldron/johnny-five) — Robotics and IoT framework; 2.1. · area: utilities
- [lily](https://github.com/jcubic/lily) — Lightweight options parser. · area: cli-terminal

## Worth learning next

- Web Streams versus Node streams, and how to convert between them.
- Request mocking in integration tests with Mock Service Worker.

## Source

- Issue on the web: https://nodeweekly.com/issues/397
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17aaae48dca59be9)
