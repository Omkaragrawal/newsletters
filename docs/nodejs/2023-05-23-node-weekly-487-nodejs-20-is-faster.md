---
title: "Node Weekly #487: Node.js 20 is fast(er)"
source: "Node Weekly"
date: 2023-05-23
topic: nodejs
tags: [node-weekly, performance, benchmarks, supply-chain-security, sql]
link: "https://nodeweekly.com/issues/487"
gmail_thread: "1884955192186582"
---

## Summary

Rafael Gonzaga's benchmarks of Node 20 against 18.16 and 16.20 on a typical EC2 instance show Node 20 is faster, and Bun 0.6 adds a built-in bundler, minifier, standalone executables and better Node compatibility. Other stories cover leaner Node container images with UBI and Podman, three more Node APIs on Cloudflare Workers, the TurkoRat infostealer found in npm, visual regression testing with Playwright and Server-Sent Events. Tools include better-sqlite3 8.4, the ts-sql-query type-safe builder, Joplin and HyperExpress on uWebSockets.js.

## Key takeaways

- Node 20 beat Node 18.16 and 16.20 in most of Nearform's benchmarks, so upgrading can bring free performance.
- Bun 0.6 adds `bun build` (bundler and minifier) and can produce standalone executables.
- Red Hat's Universal Base Images with Podman can produce smaller Node container images.
- ReversingLabs found the TurkoRat infostealer hidden in npm packages; keep scanning dependencies.
- Server-Sent Events push one-way real-time updates over plain HTTP without the overhead of WebSockets.
- ts-sql-query is a type-safe query builder for dynamic SQL across many databases, not an ORM.
- node-sass 9.0 is still deprecated but supports Node 20.

## Links

- [The State of Node.js Performance in 2023](https://blog.rafaelgss.dev/state-of-nodejs-performance-2023) — Rafael Gonzaga benchmarks Node 20, 18.16 and 16.20 on an EC2 instance and finds Node 20 faster. (summary from the issue)
- [Bun v0.6.0](https://bun.sh/blog/bun-v0.6.0) — Bun adds a built-in bundler and minifier, standalone executables and better Node compatibility. (summary from the issue)
- [How to Build Leaner Node Container Images with UBI and Podman](https://developers.redhat.com/articles/2023/05/17/build-lean-nodejs-container-images-ubi-and-podman) — Evan Shortiss builds smaller Node images using Red Hat's Universal Base Images and Podman. (summary from the issue)

### In brief

- [Cloudflare Workers adds node:path, Streams and StringDecoder](https://blog.cloudflare.com/workers-node-js-apis-stream-path/) — Three more Node APIs come to Cloudflare Workers. (summary from the issue)
- [RATs found hiding in the npm attic](https://www.reversinglabs.com/blog/rats-found-hiding-in-the-npm-attic) — ReversingLabs researchers find the TurkoRat infostealer among npm packages. (summary from the issue)
- [Fusion](https://fusionssg.com/) — A Node static site generator recommended by a reader. (summary from the issue)

### Articles and tutorials

- [A Guide to Visual Regression Testing with Playwright](https://lost-pixel.com/blog/post/playwright-visual-regression-testing) — Dima Ivashchuk compares Playwright screenshots to catch visual bugs. (summary from the issue)
- [Benchmarking a 'Compiled' Node vs Bun App](https://decode.sh/benchmarking-node-js-vs-bun) — Compares single-executable builds of a Node app (via pkg) and a Bun app as a rough data point. (summary from the issue)
- [Node single executable applications docs](https://nodejs.org/api/single-executable-applications.html) — Node's docs for bundling an app into one binary, referenced in the benchmark. (summary from the issue)
- [Server-Sent Events with Node](https://blog.endpts.io/server-sent-events-with-nodejs) — The endpts team explains pushing real-time server updates with SSE instead of two-way WebSockets. (summary from the issue)

### Code and tools

- [Better SQLite3 8.4](https://github.com/WiseLibs/better-sqlite3) — Joshua Wise's synchronous SQLite library with worker thread support, now on SQLite 3.42.0. (summary from the issue)
- [better-sqlite3 API docs](https://github.com/WiseLibs/better-sqlite3/blob/master/docs/api.md) — The library's API reference. (summary from the issue)
- [SQLite 3.42.0 release log](https://www.sqlite.org/releaselog/3_42_0.html) — What changed in the bundled SQLite version. (summary from the issue)
- [Why better-sqlite3 instead of node-sqlite3](https://github.com/WiseLibs/better-sqlite3#why-should-i-use-this-instead-of-node-sqlite3) — The README section arguing for its synchronous design. (summary from the issue)
- [ts-sql-query: Type-Safe SQL Query Builder](https://ts-sql-query.readthedocs.io/en/stable/) — A TypeScript-checked query builder for dynamic SQL across many databases. (summary from the issue)
- [Joplin](https://joplinapp.org/) — Laurent Cozic's open source note-taking and to-do app with desktop and mobile clients and a sync server. (summary from the issue)
- [HyperExpress 6.7](https://github.com/kartikk221/hyper-express) — A simple but fast HTTP and WebSocket server built on uWebSockets.js. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; Node 20 benchmarks faster than 18 and 16. · area: runtime
- [Bun](https://bun.sh/) — Runtime and toolkit; 0.6 adds bundler, minifier and standalone executables. · area: runtime
- [Podman](https://podman.io/) — Daemonless container engine used to build lean Node images. · area: devops-infra
- [Fusion](https://fusionssg.com/) — Node static site generator. · area: frontend-ui
- [Playwright](https://www.npmjs.com/package/playwright) — Browser testing, used for visual regression checks. · area: testing
- [pkg](https://www.npmjs.com/package/pkg) — Vercel's tool for packaging Node apps into executables. · area: build-tooling
- [better-sqlite3](https://github.com/WiseLibs/better-sqlite3) — Fast synchronous SQLite3 library; 8.4 updates to SQLite 3.42.0. · area: databases-orms
- [ts-sql-query](https://ts-sql-query.readthedocs.io/en/stable/) — Type-safe SQL query builder for TypeScript. · area: databases-orms
- [Joplin](https://github.com/laurent22/joplin) — Open source note-taking app built on Node. · area: utilities
- [hyper-express](https://github.com/kartikk221/hyper-express) — High-performance HTTP and WebSocket server on uWebSockets.js; 6.7 released. · area: web-frameworks
- [Mongoose](https://github.com/Automattic/mongoose) — MongoDB object modeling; 7.2 released. · area: databases-orms
- [node-sql-parser](https://github.com/taozhi8833998/node-sql-parser) — Parses SQL into syntax trees; 4.7 released. · area: databases-orms
- [Eta](https://github.com/eta-dev/eta) — Embedded JS template engine; 2.2 released. · area: web-frameworks
- [Ts.ED](https://github.com/tsedio/tsed) — TypeScript framework on top of Express; 7.29 released. · area: web-frameworks
- [zip-it-and-ship-it](https://github.com/netlify/zip-it-and-ship-it) — Packages Node Lambda functions; 9.6 released. · area: devops-infra
- [AdminJS](https://github.com/SoftwareBrothers/adminjs) — Admin panel for Node apps; 7.0.4 released. · area: web-frameworks
- [rimraf](https://github.com/isaacs/rimraf) — `rm -rf` for Node; 5.0.1 released. · area: utilities
- [node-sass](https://github.com/sass/node-sass) — Deprecated Sass binding; 9.0 adds Node 20 support. · area: build-tooling
- [Axios Cache Interceptor](https://github.com/arthurfiorette/axios-cache-interceptor) — Caching for Axios; 1.1 released. · area: http-networking

## Worth learning next

- Benchmarking your own service across Node versions before an upgrade, rather than relying on micro-benchmarks.
- Server-Sent Events versus WebSockets for one-way notifications from a Node backend.

## Source

- Issue on the web: https://nodeweekly.com/issues/487
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1884955192186582)
