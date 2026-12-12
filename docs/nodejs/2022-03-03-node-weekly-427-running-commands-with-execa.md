---
title: "Node Weekly #427: Using 'execa' to run other processes"
source: "Node Weekly"
date: 2022-03-03
topic: nodejs
tags: [node-weekly, child-processes, rust, deno, job-queues]
link: "https://nodeweekly.com/issues/427"
gmail_thread: "17f51895b2041ec5"
---

## Summary

The lead tutorial explains running external commands with execa instead of raw child_process, and Red Hat and IBM published their opinionated Node.js reference architecture. Also featured: a free book mapping JavaScript workflows to Rust, dnt for publishing Deno modules to npm, and a mix of tools including pg-boss, Hygen and ts-node 10.6.

## Key takeaways

- execa wraps child_process with promises, better errors and cross-platform handling, making it easier to run external commands from Node.
- The Red Hat and IBM Node.js reference architecture documents how their teams build Node services; the latest part covers code coverage.
- dnt converts a Deno module into an npm package with shims, so one codebase can target both runtimes.
- pg-boss 7.2 uses Postgres features (such as SKIP LOCKED) to run background jobs safely without a separate queue server.
- Error cause (new Error(msg, { cause })) keeps the original error when rethrowing, which helps debugging.
- MongoDB-to-Postgres migrations and profiling Next.js with Parca are covered as case studies.

## Links

- [Running Commands with execa in Node](https://blog.logrocket.com/running-commands-with-execa-in-node-js/) — Simon Plenderleith's tutorial on running processes with execa and why it beats plain child_process. (summary from the issue)
- [Red Hat and IBM's Node.js Reference Architecture](https://github.com/nodeshift/nodejs-reference-architecture) — Opinionated guide to how Red Hat and IBM teams use Node in practice. (summary from the issue)
- [Node.js Reference Architecture, Part 7: Code coverage](https://developers.redhat.com/articles/2022/03/02/introduction-nodejs-reference-architecture-part-7-code-coverage) — Latest part of the blog series, focused on code coverage. (summary from the issue)
- [From JavaScript to Rust (PDF)](https://github.com/vinodotdev/node-to-rust/releases/download/v1/from-javascript-to-rust.pdf) — Jarrod Overson's free book mapping common JavaScript workflows to Rust. (summary from the issue)
- [node-to-rust source](https://github.com/vinodotdev/node-to-rust/) — Source repository for the book. (summary from the issue)

### In brief

- [N|Solid 4.7.0](https://nodesource.com/blog/announcing-NSolid-v4.7.0) — New release of NodeSource's enterprise Node runtime. (summary from the issue)
- [Importing an ES6 Module over HTTP/HTTPS in Node.js](https://itnext.io/importing-an-es6-modules-over-http-https-in-a-node-js-225ffba8c3fc) — David Herron tries Node's experimental HTTPS module loading. (summary from the issue)
- [Implementing Node.js URL Parser in WebAssembly with Rust](https://www.yagiz.co/implementing-node-js-url-parser-in-webassembly-with-rust/) — A Masters project rebuilding Node's URL parser in Rust behind a WebAssembly bridge. (summary from the issue)

### Articles

- [Understanding the Dependencies Inside Your package.json](https://nodesource.com/blog/understanding-dependencies-inside-your-packagejson) — NodeSource explains each dependency-related key in package.json. (summary from the issue)
- [Migrating a Node.js App's Database From MongoDB to Postgres](https://www.endpointdev.com/blog/2022/02/migrating-mongodb-to-postgresql/) — Case study of moving a Node app from MongoDB to Postgres. (summary from the issue)
- [Profiling Next.js Apps with Parca](https://www.polarsignals.com/blog/posts/2022/03/02/profiling-nextjs-app-with-parca/) — Shows continuous profiling of a Next.js app using Parca. (summary from the issue)

### Code & Tools

- [Oclif 2.5](https://oclif.io/) — Heroku's framework for building CLIs, from simple flags to many subcommands. (summary from the issue)
- [Oclif on GitHub](https://github.com/oclif/oclif) — Source repository for Oclif. (summary from the issue)
- [dnt: Deno-to-Node Package Transformation Tool](https://github.com/denoland/dnt) — Turns a Deno module into an npm package, adding shims for Deno APIs. (summary from the issue)
- [Hygen](https://github.com/jondot/hygen) — Code generator for anything from small ad-hoc generators to full scaffolds. (summary from the issue)
- [Nohm 3.0](https://github.com/maritz/nohm) — ORM-like layer for modelling relational-style data in Redis. (summary from the issue)
- [pg-boss 7.2.0](https://github.com/timgit/pg-boss) — Job queue built on Postgres features for safe background job execution. (summary from the issue)
- [Fiber 2.28.0](https://github.com/gofiber/fiber) — Express-inspired web framework for Go, for developers working across languages. (summary from the issue)
- [ts-node 10.6.0](https://github.com/TypeStrong/ts-node/releases/tag/v10.6.0) — Release of the tool that runs TypeScript directly in Node and in a REPL. (summary from the issue)

### ICYMI

- [Publish private npm packages with GitHub Package Registry](https://adevait.com/software/publish-private-npm-packages-with-github-package-registry) — Tutorial on publishing a private npm package through GitHub's registry. (summary from the issue)
- [Build a minimalist real-time chat app using Node.js and WebSocket](https://blog.bitsrc.io/build-a-minimalist-real-time-chat-app-using-node-js-and-websocket-c70aecbaba3c) — Walkthrough of a small WebSocket chat app in Node. (summary from the issue)
- [Power up your Node.js debugging and error handling with the new error cause feature](https://medium.com/ovrsea/power-up-your-node-js-debugging-and-error-handling-with-the-new-error-cause-feature-4136c563126a) — Quick look at using error cause to keep error chains. (summary from the issue)
- [How we reduced our Node.js monorepo build time by 70%](https://dev.to/scopsy/how-we-reduced-our-nodejs-monorepo-build-time-by-70-3oma) — A team explains how it cut monorepo build times by up to 70%. (summary from the issue)

## Packages and tools

- [execa](https://www.npmjs.com/package/execa) — Better child_process for running external commands. · area: utilities
- [N|Solid](https://nodesource.com/blog/announcing-NSolid-v4.7.0) — NodeSource's enterprise Node runtime; 4.7.0 released. · area: observability
- [Parca](https://www.polarsignals.com/blog/posts/2022/03/02/profiling-nextjs-app-with-parca/) — Continuous profiling tool used on a Next.js app. · area: observability
- [oclif](https://github.com/oclif/oclif) — CLI framework; 2.5 released. · area: cli-terminal
- [dnt](https://github.com/denoland/dnt) — Deno-to-npm package build tool. · area: build-tooling
- [hygen](https://github.com/jondot/hygen) — Scalable code generator. · area: build-tooling
- [nohm](https://github.com/maritz/nohm) — Redis object mapper; 3.0 released. · area: databases-orms
- [pg-boss](https://github.com/timgit/pg-boss) — Postgres-backed job queue; 7.2.0 released. · area: messaging-queues
- [Fiber](https://github.com/gofiber/fiber) — Express-inspired Go web framework; 2.28.0. · area: web-frameworks
- [ts-node](https://github.com/TypeStrong/ts-node) — TypeScript execution and REPL for Node; 10.6.0 released. · area: build-tooling

## Worth learning next

- Using Postgres as a job queue with SKIP LOCKED, and when to move to Redis or a broker.
- Publishing one library to both Deno and npm with dnt.
- Error cause and structured error chains in Node services.

## Source

- Issue on the web: https://nodeweekly.com/issues/427
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17f51895b2041ec5)
