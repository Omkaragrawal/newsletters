---
title: "Node Weekly #426: Node gains HTTPS module import support"
source: "Node Weekly"
date: 2022-02-24
topic: nodejs
tags: [node-weekly, es-modules, nodejs-releases, npm-overrides, packaging]
link: "https://nodeweekly.com/issues/426"
gmail_thread: "17f2d2d44451949e"
---

## Summary

Node 17.6.0 added experimental, flag-gated support for importing ES modules over HTTPS and bundled npm 8.5. The issue also covers Caxa for packaging Node apps as single executables, using npm overrides to patch vulnerable transitive dependencies, and Next.js 12.1 with on-demand ISR.

## Key takeaways

- Node 17.6.0 can import ES modules from https:// URLs behind an experimental flag, and ships npm 8.5.
- npm overrides in package.json let you force a safer version of a vulnerable transitive dependency without waiting for upstream fixes.
- Caxa packages a Node app into a single executable, an alternative to pkg and nexe.
- Next.js 12.1 adds on-demand incremental static regeneration (beta), automatic Jest configuration and smaller standalone builds.
- AbortSignal gives a standard way to cancel async operations in Node.
- Everynode lets AWS Lambda run any Node version from v11 onward; pm2 5.2, MongoDB driver 4.4 and Couchnode 4.0 also shipped.

## Links

- [Node v17.6.0 (Current) Released](https://nodejs.org/en/blog/release/v17.6.0/) — Release adding experimental HTTPS module imports behind a flag, npm 8.5 and bug fixes. (summary from the issue)
- [Caxa: Package Node Apps Into Executable Binaries](https://github.com/leafac/caxa) — Opinionated tool for shipping a Node app as one executable, with a comparison to pkg and nexe. (summary from the issue)
- [How to Fix Security Vulnerabilities with npm Overrides](https://medium.com/microsoftazure/how-to-fix-your-security-vulnerabilities-with-npm-override-c4b5be0ab4f6) — Shows how overrides in package.json swap in patched versions of vulnerable dependencies. (summary from the issue)
- [Next.js 12.1 Released](https://nextjs.org/blog/next-12-1) — Release with on-demand ISR in beta, automatic Jest setup and smaller standalone output. (summary from the issue)

### In brief

- [Tip for cancelling an async operation](https://twitter.com/simonplend/status/1494309000824954882) — Simon Plenderleith shows cancelling async work with Node's AbortSignal API. (summary from the issue)
- [Node.js Vulnerability Cheatsheet](https://blog.shiftleft.io/node-js-vulnerability-cheatsheet-447b0c9bdb99) — List of 25 security issues Node apps should be hardened against. (summary from the issue)
- [What's new in Playwright 1.19](https://www.youtube.com/watch?v=z0EOFvlf14U) — Video demo of new features in the browser automation library. (summary from the issue)

### Articles

- [A 3.5 Hour Nest.js Course for Beginners](https://www.youtube.com/watch?v=GHTA143_b-s) — Long screencast building a REST API in NestJS with auth and a database. (summary from the issue)
- [How to Run Every Node.js Version on AWS Lambda](https://fusebit.io/blog/run-every-nodejs-version-in-lambda/) — Introduces Everynode, which runs any Node version from v11 up on Lambda. (summary from the issue)
- [A Complete Guide to Working with CSV Files in Node](https://blog.logrocket.com/complete-guide-csv-files-nodejs/) — Covers reading and writing CSV in Node with packages such as csv-parser. (summary from the issue)
- [Monorepos Explained](https://monorepo.tools/) — Site gathering information on monorepos and the tools for building them. (summary from the issue)

### Code & Tools

- [Beam: A Node Powered Message Board for Teams](https://planetscale.com/blog/introducing-beam) — Open-source team message board inspired by an internal GitHub tool. (summary from the issue)
- [pm2 5.2 Released](https://github.com/Unitech/pm2) — Production process manager that keeps Node apps alive and includes a load balancer. (summary from the issue)
- [Official MongoDB Node.js Driver v4.4](https://github.com/mongodb/node-mongodb-native/releases/tag/v4.4.0) — Driver release adding new authentication and KMS features. (summary from the issue)
- [Couchnode 4.0](https://github.com/couchbase/couchnode) — The official Couchbase client library for Node.js. (summary from the issue)
- [AutoCannon 7.7](https://github.com/mcollina/autocannon) — Fast HTTP/1.1 benchmarking tool. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 17.6.0 adds experimental HTTPS imports and npm 8.5. · area: runtime
- [caxa](https://github.com/leafac/caxa) — Packages Node apps into single executables. · area: build-tooling
- [pkg](https://www.npmjs.com/package/pkg) — Alternative packager compared with Caxa. · area: build-tooling
- [nexe](https://www.npmjs.com/package/nexe) — Another single-executable packager compared with Caxa. · area: build-tooling
- [npm](https://www.npmjs.com/package/npm) — Package manager; overrides patch transitive dependencies, 8.5 bundled in Node 17.6. · area: security
- [next](https://www.npmjs.com/package/next) — React framework; 12.1 adds on-demand ISR. · area: web-frameworks
- [playwright](https://www.npmjs.com/package/playwright) — Browser automation library; 1.19 features demoed. · area: testing
- [@nestjs/core](https://www.npmjs.com/package/@nestjs/core) — NestJS server framework taught in a beginner course. · area: web-frameworks
- [csv-parser](https://www.npmjs.com/package/csv-parser) — Streaming CSV parser for Node. · area: utilities
- [Beam](https://planetscale.com/blog/introducing-beam) — Open-source team message board built on Node. · area: utilities
- [pm2](https://github.com/Unitech/pm2) — Process manager with load balancer; 5.2 released. · area: devops-infra
- [mongodb](https://github.com/mongodb/node-mongodb-native) — Official MongoDB driver; 4.4 adds auth and KMS features. · area: databases-orms
- [couchbase](https://github.com/couchbase/couchnode) — Official Couchbase client (Couchnode); 4.0 released. · area: databases-orms
- [autocannon](https://github.com/mcollina/autocannon) — HTTP/1.1 benchmarking tool; 7.7 released. · area: testing

## Worth learning next

- npm overrides vs Yarn resolutions for pinning transitive dependencies.
- Cancellation patterns with AbortController and AbortSignal across fetch, timers and streams.
- Load testing a Node API with AutoCannon.

## Source

- Issue on the web: https://nodeweekly.com/issues/426
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17f2d2d44451949e)
